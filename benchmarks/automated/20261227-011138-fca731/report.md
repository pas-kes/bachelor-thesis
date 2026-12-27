# Automated benchmark 20261227-011138-fca731

Submitted 2026-12-27T01:11:38, finished 2026-12-27 09:52, priority 5. Base `local-ai-base-567cd002-20261227004629` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261227004629 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-1fe28ddc-20261227004632 | `1fe28ddc4542 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

5 rounds, timeout 180s, 1 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261227004629 | legacy | `567cd002d252+dirty (local)` | 0 | 0.137 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1065 | 5290 | 139 | 0.88 to 1.04 |
| local-ai-base-567cd002-20261227004629 | split | `567cd002d252+dirty (local)` | 0 | 0.142 | 1.000 | 1.038 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1240 | 6150 | 157 | 0.95 to 1.05 |
| local-ai-log-inl-1fe28ddc-20261227004632 | legacy | `1fe28ddc4542 (local)` | 0 | 0.135 | 0.986 | 0.986 | 0.986 | 0.99 / 0.99 | 0 | 0 | base | base | 137 | 0.93 to 1.05 |
| local-ai-log-inl-1fe28ddc-20261227004632 | split | `1fe28ddc4542 (local)` | 0 | 0.140 | 0.984 | 1.022 | 0.984 | 0.98 / 0.98 | 0 | 0 | base | base | 147 | 0.93 to 1.04 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-ai-log-inl-1fe28ddc-20261227004632 legacy on the index of 567cd002d252+dirty (local), local-ai-log-inl-1fe28ddc-20261227004632 split on the index of 567cd002d252+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ai-log-inl-1fe28ddc-20261227004632 | legacy |  |  |  |  |  |  |  |
| local-ai-log-inl-1fe28ddc-20261227004632 | split |  |  |  |  |  |  |  |

Slowest queries of local-ai-log-inl-1fe28ddc-20261227004632 (legacy): `date-year` 0.99

Slowest queries of local-ai-log-inl-1fe28ddc-20261227004632 (split): `date-year` 0.98

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-ai-base-567cd002-20261227004629 legacy | local-ai-base-567cd002-20261227004629 split | local-ai-log-inl-1fe28ddc-20261227004632 legacy | local-ai-log-inl-1fe28ddc-20261227004632 split |
|---|---|---|---|---|---|
| `date-year` | 1 | 0.137 | 0.142 | 0.135 (0.99) | 0.140 (0.98) |

</details>
