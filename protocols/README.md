# Protocols of the thesis

One protocol per result that needs an explanation, named `PROTOCOL_<what>_<date>.md`. Sparqloscope runs need no protocol, the row in the main table and its note are enough.

Every protocol has the same structure as in the project: a line with the branch or PR, the question in a few sentences, a short result, then question, setup, method, results, interpretation, limits, open points and how to reproduce it. Open points also go to `../plan/TODO_thesis.md`.

The protocols of the project are listed in its [readme](https://github.com/pas-kes/bachelor-project/blob/main/README.md#protocols).

| Date | Protocol | Question | Short answer |
|---|---|---|---|
| 2026-12-09 | [PROTOCOL_count_distinct_inline_2026-12-09.md](PROTOCOL_count_distinct_inline_2026-12-09.md) | Why did COUNT DISTINCT get 2 times slower with P0? | Because of `AD_ALWAYS_INLINE` on `IdRef::operator Id()`, now removed. Underneath, the split `Id` is built on the stack from 5 small stores because of `padding_`. |
