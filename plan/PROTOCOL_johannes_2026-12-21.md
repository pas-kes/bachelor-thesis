# Meeting with Johannes (2026-12-21)

My notes from the meeting, cleaned up. The goal for the next weeks: make the split layout faster and build it in properly. Points marked "(unclear)" I still have to ask Johannes about.

## 64-bit `GeoPoint`

- 32 bits per coordinate instead of 30, so 64 instead of 60 data bits.
- This is the branch `create_64bit_id_geo_wkt_type_field` (TODO 3.4). Since 2026-12-21 I am bringing it onto master and preparing it for a PR.

## Johannes' branch `64-bit-payloads` (#3073)

- Look at the join and sort parts.
- The main idea: columns with one datatype. If all values of a column have the same datatype, for example only integers, they can be compared bitwise without any datatype logic. The join gains the most from this.
- In the end measure it end to end with the split layout.
- My analysis of the branch is in TODO 1.16.

## Updates

- Benchmark the updates. Johannes suggested generating update streams and testing with them. I am setting this up for DBLP (TODO 4).
- The `LocalVocab` is bad for the performance, a small local vocabulary of one query is fine. (unclear) I understood that the expensive part is the `LocalVocab` of the updates, which every query carries along.
- Idea: the entries written into a `LocalVocab` should be bitwise comparable. This is not enough for the semantic `<`, but for sorting and equality it is.
  - Open question: do these entries get their own datatype?
  - Johannes' suggestion is a `SecondaryVocabIndex`: no primary `VocabIndex`, uniform indices, the bitwise order equals the semantic order, and `<` works on the bits with a total order.
  - (unclear) "LocalVocab plus if secondary equals it": probably a `LocalVocab` entry that equals an entry of the secondary vocabulary gets its index.
- The delta triples are stored row by row as `IdTriple`. With the split layout this has a padding problem.
- Both points are in TODO 3.11 and 2.7.

## Index build

- During the index build the columns are often only `VocabIndex`, so one datatype. Make this case faster.
- Johannes' commit d9e9b47cb ("Speed up the index builder for the split-column ID layout") in #3073 does this, see TODO 1.16 and 1.12.
