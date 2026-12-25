"""Helpers for the qlbench scripts: paths, logging, commands, CPU state.

Everything lives below ~/qlbench on the benchmark PC:

    thesis/          clone of the thesis repo (master), the scripts run from it
    results/         worktree of the thesis repo on the branch automated-results
    mirror.git/      bare git repo with the commits of QLever
    src/<key>/       sources of one commit (from `git archive`), read only
    incoming/<id>/   uploaded local checkouts
    bin/<key>-<layout>/   binaries and build-info.json
    index/<dataset>-<key>-<layout>/   index and index-info.json
    data/<dataset>/  Qleverfile, input file and <dataset>.benchmark.tsv
    queue/ running/ done/ failed/ cancelled/   jobs as JSON files
    cancel/<job>     asks the worker to stop the running job <job>
    runs/<job>/      logs, raw results and report.md of one job
"""
import csv
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

# QLBENCH_ROOT only for tests on another machine.
ROOT = Path(os.environ.get("QLBENCH_ROOT") or Path.home() / "qlbench")
SCRIPTS = Path(__file__).resolve().parent
# URL of the webhook of Home Assistant (one line, only on the PC). Without the
# file no status is sent.
HA_WEBHOOK = ROOT / "ha-webhook"
REPORT_URL = ("https://github.com/pas-kes/bachelor-thesis/blob/"
              "automated-results/benchmarks/automated/{}/report.md")

# The datasets, layouts and C++ standards a job may ask for. A C++17 build
# (like the CI job `CPP17 libQLever`, see qlbench-build) is a layout of its
# own with the suffix -cpp17, so binaries, indexes and labels keep apart.
DATASETS = ["dblp-medium", "dblp-part", "olympics", "scientists"]
LAYOUTS = ["legacy", "split"]
CPP_VERSIONS = [20, 17]
BUILD_LAYOUTS = LAYOUTS + [f"{layout}-cpp17" for layout in LAYOUTS]
# What a check job can run, see qlbench-check.
CHECKS = ["cpp17", "asan-ubsan"]


def build_layout(layout, cpp):
    return layout if cpp == 20 else f"{layout}-cpp{cpp}"


def cpp_of(layout):
    return 17 if layout.endswith("-cpp17") else 20


def is_split(layout):
    return layout.startswith("split")


def legacy_of(layout):
    """The legacy build with the same C++ standard."""
    return build_layout("legacy", cpp_of(layout))

# CPUs of the second core cluster of the Ryzen 5 2600 (own 8 MB L3). With SMT
# off only the even CPU numbers are online. Server, index build and micro
# benchmarks run there, everything else (system, Docker daemon, the query
# client) on the first cluster (CPUs 0, 2, 4).
MEASURE_CPUS = "6,8,10"
MEASURE_THREADS = 3
CLIENT_CPUS = "0,2,4"
# Memory limit of the containers that measure. The PC has 15 GiB.
MEMORY = "13g"
MEMORY_FOR_QUERIES = "11G"
PORT = 7099
# The seccomp profile of Docker blocks io_uring, then QLever reads the
# vocabulary with plain pread. The index and server containers run without
# it, so QLever uses io_uring like outside of Docker. Rootless Docker still
# limits the container through the user namespace.
WITH_IO_URING = ["--security-opt", "seccomp=unconfined"]
NO_IO_URING = "io_uring is compiled in but unavailable"

# The `qlever` tool (`pipx install qlever`), also when PATH lacks ~/.local/bin.
QLEVER = shutil.which("qlever") or str(Path.home() / ".local/bin/qlever")

UPSTREAM = "https://github.com/ad-freiburg/qlever.git"
FORK = "https://github.com/pas-kes/qlever.git"

# Columns of benchmarks/automated/automated-history.csv.
HISTORY_COLUMNS = ["date", "job", "kind", "dataset", "measurement", "base",
           "base_commit", "target", "target_commit", "layout", "rounds",
           "queries", "failed", "time_s", "ratio_same_layout",
           "ratio_vs_legacy", "geomean_ratios", "median_ratio", "min_ratio",
           "max_ratio", "over_2", "over_1_5", "size_mismatch", "index_s",
           "index_peak_mb", "server_peak_mb", "load_min", "load_max", "valid",
           "note", "report"]
# One row per query and build of a Sparqloscope run (automated-queries.csv).
# round_times_s are the client times of the rounds, separated by ";", a
# failed round is empty there and counts as 2 x timeout in median_s.
QUERY_COLUMNS = ["date", "job", "dataset", "query", "description", "base",
                 "base_commit", "target", "target_commit", "layout",
                 "round_times_s", "median_s", "failed", "result_size",
                 "ratio_same_layout", "ratio_vs_legacy", "valid"]

# Names of branches and benchmarks. Everything that reaches a command comes
# through one of these, so no value from a job can become an option or a path.
BRANCH_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]{0,99}$")
NAME_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_-]{0,99}$")
SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def say(message, log=None):
    line = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}"
    # stderr, so that stdout only carries what a script returns (like the key
    # of `qlbench-source`).
    print(line, file=sys.stderr, flush=True)
    if log:
        with open(log, "a") as f:
            f.write(line + "\n")


def run(cmd, log=None, check=True, **kwargs):
    """Run a command (always a list, never through a shell) and append the
    command and its output to `log`. Returns the exit code."""
    say("$ " + " ".join(str(c) for c in cmd), log)
    if log:
        with open(log, "a") as f:
            code = subprocess.run([str(c) for c in cmd], stdout=f,
                                  stderr=subprocess.STDOUT, **kwargs).returncode
    else:
        code = subprocess.run([str(c) for c in cmd], stdout=sys.stderr,
                              **kwargs).returncode
    if check and code != 0:
        sys.exit(f"command failed with exit code {code}: {' '.join(map(str, cmd))}")
    return code


def output(cmd, check=True, **kwargs):
    """The output of a command, without the trailing newline."""
    result = subprocess.run([str(c) for c in cmd], capture_output=True,
                            text=True, **kwargs)
    if check and result.returncode != 0:
        sys.exit(f"command failed: {' '.join(map(str, cmd))}\n{result.stderr}")
    return result.stdout.strip()


def strip_ansi(text):
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def qlever_show(args, cwd):
    """The commands that `qlever <args>` would run for the Qleverfile in
    `cwd` (`--show` only prints them, between "Command:" and "You passed")."""
    result = subprocess.run([QLEVER, *args, "--show"], cwd=cwd,
                            capture_output=True, text=True)
    lines = strip_ansi(result.stdout + result.stderr).splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("Command:")]
    if result.returncode != 0 or not starts:
        sys.exit(f"`qlever {' '.join(args)} --show` failed:\n"
                 + "\n".join(lines))
    commands = []
    for line in lines[starts[0] + 1:]:
        if "You passed the argument" in line:
            break
        if line.strip():
            commands.append(line)
    return commands


def qleverfile_timeout(data):
    """The TIMEOUT of the Qleverfile in `data`."""
    for line in (data / "Qleverfile").read_text().splitlines():
        if line.split("=")[0].strip() == "TIMEOUT":
            return line.split("=", 1)[1].strip()
    sys.exit("no TIMEOUT in the Qleverfile")


def server_args(data, dataset, timeout):
    """The arguments that `qlever start` would pass to `qlever-server`."""
    commands = qlever_show(["start", "--name", dataset, "--server-binary",
                            "/qlever/bin/qlever-server", "--port", str(PORT),
                            "--memory-for-queries", MEMORY_FOR_QUERIES,
                            "--num-threads", str(MEASURE_THREADS),
                            "--timeout", timeout], data)
    for line in commands:
        words = shlex.split(line)
        if "/qlever/bin/qlever-server" in words:
            args = words[words.index("/qlever/bin/qlever-server") + 1:]
            return args[:args.index(">")] if ">" in args else args
    sys.exit(f"no qlever-server in the commands of `qlever start`: {commands}")


def wait_for_server(name):
    """Any HTTP answer means that the server has loaded the index."""
    for _ in range(900):
        try:
            urllib.request.urlopen(f"http://localhost:{PORT}/", timeout=1)
            return True
        except urllib.error.HTTPError:
            return True
        except OSError:
            pass
        if output(["docker", "inspect", "-f", "{{.State.Running}}", name],
                  check=False) != "true":
            return False
        time.sleep(1)
    return False


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, data):
    """Write to a temporary file first and rename it, so that nobody ever
    reads half a file."""
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    tmp.rename(path)


# Sources, binaries and indexes

def bin_dir(key, layout):
    return ROOT / "bin" / f"{key}-{layout}"


def index_dir(dataset, key, layout):
    return ROOT / "index" / f"{dataset}-{key}-{layout}"


def source_dir(key):
    """`key` is the first 12 characters of a SHA or `local-<id>`."""
    if key.startswith("local-"):
        return ROOT / "incoming" / key[len("local-"):]
    return ROOT / "src" / key


def index_format(key):
    """The index format of the sources of `key`: the bytes of
    src/index/IndexFormatVersion.h, or None."""
    path = source_dir(key) / "src" / "index" / "IndexFormatVersion.h"
    return path.read_bytes() if path.exists() else None


def reusable_index(dataset, key, layout):
    """The key whose index of `dataset` in `layout` the build `key` can run
    on: its own if it exists, else the newest index of another commit with the
    same IndexFormatVersion.h (the server refuses an index of another format
    anyway), else `key` itself (the index still has to be built)."""
    if (index_dir(dataset, key, layout) / "index-info.json").exists():
        return key
    own_format = index_format(key)
    candidates = []
    prefix, suffix = f"{dataset}-", f"-{layout}"
    for path in (ROOT / "index").glob(f"{prefix}*{suffix}"):
        other = path.name[len(prefix):-len(suffix)]
        info = path / "index-info.json"
        if (info.exists() and own_format is not None
                and index_format(other) == own_format
                and index_dir(dataset, other, layout) == path):
            candidates.append((read_json(info).get("date", ""), other))
    return max(candidates)[1] if candidates else key


def benchmarks_of(key):
    """The micro benchmarks that the sources of `key` define."""
    text = (source_dir(key) / "benchmark" / "CMakeLists.txt").read_text()
    names = re.findall(r"^\s*addAndLinkBenchmark\((\w+)", text, re.M)
    return sorted(set(names) - {"baseName"})


def build_info(key, layout):
    """What `qlbench-build` wrote about this build, or None."""
    path = bin_dir(key, layout) / "build-info.json"
    return read_json(path) if path.exists() else None


# State of the machine

def cpu_state():
    """Boost, SMT and governor, read from /sys (no root needed)."""
    def read(path):
        try:
            return Path(path).read_text().strip()
        except OSError:
            return "?"
    # The policies of the CPUs that SMT off took offline cannot be read.
    governors = {read(p) for p in
                 Path("/sys/devices/system/cpu/cpufreq").glob("policy*/scaling_governor")}
    governors.discard("?")
    return {"boost": read("/sys/devices/system/cpu/cpufreq/boost"),
            "smt": read("/sys/devices/system/cpu/smt/control"),
            "governor": ",".join(sorted(governors)) or "?"}


def is_quiet(state=None):
    state = state or cpu_state()
    return (state["boost"] == "0" and state["smt"] in ("off", "forceoff")
            and state["governor"] == "performance")


def require_quiet(force):
    """The index build and the measurements only count with boost and SMT
    off. `--force` runs anyway, the result then says so."""
    state = cpu_state()
    if not is_quiet(state) and not force:
        sys.exit(f"the CPU is not quiet ({state}), run `sudo bench-cpu quiet` "
                 "first or pass --force")
    return state


def load_average():
    return float(Path("/proc/loadavg").read_text().split()[0])


def drop_caches(log=None):
    """Empty the page cache, so that every round reads the index from disk.
    Returns True if it worked."""
    return run(["sudo", "/usr/local/sbin/bench-cpu", "drop-caches"], log,
               check=False) == 0


def docker_rm(name):
    subprocess.run(["docker", "rm", "-f", name], capture_output=True)


def container_oom(name):
    return output(["docker", "inspect", "-f", "{{.State.OOMKilled}}", name],
                  check=False) == "true"


def peak_rss_mb(pid):
    """VmHWM of a running process (its peak resident memory) in MB."""
    for line in Path(f"/proc/{pid}/status").read_text().splitlines():
        if line.startswith("VmHWM:"):
            return round(int(line.split()[1]) / 1024)
    return None


def median(values):
    values = sorted(values)
    n = len(values)
    return values[n // 2] if n % 2 else (values[n // 2 - 1] + values[n // 2]) / 2


def geomean(values):
    import math
    return math.exp(sum(math.log(max(v, 1e-6)) for v in values) / len(values))


def entry_label(key, layout):
    """Label of a build in file names (`qlever benchmark-queries` wants
    exactly one dot in `<dataset>.<label>`, so no dots here)."""
    return f"{key}-{layout}"


def parse_entry(text):
    """`<key>:<layout>` from the command line. qlbench-measure also takes
    `<key>:<layout>@<index key>`, see parse_measure_entry."""
    key, _, layout = text.partition(":")
    if layout not in BUILD_LAYOUTS or not (re.fullmatch(r"[0-9a-f]{12}", key)
                                     or re.fullmatch(r"local-[A-Za-z0-9_.-]+", key)):
        sys.exit(f"expected <key>:<layout>, got {text}")
    return key, layout


def environment():
    """Versions that belong into every result."""
    return {"kernel": os.uname().release,
            "qlever_cli": (output([QLEVER, "--version"], check=False)
                           .splitlines() or [""])[-1],
            "docker": output(["docker", "version", "-f",
                              "{{.Server.Version}}"], check=False),
            "cpu": output(["sh", "-c", "lscpu | sed -n 's/^Model name: *//p'"],
                          check=False)}


def parse_measure_entry(text):
    """`<key>:<layout>[@<index key>]`: the build, and the commit whose index
    in the same layout it runs on (by default its own)."""
    entry, _, index_key = text.partition("@")
    key, layout = parse_entry(entry)
    if index_key:
        parse_entry(f"{index_key}:{layout}")
    return key, layout, index_key or key


def cancel_file(job_id):
    """The file that asks the worker to stop the running job `job_id`. It
    holds the reason."""
    return ROOT / "cancel" / job_id


def job_summary(job):
    """The fields of a job that the table in Home Assistant shows."""
    return {"id": job["id"], "priority": job["priority"],
            "base": job["base"]["branch"],
            "targets": " ".join(t["branch"] for t in job["targets"]),
            "layouts": " ".join(job["layouts"]) + (
                "" if job.get("cpp", [20]) == [20]
                else " C++" + "/".join(map(str, job["cpp"]))),
            "datasets": " ".join(job["datasets"]),
            "micro": " ".join(job["micro"]),
            "submitted": job["submitted"][5:16].replace("T", " ")}


def job_result(job_id):
    """Sparqloscope ratios of a finished job for the dashboard: per target
    the ratio against the base in the same layout, and for a split build of
    the base itself the ratio against legacy."""
    path = ROOT / "runs" / job_id / "history.csv"
    if not path.exists():
        return []
    with open(path, newline="") as f:
        rows = [r for r in csv.DictReader(f)
                if r["kind"] == "sparqloscope"]
    result = []
    for r in rows:
        if r["target_commit"] != r["base_commit"] and r["ratio_same_layout"]:
            result.append({"label": f"{r['dataset']} {r['layout']}",
                           "ratio": r["ratio_same_layout"]})
        elif is_split(r["layout"]) and r["ratio_vs_legacy"]:
            result.append({"label": f"{r['dataset']} {r['layout']} vs legacy",
                           "ratio": r["ratio_vs_legacy"]})
    return result


def duration_text(seconds):
    minutes = int(seconds) // 60
    return f"{minutes // 60} h {minutes % 60:02d} min" if minutes >= 60 \
        else f"{minutes} min"


def running_progress(job, step):
    """Progress of the running job. The worker counts the finished units
    (one per build, index build, Sparqloscope round of a build, micro
    benchmark repetition of a build) and gives the kind of the current step.
    Inside a step the log tells how far it is: the last [n/m] of ninja, the
    rounds and repetitions that qlbench-measure and qlbench-micro started."""
    log = ROOT / "runs" / job["id"] / "worker.log"
    text = ""
    if log.exists():
        with open(log, "rb") as f:
            f.seek(max(0, log.stat().st_size - 4 * 2**20))
            text = f.read().decode(errors="replace")
    done, detail, kind = step.get("done", 0), "", step.get("kind")
    if kind == "build":
        # The ninja lines after the last start of a build container.
        part = text[text.rfind("--name qlbench-build-"):]
        found = re.findall(r"^\[(\d+)/(\d+)\] ", part, re.M)
        if found:
            n, m = map(int, found[-1])
            done += n / m
            detail = f"compiling {n}/{m}"
        else:
            detail = "configuring"
    elif kind in ("measure", "micro"):
        pattern = (rf"^\[[^\]]*\] {re.escape(step.get('dataset', ''))} round "
                   r"(\d+/\d+): (\S+)(?: \(reused\))?$") if kind == "measure" else \
            r"^\[[^\]]*\] (\S+) rep (\d+/\d+): (\S+)$"
        started = list(dict.fromkeys(re.findall(pattern, text, re.M)))
        if started:
            done += len(started) - 1
            last = started[-1]
            detail = (f"round {last[0]}: {last[1]}" if kind == "measure"
                      else f"{last[0]} rep {last[1]}: {last[2]}")
    total = step.get("total", 0)
    return {"phase": step.get("text", ""), "detail": detail,
            "percent": int(100 * done / total) if total else None}


def disk_usage():
    """Free and total GB of the disk with ~/qlbench (and the Docker data)."""
    usage = shutil.disk_usage(ROOT)
    return {"free_gb": round(usage.free / 1e9), "total_gb": round(usage.total / 1e9)}


def report_status(step=None, state=None, **progress):
    """Send the queue, the running job with its progress and the last
    finished jobs to Home Assistant. `step` and `progress` (done, total,
    kind, dataset) describe the current step of the worker. A failure is
    only logged, it never stops a job."""
    step_file = ROOT / "step.json"
    if step is not None:
        write_json(step_file, {"text": step, **progress})
    if not HA_WEBHOOK.exists():
        return
    current = read_json(step_file) if step_file.exists() else {}
    running = []
    for path in sorted((ROOT / "running").glob("*.json")):
        job = read_json(path)
        running.append({**job_summary(job), **running_progress(job, current),
                        "started": job.get("started", "")})
    queue = [read_json(p) for p in sorted((ROOT / "queue").glob("*.json"))]
    def end_time(path, job):
        # Older jobs have no "finished". The rename to done/ keeps the mtime
        # of the start, the last line of the worker log is the end.
        if job.get("finished"):
            return datetime.fromisoformat(job["finished"])
        log = ROOT / "runs" / job["id"] / "worker.log"
        return datetime.fromtimestamp((log if log.exists() else path)
                                      .stat().st_mtime).astimezone()

    finished = sorted(((end_time(p, j), p, j) for p in
                       [*(ROOT / "done").glob("*.json"),
                        *(ROOT / "failed").glob("*.json"),
                        *(ROOT / "cancelled").glob("*.json")]
                       for j in [read_json(p)]),
                      key=lambda e: e[0], reverse=True)[:5]
    recent = []
    for end, path, job in finished:
        took = (duration_text((end - datetime.fromisoformat(job["started"]))
                              .total_seconds()) if job.get("started") else "")
        cancelled = path.parent.name == "cancelled"
        recent.append({**job_summary(job), "ok": path.parent.name == "done",
                       "cancelled": cancelled,
                       "finished": end.strftime("%m-%d %H:%M"),
                       "duration": took,
                       "result": job_result(job["id"]),
                       # A cancelled job is not published.
                       "report": "" if cancelled
                       else REPORT_URL.format(job["id"])})
    status = {
        "state": state or ("running" if running else "idle"),
        "step": current.get("text", "") if running else "",
        "running": running,
        "queue": [job_summary(j) for j in queue],
        "recent": recent,
        "disk": disk_usage(),
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M")}
    request = urllib.request.Request(
        HA_WEBHOOK.read_text().strip(), data=json.dumps(status).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        urllib.request.urlopen(request, timeout=5).close()
    except OSError as error:
        say(f"status to Home Assistant failed: {error}")


# Hardware counters of `perf stat`. Equal instructions with more cycles point
# at the CPU (alignment, branch prediction, caches) instead of more work. A
# Zen+ core has 6 counters, perf multiplexes the rest and scales the values.
STAT_EVENTS = ",".join([
    "cycles", "instructions", "branches", "branch-misses",
    "stalled-cycles-frontend", "stalled-cycles-backend",
    "L1-icache-load-misses", "L1-dcache-load-misses", "iTLB-load-misses",
    "cache-misses"])
# Raw counters of the load/store unit of Zen (family 17h, PPR): PMCx029 loads
# and stores dispatched, PMCx035 store to load forwarding (STLF), PMCx024
# umask 2 store to load interlock (STLI, a load that waits because an older
# store to a possibly equal address cannot forward), PMCx047 misaligned
# accesses. Five counters, so perf does not multiplex them. A real dependency
# through memory shows as STLF, a slow one as STLI.
LS_EVENTS = {"r0129": "loads", "r0229": "stores", "r35": "stlf",
             "r0224": "stli", "r47": "misaligned"}
# The image of the build has the same libraries at the same paths as the
# server, so perf resolves every symbol of its stacks.
PERF_DOCKERFILE = """FROM {image}
RUN apt-get update -qq \\
 && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \\
    --no-install-recommends linux-tools-generic binutils >/dev/null \\
 && ln -s "$(ls /usr/lib/linux-tools/*/perf | head -1)" /usr/local/bin/perf \\
 && rm -rf /var/lib/apt/lists/*
"""


def perf_image(image, log):
    """The image of the build plus perf, built once."""
    dockerfile = PERF_DOCKERFILE.format(image=image)
    tag = "qlbench-perf:" + hashlib.sha256(dockerfile.encode()).hexdigest()[:12]
    if subprocess.run(["docker", "image", "inspect", tag],
                      capture_output=True).returncode == 0:
        return tag
    say(f"building the image {tag}", log)
    with open(log, "a") as f:
        if subprocess.run(["docker", "build", "-t", tag, "-"],
                          input=dockerfile.encode(), stdout=f,
                          stderr=subprocess.STDOUT).returncode != 0:
            sys.exit(f"building {tag} failed, see {log}")
    return tag


def read_stat(path, reps):
    """The counters of `perf stat -x,` per query run. A counter that the CPU
    does not have is missing."""
    counters = {}
    for line in path.read_text().splitlines() if path.exists() else []:
        fields = line.split(",")
        if len(fields) < 3 or line.startswith("#"):
            continue
        try:
            counters[fields[2]] = float(fields[0]) / reps
        except ValueError:  # <not supported> or <not counted>
            pass
    return counters
