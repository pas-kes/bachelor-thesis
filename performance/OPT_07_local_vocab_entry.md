# OPT_07: the position cache of `LocalVocabEntry`

Section 2.5 of the TODO list.

## 1. Short version

A `LocalVocabEntry` (a word that is not in the index vocabulary, for example created by a `BIND` or an update) caches where it would be in the vocabulary. This cache is stored as two atomics of the bit representation of an `Id`. With the split `Id` each of them has 16 bytes. Atomics of 16 bytes are not lock-free on every platform, need a special instruction on x86-64 and an extra library (`libatomic`) on Linux, and make every `LocalVocabEntry` 16 bytes bigger.

## 2. Where in the code

- `LocalVocabEntry::lowerBoundInVocab_` and the matching upper bound in `src/index/LocalVocabEntry.h` (`CopyableAtomic<IdProxy>`, with a `TODO<pas-kes>` there).
- `CMakeLists.txt` links `libatomic` for the split layout on Linux because of these atomics.
- `alignas(16)` of `LocalVocabEntry` and `BasicLiteralOrIri`, which is only needed by the legacy `Id` (the pointer of a `LocalVocabIndex` is shifted by 4 bits).

## 3. Why it is slow

An atomic variable can be read and written by several threads at the same time without a lock. For 8 bytes every modern CPU does that with normal instructions. For 16 bytes it depends: x86-64 has `cmpxchg16b`, which works but is slower and is used even for a plain read. ARM64 has its own instructions. On Linux with GCC the compiler calls into `libatomic`, which may fall back to a lock. So something that is free with the legacy `Id` becomes a function call or a locked operation.

How much this costs in practice depends on how often `positionInVocab()` is called. It is called when local vocabulary entries are compared with entries of the vocabulary, for example in joins and sorts of results with `BIND` or updates. I have not measured it yet.

The `alignas(16)` is a smaller point: it wastes memory per entry in the split layout, where nothing needs it.

## 4. What I measured

Nothing yet. This is an open measurement: `positionInVocab()` with several threads, in both layouts.

## 5. How others solve it

- The usual C++ pattern for a value that is computed once and then only read is to compute it once and publish it with a flag: either `std::call_once`, or an atomic state (not computed, computing, done) plus the plain value, where readers first check the state with an acquire load. This keeps the hot read path to one small atomic load.
- A seqlock is another known pattern for data larger than a machine word that is read much more often than written: a counter is incremented before and after a write, and a reader retries if the counter changed.
- Apache Jena TDB2 and the legacy QLever `Id` avoid the problem by keeping an ID in 64 bits.

## 6. Possible solutions in QLever

1. Once-pattern: one atomic state per bound plus plain fields for datatype and payload. The value is written once before the state is set to done, and read only after the state is seen as done.
2. Separate atomics for datatype and payload, if a reader can live with a check that both belong together (for example by writing the payload first and the datatype last as the marker).
3. Only store the payload atomically, because the datatype of a vocabulary position is always the same (`VocabIndex`). Then it is an 8-byte atomic again. I have to check whether that is true for all cases.
4. Make `alignas(16)` depend on the layout (Johannes agreed to a separate PR for this). This only saves memory after the 16-byte atomics are gone, because a `std::atomic` of a 16-byte type is probably aligned to 16 bytes by itself (to check with `alignof`).

## 7. My choice and why

Option 3 first, because if it holds it is the smallest change and removes `libatomic` completely. Otherwise option 1. Before that I need the measurement, because if `positionInVocab()` is rare the gain is only the cleaner build on Linux.

## 8. How I check it

- A micro benchmark of `positionInVocab()` with 1 and with 10 threads, both layouts. The legacy build must not get slower.
- `sizeof(LocalVocabEntry)` before and after.
- The Linux build without `libatomic`.

## Sources

- C++ reference on `std::call_once`: https://en.cppreference.com/w/cpp/thread/call_once
- C++ reference on `std::atomic` and lock-free sizes: https://en.cppreference.com/w/cpp/atomic/atomic/is_always_lock_free
- Apache Jena TDB architecture (NodeId encoding): https://jena.apache.org/documentation/tdb/architecture.html
