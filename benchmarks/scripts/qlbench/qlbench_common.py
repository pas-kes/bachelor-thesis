"""Helpers for the qlbench scripts: paths, logging, commands, CPU state.

Everything lives below ~/qlbench on the benchmark PC:

    thesis/          clone of the thesis repo (master), the scripts run from it
    results/         worktree of the thesis repo on the branch automated-results
    mirror.git/      bare git repo with the commits of QLever
    src/<key>/       sources of one commit (from `git archive`), read only
    incoming/<id>/   uploaded local checkouts, <id>.tar until a job needs them
    bin/<key>-<layout>/   binaries and build-info.json
    index/<dataset>-<key>-<layout>/   index and index-info.json
    data/<dataset>/  Qleverfile, input file and <dataset>.benchmark.tsv
    queue/ running/ done/ failed/ cancelled/   jobs as JSON files
    cancel/<job>     asks the worker to stop the running job <job>
    dashboard/<job>.json   the finished job in the list of Home Assistant
    runs/<job>/      logs, raw results and report.md of one job
"""
import csv
import hashlib
import json
import os
import re
import shlex
import shutil
import statistics
import subprocess
import sys
import tarfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta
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
# own with the suffix -cpp17, so binaries, indexes and labels keep apart. The
# same holds for a build with aligned functions (suffix -align64), but it runs
# on the index of the normal build, see `index_layout`.
DATASETS = ["dblp-medium", "dblp-part", "olympics", "scientists"]
LAYOUTS = ["legacy", "split"]
CPP_VERSIONS = [20, 17]
ALIGN = "-align64"
BUILD_LAYOUTS = [layout + suffix for suffix in ("", "-cpp17", ALIGN)
                 for layout in LAYOUTS]
# What a check job can run, see qlbench-check.
CHECKS = ["cpp17", "asan-ubsan"]
# Delta sizes of qlbench-update with queries, in percent of the index triples.
UPDATE_CHECKPOINTS = "0,0.5,1,2,5"


def build_layout(layout, cpp, align=False):
    return (layout if cpp == 20 else f"{layout}-cpp{cpp}") \
        + (ALIGN if align else "")


def cpp_of(layout):
    return 17 if layout.endswith("-cpp17") else 20


def is_split(layout):
    return layout.startswith("split")


def legacy_of(layout):
    """The legacy build with the same C++ standard and alignment."""
    return build_layout("legacy", cpp_of(layout), is_aligned(layout))


def is_aligned(layout):
    return layout.endswith(ALIGN)


def index_layout(layout):
    """The layout of the index that a build in `layout` runs on. The alignment
    of the functions does not change the index."""
    return layout.removesuffix(ALIGN)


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
# Without --fixed-rounds, qlbench-measure and qlbench-update run this many
# rounds for every build, and more only for the builds whose times differed.
FULL_ROUNDS = 2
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

# Raise it when finished_job changes, the kept entries are computed again.
DASHBOARD_VERSION = 1
# The card shows this many finished jobs with all details.
FULL_JOBS = 8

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
        # A full disk must not turn a message into a crash of the worker.
        try:
            with open(log, "a") as f:
                f.write(line + "\n")
        except OSError as error:
            print(f"cannot write to {log}: {error}", file=sys.stderr, flush=True)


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
    return ROOT / "index" / f"{dataset}-{key}-{index_layout(layout)}"


def source_dir(key):
    """`key` is the first 12 characters of a SHA or `local-<id>`."""
    if key.startswith("local-"):
        return ROOT / "incoming" / key[len("local-"):]
    return ROOT / "src" / key


def upload_tar(key):
    """The packed upload of `local-<id>`, see qlbench-upload."""
    return ROOT / "incoming" / f"{key.removeprefix('local-')}.tar"


def upload_info(key):
    """The .qlbench-source.json of the upload `local-<id>`, or None. In a
    packed upload it is the first file, so nothing else is read."""
    path = source_dir(key) / ".qlbench-source.json"
    if path.exists():
        return read_json(path)
    try:
        with tarfile.open(upload_tar(key), "r:") as tar:
            first = tar.next()
            if first and first.name == path.name:
                return json.load(tar.extractfile(first))
    except (OSError, tarfile.TarError):
        pass
    return None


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
    prefix, suffix = f"{dataset}-", f"-{index_layout(layout)}"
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


def spread(values):
    """How far the values are apart, relative to their median."""
    return (max(values) - min(values)) / max(median(values), 1e-6)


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


def read_jobs(folder):
    """The (path, job) of every job in `folder`, sorted by file name. A file
    that moved just now or is not valid JSON is left out."""
    jobs = []
    for path in sorted((ROOT / folder).glob("*.json")):
        try:
            jobs.append((path, read_json(path)))
        except (OSError, ValueError) as error:
            say(f"cannot read {path}: {error}")
    return jobs


def source_name(source):
    """The short name of a base or target: the branch, or the directory of an
    uploaded checkout."""
    return Path(source["path"]).name if source.get("path") \
        else source["branch"]


def source_commit(source):
    """The commit of a base or target, with a + for uncommitted changes."""
    return (source.get("sha") or source.get("head") or "")[:8] \
        + ("+" if source.get("dirty") else "")


def entry_name(job, key, layout):
    """Like entry_label, but with the short name of the base or target."""
    for source in [job["base"], *job["targets"]]:
        if source["key"] == key:
            return f"{source_name(source)} {layout}"
    return entry_label(key, layout)


def job_parts(job):
    """What a job runs, like ["Sparqloscope dblp-medium x3", "micro X x9"]."""
    datasets = " ".join(job.get("datasets", []))
    if job.get("checks"):
        return ["checks " + " ".join(job["checks"])]
    parts = []
    if datasets and job.get("rounds"):
        only = ", ".join(job.get("queries") or [])
        only = only if len(only) <= 60 else f"{len(job['queries'])} patterns"
        parts.append(f"Sparqloscope {datasets} x{job['rounds']}"
                     + (f" (only {only})" if only else ""))
    if job.get("micro"):
        names = " ".join(m.removesuffix("Benchmark") for m in job["micro"])
        parts.append(f"micro {names} x{job['reps']}")
    if job.get("profile"):
        parts.append(f"profile of {len(job['profile'])} queries on {datasets}")
    if job.get("update_rounds"):
        parts.append(f"updates {datasets} x{job['update_rounds']}")
    return parts


def job_summary(job):
    """The fields of a job that the list in Home Assistant shows."""
    return {"id": job["id"], "priority": job["priority"],
            "base": source_name(job["base"]),
            "base_commit": source_commit(job["base"]),
            "targets": ", ".join(map(source_name, job["targets"])),
            "commits": ", ".join(dict.fromkeys(
                map(source_commit, job["targets"]))),
            "layouts": " ".join(job["layouts"]) + (
                "" if job.get("cpp", [20]) == [20]
                else " C++" + "/".join(map(str, job["cpp"])))
            + (" aligned" if job.get("align") else ""),
            "what": ", ".join(job_parts(job)),
            "check": bool(job.get("checks")),
            "submitted": job["submitted"][5:16].replace("T", " ")}


def percent_text(ratio):
    return f"{100 * (ratio - 1):+.1f} %"


# Below this change a query or a micro benchmark counts as noise.
NOISE = 0.05


def job_result(job):
    """The results of a finished job for the dashboard, as (lines, warnings).
    One line per build and dataset or micro benchmark: the change of the time
    against the base in the same layout (for a split build of the base itself
    against legacy), how many queries are clearly faster or slower, and the
    slowest one. For a check one line per check."""
    run = ROOT / "runs" / job["id"]
    lines, warnings = [], []
    for path in sorted(run.glob("check-*.json")):
        r = read_json(path)
        lines.append({"label": f"{r['check']} "
                      f"{entry_name(job, r['key'], r['layout'])}",
                      "tone": "good" if r["status"] == "ok" else "bad",
                      "change": r["status"], "text": r["summary"][:120]})
    if not (run / "history.csv").exists():
        return lines, warnings

    def rows_of(name):
        if not (run / name).exists():
            return []
        with open(run / name, newline="") as f:
            return list(csv.DictReader(f))

    def ratio_of(row):
        """The ratio to show, and what it compares with."""
        # Two uploads of one commit have the same commit text, so the name
        # counts too.
        if (row["target"], row["target_commit"]) != (row["base"],
                                                     row["base_commit"]):
            return row["ratio_same_layout"], ""
        if is_split(row["layout"]):
            return row["ratio_vs_legacy"], " base vs legacy"
        return "", ""

    def build_of(row, kind):
        return kind, row["dataset"], row["target"], row["layout"]

    # The single ratios: of the queries, and of the micro benchmark cases.
    single, total, failed, mismatch, valid = {}, {}, 0, 0, True
    for kind, name, rows in (
            ("sparqloscope", "query", rows_of("queries.csv")),
            ("micro", "measurement", rows_of("history.csv"))):
        for row in rows:
            ratio, _ = ratio_of(row)
            if ratio and row.get("kind", kind) == kind and float(ratio) > 0:
                single.setdefault(build_of(row, kind), []).append(
                    (float(ratio), row[name].rpartition(" / ")[2]))
    for row in rows_of("history.csv"):
        ratio, against = ratio_of(row)
        valid = valid and row["valid"] == "True"
        failed = max(failed, int(row["failed"] or 0))
        mismatch = max(mismatch, int(row["size_mismatch"] or 0))
        if ratio:
            total.setdefault(build_of(row, row["kind"]),
                             (float(ratio), against))
    names = {s["branch"]: source_name(s) for s in job["targets"]}
    for build, (ratio, against) in total.items():
        kind, dataset, target, layout = build
        ratios = sorted(single.get(build, []))
        if kind == "micro" and ratios:
            ratio = geomean([r for r, _ in ratios])
        faster = sum(r < 1 - NOISE for r, _ in ratios)
        slower = sum(r > 1 + NOISE for r, _ in ratios)
        text = f"{faster} faster, {slower} slower of {len(ratios)}" \
            if ratios else ""
        if slower:
            text += f", worst {ratios[-1][1][:60]} {percent_text(ratios[-1][0])}"
        elif faster:
            text += f", best {ratios[0][1][:60]} {percent_text(ratios[0][0])}"
        name = names.get(target, "") if len(job["targets"]) > 1 \
            and not against else ""
        lines.append({
            "label": " ".join(filter(None, [
                name, dataset.removesuffix("Benchmark"), layout])) + against,
            "tone": "bad" if ratio > 1 + NOISE else
                    "good" if ratio < 1 - NOISE else "",
            "change": percent_text(ratio), "text": text,
            "base": bool(against)})
    # The targets first, they are what the job is about.
    lines.sort(key=lambda l: l.get("base", False))
    if failed:
        warnings.append(f"{failed} queries failed")
    if mismatch:
        warnings.append(f"{mismatch} result sizes differ")
    if not valid:
        warnings.append("CPU was not quiet, not valid")
    return lines, warnings


def duration_text(seconds):
    minutes = int(seconds) // 60
    return f"{minutes // 60} h {minutes % 60:02d} min" if minutes >= 60 \
        else f"{minutes} min"


# The learned seconds of the steps, for the expected end of a job: per key
# (kind, dataset, queries) the last LEARN seconds per unit of work.
LEARN = 5


def step_times():
    try:
        return read_json(ROOT / "step-times.json")
    except (OSError, ValueError):
        return {}


def learn_step_time(key, seconds):
    times = step_times()
    # The keys used last are at the end, the oldest ones go.
    times[key] = [*times.pop(key, []), round(seconds, 1)][-LEARN:]
    write_json(ROOT / "step-times.json", dict(list(times.items())[-200:]))


def seconds_left(step, finished, reused):
    """The expected seconds until the job is done, or None if a step is new.
    `finished` of the `size` units of the current step are done, `reused` of
    them took no time."""
    times = step_times()

    def learned(key):
        return statistics.median(times[key]) if times.get(key) else None

    size = step.get("size", 0) - reused
    left = 0
    if size > 0:
        elapsed = time.time() - step["since"]
        measured = finished - reused
        # The time of this step itself says more as soon as a part is done.
        per_unit = learned(step["key"])
        if measured >= 0.2 * size or (per_unit is None and measured >= 1):
            per_unit = elapsed / measured
        if per_unit is None:
            return None
        left = max(0, per_unit * size - elapsed)
    for key, later_size in step.get("later", []):
        if learned(key) is None:
            return None
        left += learned(key) * later_size
    return left


def round_progress(step, text):
    """The started rounds in the log `text` of the current step, as (finished,
    reused, detail). `detail` is like "round 1/3, build 2/4: <build>". Reused
    and stable builds count as builds of a round too, they just take no time."""
    name = step.get("dataset", "") \
        + (" update" if step["kind"] == "update" else "")
    if step["kind"] == "micro":
        started = [(rnd, build, "", b) for b, rnd, build in re.findall(
            r"^\[[^\]]*\] (\S+) rep (\d+/\d+): (\S+)$", text, re.M)]
    else:
        started = [(*found, "") for found in re.findall(
            rf"^\[[^\]]*\] {re.escape(name)} round (\d+/\d+): (\S+)( \(reused\))?$",
            text, re.M)]
    # The worker log has some lines twice.
    started = list(dict.fromkeys(started))
    if not started:
        return 0, 0, ""
    reused = sum(bool(s[2]) for s in started)
    # Reused rounds are done at once. The plan has no optional rounds.
    finished = min(max(len(started) - 1, reused),
                   step.get("size", len(started)))
    rnd, build, _, benchmark = started[-1]
    builds = {s[1] for s in started if s[0] == rnd or s[2]}
    if step["kind"] != "micro":
        # The builds of this step that were skipped before the last start.
        part = text[text.find(f"{name} round "):text.rfind(f"{name} round ")]
        builds |= set(re.findall(
            rf"^\[[^\]]*\] (\S+) is stable, no round {rnd.split('/')[0]}$",
            part, re.M))
    of = f"/{step['builds']}" if step.get("builds") else ""
    return finished, reused, (f"round {rnd}, build {len(builds)}{of}: {build}"
                              + (f", {benchmark}" if benchmark else ""))


def running_progress(job, step):
    """Progress of the running job. The worker counts the finished units
    (one per build, index build, Sparqloscope round of a build, micro
    benchmark repetition of a build) and gives the kind of the current step.
    Inside a step the log tells how far it is: the last [n/m] of ninja, or the
    rounds that qlbench-measure, qlbench-update, and qlbench-micro started."""
    log = ROOT / "runs" / job["id"] / "worker.log"
    text = ""
    if log.exists():
        with open(log, "rb") as f:
            f.seek(max(0, log.stat().st_size - 4 * 2**20))
            text = f.read().decode(errors="replace")
    # Only this start of the job, it may have run before a reboot already.
    text = text[max(0, text.rfind(f"] job {job['id']} started")):]
    finished, reused, detail, kind = 0, 0, "", step.get("kind")
    if kind == "build":
        # The ninja lines after the last start of a build container.
        part = text[text.rfind("--name qlbench-build-"):]
        found = re.findall(r"^\[(\d+)/(\d+)\] ", part, re.M)
        if found:
            n, m = map(int, found[-1])
            finished = n / m
            detail = f"compiling {n}/{m}"
        else:
            detail = "configuring"
    elif kind in ("measure", "update", "micro"):
        finished, reused, detail = round_progress(step, text)
    # `local-<directory>-<hash>:<layout>` is too long for the dashboard.
    for source in [job["base"], *job["targets"]]:
        if source.get("key"):
            detail = detail.replace(source["key"], source_name(source))
    total = step.get("total", 0)
    left = seconds_left(step, finished, reused) if "since" in step else None
    return {"phase": step.get("text", ""), "detail": detail,
            "percent": int(100 * (step.get("done", 0) + finished) / total)
            if total else None,
            "eta": "" if left is None else
            (datetime.now().astimezone() + timedelta(seconds=left))
            .isoformat(timespec="seconds")}


def disk_usage():
    """Free and total GB of the disk with ~/qlbench (and the Docker data)."""
    usage = shutil.disk_usage(ROOT)
    return {"free_gb": round(usage.free / 1e9), "total_gb": round(usage.total / 1e9)}


def finished_job(path, job):
    """The entry of a finished job in the list of Home Assistant. It is
    computed once and then kept in dashboard/, because the list has every job
    and qlbench-cleanup deletes old runs."""
    run = ROOT / "runs" / job["id"]
    cache = ROOT / "dashboard" / f"{job['id']}.json"
    if cache.exists():
        entry = read_json(cache)
        if entry.get("version") == DASHBOARD_VERSION:
            return entry
    # Older jobs have no "finished". The rename to done/ keeps the mtime of
    # the start, the last line of the worker log is the end.
    log = run / "worker.log"
    end = datetime.fromisoformat(job["finished"]) if job.get("finished") else \
        datetime.fromtimestamp((log if log.exists() else path)
                               .stat().st_mtime).astimezone()
    status = {"done": "ok"}.get(path.parent.name, path.parent.name)
    reason = {"cancelled": job.get("cancel_reason", ""),
              "failed": job.get("error", "")}.get(status, "")
    report = run / "report.md"
    if status == "failed" and not reason and report.exists():
        # Older jobs have the error only in the report, after the title and
        # the dates.
        reason = "".join(report.read_text().split("\n\n")[2:3])
        reason = re.sub(r"^(qlbench-\w+) .* (failed \(exit code \d+\))$",
                        r"\1 \2", reason, flags=re.S)
    try:
        lines, warnings = job_result(job) if status == "ok" else ([], [])
    except (OSError, ValueError, KeyError) as error:
        lines, warnings = [], [f"results not readable: {error!r}"]
    if job.get("checks") and any(l["tone"] == "bad" for l in lines):
        status = "failed"
    entry = {**job_summary(job), "version": DASHBOARD_VERSION,
             "status": status, "reason": reason[:300],
             "end": end.isoformat(timespec="seconds"),
             "finished": end.strftime("%m-%d %H:%M"),
             "duration": duration_text(
                 (end - datetime.fromisoformat(job["started"]))
                 .total_seconds()) if job.get("started") else "",
             "lines": lines, "warnings": warnings,
             # A cancelled job is not published.
             "report": "" if status == "cancelled"
             else REPORT_URL.format(job["id"])}
    cache.parent.mkdir(exist_ok=True)
    write_json(cache, entry)
    return entry


def report_status(step=None, state=None, history=None, **progress):
    """Send the queue, the running job with its progress and all finished
    jobs to Home Assistant. `step` and `progress` (see Progress in
    qlbench-worker) describe the current step of the worker. The finished
    jobs only go along with `history`, by default when no step starts. A
    failure is only logged, it never stops a job."""
    try:
        send_status(step, state, step is None if history is None else history,
                    progress)
    except Exception as error:
        say(f"status to Home Assistant failed: {error!r}")


def send_status(step, state, history, progress):
    step_file = ROOT / "step.json"
    if step is not None:
        write_json(step_file, {"text": step, **progress})
    if not HA_WEBHOOK.exists():
        return
    current = read_json(step_file) if step_file.exists() else {}
    running = [{**job_summary(job), **running_progress(job, current),
                "started": job.get("started", "")}
               for _, job in read_jobs("running")]
    status = {
        "state": state or ("running" if running else "idle"),
        "step": current.get("text", "") if running else "",
        "running": running,
        "queue": [job_summary(job) for _, job in read_jobs("queue")],
        "disk": disk_usage(),
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M")}
    if history:
        jobs = []
        for folder in ("done", "failed", "cancelled"):
            for path, job in read_jobs(folder):
                try:
                    jobs.append(finished_job(path, job))
                except (OSError, ValueError, KeyError) as error:
                    say(f"cannot show {path}: {error!r}")
        jobs.sort(key=lambda j: datetime.fromisoformat(j["end"]), reverse=True)
        # Home Assistant limits an attribute to 256 KB, so only the first jobs
        # have every field, and there are at most 500.
        status["jobs"] = [
            j if i < FULL_JOBS else
            {"status": j["status"], "targets": j["targets"][:80],
             "what": j["what"][:100], "finished": j["finished"],
             "report": j["report"],
             "lines": [{"change": l["change"], "tone": l["tone"]}
                       for l in ([l for l in j["lines"] if not l.get("base")]
                                 or j["lines"])[:3]]}
            for i, j in enumerate(jobs[:500])]
    request = urllib.request.Request(
        HA_WEBHOOK.read_text().strip(), data=json.dumps(status).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    urllib.request.urlopen(request, timeout=5).close()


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
