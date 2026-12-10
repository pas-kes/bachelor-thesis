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
    queue/ running/ done/ failed/   jobs as JSON files
    runs/<job>/      logs, raw results and report.md of one job
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path.home() / "qlbench"
SCRIPTS = Path(__file__).resolve().parent
# URL of the webhook of Home Assistant (one line, only on the PC). Without the
# file no status is sent.
HA_WEBHOOK = ROOT / "ha-webhook"
REPORT_URL = ("https://github.com/pas-kes/bachelor-thesis/blob/"
              "automated-results/benchmarks/automated/{}/report.md")

# The datasets and layouts a job may ask for.
DATASETS = ["dblp-medium", "dblp-part", "olympics", "scientists"]
LAYOUTS = ["legacy", "split"]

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
    """`<key>:<layout>` from the command line."""
    key, _, layout = text.partition(":")
    if layout not in LAYOUTS or not (re.fullmatch(r"[0-9a-f]{12}", key)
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


def job_summary(job):
    """The fields of a job that the table in Home Assistant shows."""
    return {"id": job["id"], "priority": job["priority"],
            "base": job["base"]["branch"],
            "targets": " ".join(t["branch"] for t in job["targets"]),
            "layouts": " ".join(job["layouts"]),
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
        rows = [r for r in csv.DictReader(f, HISTORY_COLUMNS)
                if r["kind"] == "sparqloscope"]
    result = []
    for r in rows:
        if r["target_commit"] != r["base_commit"] and r["ratio_same_layout"]:
            result.append({"label": f"{r['dataset']} {r['layout']}",
                           "ratio": r["ratio_same_layout"]})
        elif r["layout"] == "split" and r["ratio_vs_legacy"]:
            result.append({"label": f"{r['dataset']} split vs legacy",
                           "ratio": r["ratio_vs_legacy"]})
    return result


def report_status(step=None, state=None):
    """Send the queue, the running job with its step and the last finished
    jobs to Home Assistant. A failure is only logged, it never stops a job."""
    step_file = ROOT / "step"
    if step is not None:
        step_file.write_text(step)
    if not HA_WEBHOOK.exists():
        return
    running = [read_json(p) for p in sorted((ROOT / "running").glob("*.json"))]
    queue = [read_json(p) for p in sorted((ROOT / "queue").glob("*.json"))]
    finished = sorted([*(ROOT / "done").glob("*.json"),
                       *(ROOT / "failed").glob("*.json")],
                      key=lambda p: p.stat().st_mtime, reverse=True)[:5]
    recent = []
    for path in finished:
        job = read_json(path)
        recent.append({**job_summary(job), "ok": path.parent.name == "done",
                       "finished": datetime.fromtimestamp(path.stat().st_mtime)
                       .strftime("%m-%d %H:%M"),
                       "result": job_result(job["id"]),
                       "report": REPORT_URL.format(job["id"])})
    status = {
        "state": state or ("running" if running else "idle"),
        "step": step_file.read_text() if running and step_file.exists() else "",
        "running": [job_summary(j) for j in running],
        "queue": [job_summary(j) for j in queue],
        "recent": recent,
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M")}
    request = urllib.request.Request(
        HA_WEBHOOK.read_text().strip(), data=json.dumps(status).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        urllib.request.urlopen(request, timeout=5).close()
    except OSError as error:
        say(f"status to Home Assistant failed: {error}")
