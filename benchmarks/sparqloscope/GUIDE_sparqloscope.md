# Sparqloscope: running the benchmark for my builds (status of 2026-12-01)

How I run the Sparqloscope benchmark against my QLever builds, and how every run ends up as one new row in a table of the docs project. Sparqloscope is described in Bast, Kalmbach, Textor-Falconi and Ullinger, "Sparqloscope: A generic benchmark for the comprehensive and concise performance evaluation of SPARQL engines", ISWC 2025 (https://ad-publications.cs.uni-freiburg.de/ISWC_sparqloscope_BKTU_2025.pdf). The code is at https://github.com/ad-freiburg/sparqloscope.

## 1. What Sparqloscope is

Sparqloscope is not a fixed list of queries but a generator. It takes any RDF dataset behind a SPARQL endpoint and produces about 100 queries for exactly this dataset. Each query tests one feature as much in isolation as possible: joins of 2 and 3 triples (star and chain), OPTIONAL, MINUS, EXISTS, UNION, GROUP BY with few and many groups, COUNT DISTINCT, transitive paths, REGEX, string, numeric and date functions, language filters and the export of small and large results. For my thesis this is useful because a slower query points to one operation, and because it covers more than my own DBLP query lists.

The generator works in three stages:

1. It precomputes statistics of the dataset with SPARQL queries: the size of every predicate (also only numeric, string or date objects), the join sizes of all pairs of predicates (subject, object, diagonal) and the multiplicity of subjects and objects. On Wikidata Truthy this takes about 10 hours, the results are cached on disk.
2. It picks values for the placeholders of the templates, for example two predicates whose join is large, three predicates for a large star or chain join, the largest predicate with numeric objects, or a very transitive predicate.
3. It puts these values into the templates in `query-templates.yaml` and writes the benchmark as TSV or YAML.

The repository also has ready benchmarks, among them `benchmarks/dblp.benchmark.tsv` (105 queries) and `benchmarks/wikidata-truthy.benchmark.tsv`.

## 2. What the paper measured

Six engines (QLever, Virtuoso, MillenniumDB, GraphDB, Blazegraph, Jena) on an AMD Ryzen 9 9950X with 190 GiB RAM:

| Dataset | Triples | RAM per engine | Timeout |
|---|---|---|---|
| DBLP (2025-03-17) | 502,364,008 | 32 GiB | 180 s |
| Wikidata Truthy (2025-04-22) | 7,941,292,526 | 64 GiB | 300 s |

A failed or timed out query counts with twice (and in a second line ten times) the timeout in the geometric mean. The authors stress that the queries should be looked at one by one and not only as an aggregate. Wikidata Truthy does not fit on my laptop (16 GB), so I use DBLP.

## 3. Setup

Sparqloscope itself (only needed to generate a benchmark for another dataset):

```bash
git clone https://github.com/ad-freiburg/sparqloscope.git ~/dev-builds/sparqloscope
```

```bash
cd ~/dev-builds/sparqloscope && python3 -m venv .venv && .venv/bin/pip install argcomplete termcolor pyyaml
```

The `qlever` tool comes from `brew install qlever-control` (version 0.6.0 here), it runs the queries with `qlever benchmark-queries`. The builds are the Release builds `build-legacy/` and `build-split/` with the targets `qlever-index` and `qlever-server`. Not `build-dev/`: with `-O0` the server crashes on the first query with "Thread stack size exceeded" in `ExportQueryExecutionTrees::selectQueryResultToStream`, the frames are too big for the stack of the worker threads.

Data directory with a Qleverfile: in `~/dev-builds/data/dblp/` I ran `qlever setup-config dblp`. The official Qleverfile takes `INPUT_FILES = *.gz`, so it only uses `dblp.ttl.gz` (the single file with 609 million triples, a newer version than the 502 million of the paper, and not the new tar file of the Qleverfile with 1.3 billion triples). I change three lines in `[server]`:

```
MEMORY_FOR_QUERIES = 6G
CACHE_MAX_SIZE     = 2G
TIMEOUT            = 180s
```

## 4. Generating a benchmark (only for a new dataset)

Start QLever on the dataset, then:

```bash
qlever settings group-by-hash-map-enabled=true default-query-timeout=24h service-max-value-rows=0 cache-service-results=true
```

```bash
cd ~/dev-builds/sparqloscope && .venv/bin/python generate-benchmark.py --sparql-endpoint http://localhost:7015 --prefix-definitions "$(cat prefixes/dblp.ttl)" --kg-name dblp --external-url http://localhost:8080 --port 8080 --output-format tsv
```

The result is `dblp.benchmark.tsv`. The generator serves its cached results to QLever with SERVICE requests on port 8080, so QLever must reach that port. For the full DBLP I take the ready file from the repository, the predicates of DBLP have not changed.

## 5. One run by hand

```bash
qlever start --name dblp-legacy --server-binary ~/dev-builds/qlever/qlever/build-legacy/qlever-server
```

```bash
qlever benchmark-queries --queries-tsv ~/dev-builds/sparqloscope/benchmarks/dblp.benchmark.tsv --clear-cache yes --result-file dblp.legacy
```

This prints the time and result size of every query and writes `dblp.legacy.results.yaml`. `--result-file` must have the form `<dataset>.<engine>` with exactly one dot. Without `--sparql-endpoint` the tool takes the port of the Qleverfile and knows that it talks to QLever, only then `--clear-cache yes` works. The time in the YAML is the client time (`runtime_info.client_time`), so it includes the transfer of the result, like in the paper.

## 6. Repeated runs with my runner

`scripts/sparqloscope_ab.py` does the steps of section 5 in Docker for two or more builds, appends one row per build to `sparqloscope/history.csv` and writes the tables of `sparqloscope/RESULTS_sparqloscope.md` again. Each call is one measurement:

```bash
python3 scripts/sparqloscope_ab.py --data-dir ~/dev-builds/data/dblp-medium --benchmark ~/dev-builds/sparqloscope/benchmarks/dblp.benchmark.tsv --target legacy=$HOME/dev-builds/qlever/qlever --target split=$HOME/dev-builds/qlever/qlever --split-layout split --note "<what changed>"
```

What it does (the steps are also at the top of the script):

- A target is a checkout with a real `.git`, not a build directory and not a worktree. For every target it builds an image from the `Dockerfile` of the checkout (about an hour, `--build-cpus 2` and `--build-jobs 2` by default, more runs out of the memory of the Docker VM), with `-DUSE_SPLIT_LAYOUT=ON` for the labels given with `--split-layout`. The tag is a hash of the sources, an unchanged checkout reuses the image.
- The index of every target lies in the Docker volume `qlsq-<data directory>-<dataset>-<label>` and is built only once (`--rebuild-index` builds it again, needed after a change of the index format). An index counts as built only if its log ends with "Index build completed". The input files are mounted read-only, so they must be real files in the data directory and not symlinks.
- In every round the order of the targets is rotated. Each target gets an empty page cache of the Docker VM, a fresh server container (`--memory 14g`, `--cpus 4`, `--memory-for-queries 12G` by default) and all queries with the cache cleared before each query. Meanwhile it samples the RSS of the server every 50 ms.
- Per query it takes the median over the rounds (`--rounds 3`). A failed query counts with twice the timeout. It checks that every query has the same result size in all rounds and builds.
- If the container was killed for lack of memory or the server died during a round, it says so and writes it into the Note, because all later queries of that round fail within milliseconds.

Per run it writes `sparqloscope/runs/<dataset>_<date>_<time>/` with `per_query.csv`, `summary.json`, `context.json` (machine, load, power, hashes, index time, round times), the raw YAML in `raw/`, the logs, and at the end `resources.md` from `resources.py` (index size, peak memory of the index build and of the server). All output of `qlever` and `docker` goes into the log of the run, so I can follow it with `tail -f`.

A third `--target` (for example a branch with a fix) gets its own row against the first one from the same rounds.

## 7. An index larger than the RAM

QLever reads the permutations and most of the vocabulary block by block from disk, so the index does not have to fit into the RAM. With the DBLP of section 3 (10 GB index) macOS keeps the whole index in the page cache after the first round, so I do not see how the layouts behave when they really have to read from the SSD. For that I use the current DBLP with citations (1.3 billion triples, about 25 GB index after the official Qleverfile, 5 GB download) in its own directory, because the Qleverfile takes all `*.gz` files:

```bash
mkdir -p ~/dev-builds/data/dblp-large && cd ~/dev-builds/data/dblp-large && qlever setup-config dblp && qlever get-data
```

In the Qleverfile I set `STXXL_MEMORY = 3G`, `"num-triples-per-batch": 1000000`, `MEMORY_FOR_QUERIES = 4G`, `CACHE_MAX_SIZE = 1G` and `TIMEOUT = 180s`. The Qleverfile says 20 GB RAM for the index build on the reference machine, on 2026-12-02 both builds were killed in the phase OSP/OPS at the limit of 6 GB (about 25 minutes in). Without a limit the legacy build got to the last step (`ql:has-pattern`, after 28 minutes) and was then killed at about 10 GB, the memory of the Docker VM. The reason is that QLever in the Docker VM (kernel linuxkit 7.0) never gives freed memory back to the system, as a workaround for a kernel bug (warning at the start of the index log), so the build keeps its peak. `--stxxl-memory` overrides `STXXL_MEMORY` for the index build, but for dblp-large it cannot go much lower than 3G: the merge of the external sorter keeps one block of 500 kB per sorted run and column in memory, and less memory means more runs. With 1G and 2G the build stopped with "Insufficient memory for merging", the bound is about 2.3G. With a VM of 14.6 GB the build still died in the last step (PSO/POS). So the runner always sets `QLEVER_DISABLE_KERNEL_BUG_WORKAROUND=1` for the index build and the server. On a kernel with the bug this risks corrupt data, so it checks that every query has the same result size in all rounds and both builds. Two indexes need about 50 GB on disk.

The server does not fit into 6 GB either. On 2026-12-03 both builds were killed at the queries `group-by-string-groupconcat` and `distinct-count-object-high-multiplicity` (query 60 and 61 of 105), so the rest of every round failed. The server needs about 3.4 GB after loading the index, and with `MEMORY_FOR_QUERIES = 4G` and `CACHE_MAX_SIZE = 1G` that is already more than 6 GB. The `GROUP_CONCAT` over all `dblp:signatureDblpName` builds hundreds of millions of characters, and with the workaround the server keeps that peak for the next query. With `--memory 9g` and without the workaround also for the server the container survived, but both queries then hit the limit of QLever itself ("Tried to allocate ... but only ... were available"). The split build needs much more memory here: `distinct-count-object-high-multiplicity` wants 8.6 GB in split and 4.6 GB in legacy, and `group-by-string-groupconcat` needs more than 4G in split. With `--memory-for-queries 11G` split still had only 8.2 GB free. So I run dblp-large with `--memory 14g --memory-for-queries 12G`, `--memory-for-queries` overrides `MEMORY_FOR_QUERIES` of the Qleverfile for the server. With these settings the run of 2026-12-03 had no failed query in both builds.

The runner always runs the server in a container with a memory limit that also counts the page cache inside the Docker VM, and empties that cache before every round. The index build has no limit by default, only the memory of the Docker VM (`--index-memory` sets one, `--stxxl-memory` overrides `STXXL_MEMORY`). A limit close to what the build needs does not always kill it, it can also hang at the limit for many minutes. For dblp-large only the data directory changes, the defaults are already the settings above.

The Docker VM has about 15 GB here, so the limit can be at most about 14g, more needs the settings of Docker Desktop. The limit is close to real but not exact: macOS can still cache the disk image of the VM outside of it. An exact limit only exists on Linux with cgroups (`systemd-run --scope -p MemoryMax=8G ...`).

## 8. The table

`RESULTS_sparqloscope.md` has the fixed conditions of my runs, the rules before a run and the meaning of every column (section 1 to 3 there). The script appends one row to `history.csv` and then writes the tables of `RESULTS_sparqloscope.md` again from it (`--render-only` does only that). The column Setup of `history.csv` is `docker <limit>, queries <X>, purge VM, no workaround` for every run of the current runner. The table only shows it in the Note if it differs from the fixed conditions.

## 9. Things to know

- Only ratios from the same run say something. Quiet machine, on AC, nothing else running (`context.json` has the load average and the power source).
- Many DBLP queries take only 10 to 50 ms on QLever, there the client time is noisy and single ratios mean little. For these the median over more rounds helps (`--rounds 5`).
- With 6 GB for queries some queries can fail that work with the 32 GiB of the paper. That is fine as long as both builds get the same memory, but I mention it in the evaluation.
- The full DBLP index took 3:35 min (legacy) and 4:14 min (split) on 2026-11-27, with about 7 GB peak memory and about 10 GB on disk.
- `qlever benchmark-queries` also reads the index statistics from the first `*.index-log.txt` in the data directory, the values `index_time` and `index_size` in the YAML can be from the other build. My runner does not use them.
