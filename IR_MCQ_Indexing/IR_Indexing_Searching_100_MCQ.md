# Information Retrieval: 100 Multiple-Choice Questions
## Indexing and Searching

1. For which situation do the slides recommend sequential (online) search over building an index?
A. The text is small (a few megabytes) and the collection changes very often
B. The collection is large and updated at regular intervals such as daily
C. The collection is a journal archive queried constantly by many users
D. Index space is cheap and the text rarely changes after it is stored
Answer: A. The text is small (a few megabytes) and the collection changes very often
Explanation: Slide 2: sequential search suits small texts, very volatile collections, or cases where the space of an index cannot be afforded.

2. What does it mean for a collection to be “semi-static”, as used when deciding to build an index?
A. It is updated at regular intervals, such as daily, rather than with constant single-word insertions
B. It never changes once the index has been built, so it is only ever read afterwards
C. It receives thousands of single-word insertions every second without any pause
D. It is small enough, a few megabytes, that scanning it each time is cheap
Answer: A. It is updated at regular intervals, such as daily, rather than with constant single-word insertions
Explanation: Slide 2 and notes: indices pay off for large, semi-static collections, updated at reasonably regular intervals, not thousands of single-word insertions per second.

3. What approach do the slides say works best for medium databases of up to about 200 MB?
A. Purely sequential search with no preprocessing of the text
B. Techniques that combine indexed and sequential search
C. A suffix tree over every position of the text
D. Only signature files, because they use no extra memory
Answer: B. Techniques that combine indexed and sequential search
Explanation: Slide 2: for medium databases, up to about 200 MB, the most successful techniques combine the two (the index narrows the search, then online search finishes it).

4. In the deck’s notation, what does m stand for?
A. The size of the text database being searched
B. The main memory available for building the index
C. The size of a piece of text added or deleted
D. The length of the pattern, with m much smaller than n
Answer: D. The length of the pattern, with m much smaller than n
Explanation: Slide 3: n is the size of the text database, m the pattern length (m much smaller than n), M the main memory, and n′ the size of text added or deleted.

5. How long does it take to look up a word of length m in a trie, according to the slides?
A. O(m), however many strings are stored
B. O(log n), where n is the number of strings stored
C. O(n), because every stored string may be compared
D. O(m·n), because each stored string is tried in turn
Answer: A. O(m), however many strings are stored
Explanation: Slide 4: the cost of a trie lookup is O(m) for a word of length m, independent of how many strings are stored.

6. In an inverted file, what is the “vocabulary”?
A. The list of all text positions at which each indexed word occurs in the text
B. The set of all different words in the text, lower-cased, with stopwords left out
C. The sorted list of all suffixes, one for each indexed position in the text
D. The table of bit masks that records which words occur in each block
Answer: B. The set of all different words in the text, lower-cased, with stopwords left out
Explanation: Slide 5: the vocabulary is the set of all different words, lower-cased, with stopwords such as “is” and “a” left out; the occurrences are the position lists.

7. Using the sample inverted index, which word would NOT appear in the vocabulary?
A. made
B. letters
C. many
D. is
Answer: D. is
Explanation: Slide 5: stopwords such as “is” and “a” are left out of the vocabulary; made, letters and many are all indexed.

8. According to the sample index, at which character positions does the word “words” occur?
A. 11 and 19
B. 28 and 33
C. 50 and 60
D. 33 and 40
Answer: D. 33 and 40
Explanation: Slide 5: the sample index lists words → 33, 40 (text → 11, 19; many → 28; made → 50; letters → 60).

9. What advantage do the slides give for indexing WORD positions instead of character positions?
A. Word positions simplify phrase and proximity queries
B. Word positions jump straight to the match in the text
C. Word positions make the vocabulary smaller than character positions
D. Word positions remove the need to handle stopwords
Answer: A. Word positions simplify phrase and proximity queries
Explanation: Slide 5: word positions simplify phrase and proximity queries; character positions jump straight to the match.

10. How does the size of the vocabulary grow with the text size n, according to the slides?
A. Linearly, as O(n), because every word is new
B. Logarithmically, so it never exceeds a few kilobytes
C. Sublinearly, as O(n^β) with β between 0.4 and 0.6 in practice
D. Quadratically, as O(n²), because of all word pairs
Answer: C. Sublinearly, as O(n^β) with β between 0.4 and 0.6 in practice
Explanation: Slide 6: by Heaps’ law the vocabulary grows as O(n^β), with β between 0.4 and 0.6 (about 5 MB for 1 GB of TREC-2).

11. Why does the occurrences part of an inverted index need O(n) extra space?
A. Every distinct word is stored once for each block
B. Every stopword needs its own pointer to the text
C. Every indexed word in the text is referenced once
D. Every suffix of the text needs a pointer in the file
Answer: C. Every indexed word in the text is referenced once
Explanation: Slide 6: every indexed word in the text is referenced once, so the extra space is O(n) (30–40% of the text size, even without stopwords).

12. A full inverted index is built on a 1 GB text, and the occurrences take 30–40% of the text size. Roughly how large are the occurrences?
A. About 5 MB
B. About 50 MB
C. About 300 to 400 MB
D. About 1 GB
Answer: C. About 300 to 400 MB
Explanation: Slide 6. Steps: 1 GB ≈ 1,000 MB; 30% × 1,000 MB = 300 MB; 40% × 1,000 MB = 400 MB; so about 300–400 MB (the vocabulary adds only about 5 MB).

13. Why does block addressing shrink an inverted index to about 5% of the text?
A. Pointers get smaller, and repeats inside one block collapse into a single entry
B. Stopwords are replaced by bit masks, and the masks need less space than pointers
C. The vocabulary is compressed with a Huffman code, and occurrences are then dropped
D. Exact positions are kept only for the rarest words, and the others are removed
Answer: A. Pointers get smaller, and repeats inside one block collapse into a single entry
Explanation: Slides 6 and 8: block addressing points to blocks instead of exact positions, so pointers are smaller (fewer blocks) and repeats in a block become one entry.

14. In Table 8.1, for a large (2 GB) text with stopwords not indexed, full word addressing needs 35% of the text and 256 blocks need 0.5%. How many times smaller is the 256-block index?
A. About 7 times
B. About 70 times
C. About 700 times
D. About 2 times
Answer: B. About 70 times
Explanation: Slide 7. Steps: 35% ÷ 0.5% = 70, so the 256-block index is about 70 times smaller.

15. What is the catch of using only 256 blocks, according to Table 8.1?
A. The index becomes larger than a full inverted index once the text passes 200 MB
B. Beyond about 200 MB it stops working well, as each block becomes too large to scan
C. Phrase queries can no longer be answered at all once blocks are used for the text
D. The vocabulary can no longer be kept in main memory when only 256 blocks exist
Answer: B. Beyond about 200 MB it stops working well, as each block becomes too large to scan
Explanation: Slide 7: with 256 blocks, the index stops working well beyond about 200 MB because each block becomes too large to scan.

16. In the block-addressed sample index (four blocks), which blocks does the word “text” point to?
A. Block 3 only
B. Blocks 1 and 2
C. Blocks 3 and 4
D. Blocks 1 and 3
Answer: B. Blocks 1 and 2
Explanation: Slide 8: the entry for text is “1, 2”; words is block 3 (two hits, one entry); letters and made are block 4; many is block 2.

17. Why is block addressing a poor fit for remote text such as the Web?
A. Blocks cannot be created for text that is written in HTML or other markup tags
B. The pointers become too large to fit in 16 bits when the text is a remote one
C. The text must be at hand at search time, so matching blocks can be scanned
D. Block addresses cannot be sorted into text order, so lists could not be merged
Answer: C. The text must be at hand at search time, so matching blocks can be scanned
Explanation: Slide 8: exact positions are lost, so phrase and proximity queries must scan matching blocks online, which requires the text to be available at search time.

18. Which sequence correctly lists the three steps of searching an inverted index?
A. Vocabulary search, retrieve occurrences, manipulate occurrences
B. Retrieve occurrences, vocabulary search, rank documents
C. Manipulate occurrences, vocabulary search, retrieve text
D. Vocabulary search, scan the text, build the signature
Answer: A. Vocabulary search, retrieve occurrences, manipulate occurrences
Explanation: Slide 9: step 1 vocabulary search, step 2 retrieve occurrences, step 3 manipulate occurrences (phrases, proximity, Boolean operators).

19. Which vocabulary structure cannot answer prefix or range queries?
A. A trie
B. A sorted list searched by binary search
C. A hash table
D. A suffix array of the vocabulary
Answer: C. A hash table
Explanation: Slide 9: hashing and tries find a word in O(m), but hashing cannot do prefix or range queries; a sorted list with binary search costs O(log n) and is competitive.

20. When solving a phrase query, one occurrence list has 10 positions and the other 1,000,000. What do the slides suggest?
A. Binary-search each item of the short list in the long list, not walking both in step
B. Walk both lists in step, which is always the cheapest option for a phrase query
C. Discard the long list and scan the text itself for each position of the short list
D. Merge both lists into a trie first and then compare every pair of its entries
Answer: A. Binary-search each item of the short list in the long list, not walking both in step
Explanation: Slide 9: if one list is much shorter, as Zipf’s law makes common, binary-search its items in the longer list instead of walking both in step.

21. A text of 8 GB is indexed with 1 GB of main memory using partial indices merged in pairs. How many partial indices and merge levels result?
A. 8 partial indices and 3 levels
B. 8 partial indices and 8 levels
C. 3 partial indices and 8 levels
D. 16 partial indices and 4 levels
Answer: A. 8 partial indices and 3 levels
Explanation: Slide 10: there are O(n/M) partial indices and log₂(n/M) merge levels. Steps: n/M = 8 GB ÷ 1 GB = 8 partial indices; log₂ 8 = 3 merge levels.

22. Why is merging two partial inverted indices fast, according to the slides?
A. The lists only need concatenating
B. Both indices are stored as a single trie in memory
C. The posting lists are re-sorted with a linear-time sort
D. The text must be read again only for repeated words
Answer: A. The lists only need concatenating
Explanation: Slide 10: each level above merges pairs, and merging is fast because the lists only need concatenating.

23. What is a suffix in the context of suffix trees and suffix arrays?
A. The string from an indexed position to the end of the text
B. A word that ends at an indexed position of the text
C. The last word of each block of the text
D. A stem obtained by removing the ending of a word
Answer: A. The string from an indexed position to the end of the text
Explanation: Slide 11: a suffix runs from a position to the end of the text; index points select which suffixes are retrievable (indexing only word beginnings behaves like an inverted index).

24. How does a Patricia tree reduce the size of a suffix tree?
A. It stores only the suffixes that begin with a vowel
B. It compresses unary paths, giving O(n) nodes instead of O(n²)
C. It replaces each edge label with a signature
D. It keeps only word beginnings as index points
Answer: B. It compresses unary paths, giving O(n) nodes instead of O(n²)
Explanation: Slide 11: a suffix tree is a trie over all suffixes, compacted into a Patricia tree where unary paths are compressed, so it has O(n) nodes instead of O(n²).

25. A suffix tree needs 12–24 bytes per node, giving 120–240% overhead. For a 50 MB text, roughly how much space does the tree need?
A. About 5 to 10 MB
B. About 20 MB
C. About 60 to 120 MB
D. About 600 to 1,200 MB
Answer: C. About 60 to 120 MB
Explanation: Slide 11. Steps: 120% × 50 MB = 60 MB; 240% × 50 MB = 120 MB; so about 60–120 MB, more than the text itself.

26. For which applications do the slides recommend suffix structures over inverted files?
A. Small texts that change thousands of times per second and cannot afford any index
B. Natural-language collections whose users query only single words, most of the time
C. Complex queries, phrases, and texts with no notion of “word”, such as DNA data
D. Office systems whose text is small and rarely queried, where space matters most
Answer: C. Complex queries, phrases, and texts with no notion of “word”, such as DNA data
Explanation: Slide 11: use suffix structures for complex queries, phrases, and texts with no notion of word; for word queries, inverted files win. Signature files suit office systems (slide 29).

27. A team must index DNA sequences, in which there are no words and any substring may be queried. Which index fits best?
A. A word-oriented inverted file, in which every key is a word of the text vocabulary
B. A signature file with one mask per word, in which the false drops are checked online
C. A suffix array (or tree), which sees the text as one long string
D. Sequential search only, since a text of DNA symbols cannot be indexed in any way
Answer: C. A suffix array (or tree), which sees the text as one long string
Explanation: Slides 11 and 16: inverted files assume words; suffix structures suit texts with no notion of word, such as genetic databases.

28. What exactly is a suffix array?
A. A table of bit masks, one for each block, each built by OR-ing the signatures of its words
B. A vocabulary of the different words, each with a list of the positions where it occurs
C. The sorted list of pointers to the suffixes, from the suffix tree’s leaves read left to right
D. A trie over all the suffixes in which the unary paths have been compressed into one edge
Answer: C. The sorted list of pointers to the suffixes, from the suffix tree’s leaves read left to right
Explanation: Slide 12: a suffix array is just the pointers, sorted by the suffix they point to; one pointer per suffix means about 40% overhead.

29. In the sample suffix array, “text has many…” (pointer 19) comes before “text. A text…” (pointer 11). What does this show?
A. Pointers are stored in increasing order of their text position
B. Suffixes are stored in lexicographic order of the text they point to
C. Words that occur more often are placed first in the array
D. The array is ordered by the length of each suffix
Answer: B. Suffixes are stored in lexicographic order of the text they point to
Explanation: Slide 12: the array lists the suffixes in sorted order (… text 19, text 11 …), unlike an inverted list, which stores 11, 19 sorted by position.

30. What is the purpose of the supra-index of a suffix array?
A. A compressed copy of the whole suffix array that is kept in main memory at all times
B. A set of bit masks that rejects every block that cannot contain the searched pattern
C. A trie over the vocabulary that replaces the array when the text is a large collection
D. A sample of one entry in every b, with its first ℓ characters, kept in memory
Answer: D. A sample of one entry in every b, with its first ℓ characters, kept in memory
Explanation: Slide 12: the supra-index samples one entry in b with its first ℓ characters; it fits in memory and cuts disk accesses.

31. A suffix array has 1,200 entries and a supra-index samples one entry in every b = 3. How many entries does the supra-index hold?
A. 120 entries
B. 400 entries
C. 1,200 entries
D. 3,600 entries
Answer: B. 400 entries
Explanation: Slide 12: the supra-index samples one entry in b. Steps: 1,200 ÷ 3 = 400 entries.

32. How does a suffix array with a vocabulary supra-index differ from an inverted index?
A. The suffix array can find only substrings, while the inverted file can find only words
B. Only in the order of each word’s occurrences: following text, or by position
C. The inverted file stores the suffixes of the text, while the array stores its words
D. The suffix array needs no pointers into the text, while the inverted file needs them
Answer: B. Only in the order of each word’s occurrences: following text, or by position
Explanation: Slide 12: “text” points to 19, 11 in the suffix array (sorted by following text) and to 11, 19 in an inverted list (sorted by position).

33. To find all suffixes starting with “made”, which pair of limits do two binary searches use?
A. Suffixes S with “made” ≤ S < “mada”
B. Suffixes S with “made” ≤ S < “madf”
C. Suffixes S with “mad” ≤ S < “made”
D. Suffixes S with “made” ≤ S < “makers”
Answer: B. Suffixes S with “made” ≤ S < “madf”
Explanation: Slide 13: to find “text” the array is searched for suffixes with “text” ≤ S < “texu”; the upper limit is the next possible string (here, “madf”).

34. Compare how a suffix tree and a suffix array search for a word of length m in a text of size n.
A. The tree takes O(log n) by binary search; the array takes O(m) with a simple trie
B. Both take O(n), because both of them must scan the whole text for every query word
C. The tree takes O(m); the array takes O(log n) by binary search
D. The tree takes O(m·n); the array takes O(n) because its pointers are sorted in order
Answer: C. The tree takes O(m); the array takes O(log n) by binary search
Explanation: Slide 13: suffix tree O(m), suffix array O(log n); a phrase is searched as one pattern.

35. Why is disk the bottleneck when searching a suffix array, and how is it eased?
A. The array must be sorted again for each query; building a vocabulary avoids that cost
B. Pointers must be decoded from gaps at each step; a Huffman code removes the decoding
C. The text must be decompressed for each probe; a Hu-Tucker code removes that decoding
D. Each binary-search step is a random seek; an in-memory supra-index cuts disk time to ~25%
Answer: D. Each binary-search step is a random seek; an in-memory supra-index cuts disk time to ~25%
Explanation: Slide 13: each probe of the binary search is a random seek; starting in the in-memory supra-index cuts disk time to about 25%, and head-aware binary search saves another 40–60%.

36. How does the prefix-doubling method improve on sorting suffix pointers directly in main memory?
A. It sorts only the word beginnings of the text, so the worst case is O(n) as a result
B. It builds a trie and reads its leaves, so that no access to the text is ever needed
C. It merges blocks using counters, so that no sorting at all is needed for the array
D. It bucket-sorts by 1, 2, 4, 8… letters: average O(n log log n), text read only first
Answer: D. It bucket-sorts by 1, 2, 4, 8… letters: average O(n log log n), text read only first
Explanation: Slide 14: direct sorting is O(n log n) string comparisons with random text accesses; prefix doubling makes each round O(n), with worst case O(n log n) and average O(n log log n).

37. How is a suffix array built for a text larger than memory, and how fast is it?
A. Block by block with a trie, then merge the tries; about 8 MB/min, as fast as an inverted index
B. In a single pass that builds a signature for every suffix; about 12 MB/min, no slower than the other indices
C. Block by block: build, count suffixes between entries, merge by counters; 0.8 MB/min, 5–10× slower than inverted
D. By sorting all the pointers directly on disk with no blocks; about 80 MB/min on the 250 MB text
Answer: C. Block by block: build, count suffixes between entries, merge by counters; 0.8 MB/min, 5–10× slower than inverted
Explanation: Slide 14: steps a–c build, count and merge without touching the text; speed 0.8 MB/min on 250 MB, which is 5–10 times slower than building an inverted index.

38. How is the signature of a block of text built in a signature file?
A. Each word is hashed to a B-bit mask; the block’s mask is the AND of its b words’ masks
B. Each block stores the exact positions of every one of the words that it contains in it
C. The block’s mask is the hash of the whole block of text taken as a single long string
D. Each word is hashed to a B-bit mask; the block’s mask is the OR of its b words’ masks
Answer: D. Each word is hashed to a B-bit mask; the block’s mask is the OR of its b words’ masks
Explanation: Slide 15: each block of b words gets a B-bit mask that is the OR of its words’ signatures.

39. A query word has signature W. When does a block pass the signature test?
A. When W & Bᵢ = 0, that is, the query mask and the block mask have no bit in common
B. When W & Bᵢ = W: every bit set in W is also set in the block mask Bᵢ
C. When W = Bᵢ, that is, the two masks are exactly equal to each other, bit for bit
D. When W | Bᵢ = W, that is, the block mask adds no new bit to the query signature
Answer: B. When W & Bᵢ = W: every bit set in W is also set in the block mask Bᵢ
Explanation: Slide 15: keep blocks where W & Bᵢ = W; if a query bit is missing from a block’s mask, the word is not there.

40. What is a “false drop” in a signature file?
A. A block whose mask has all the query bits although the word is not in the block
B. A block that really contains the query word but fails the signature test on its mask
C. A word that is dropped from the index because it is a stopword with a common mask
D. A query bit that is missing from the masks of every block of text in the whole file
Answer: A. A block whose mask has all the query bits although the word is not in the block
Explanation: Slide 15: all bits present does not prove the word is there; such a block is a false drop, so every candidate block is checked online.

41. Using the sample masks (made = 001100; blocks B1 = 000101, B2 = 110101, B3 = 100100, B4 = 101101), which blocks pass the test for “made”?
A. Only B4
B. B1 and B2
C. B2 and B4
D. B3 only
Answer: A. Only B4
Explanation: Slide 15. Steps: W = 001100. B1: 000101 & 001100 = 000100 ≠ W; B2: 110101 & 001100 = 000100 ≠ W; B3: 100100 & 001100 = 000100 ≠ W; B4: 101101 & 001100 = 001100 = W. Only B4 passes (a real match).

42. For the query “letters” (signature 100001), which blocks pass the test and which of them is a false drop? (Masks as on the slide; “letters” occurs only in block 4.)
A. B1 and B3 pass; B1 is a false drop
B. B2 and B4 pass; B2 is a false drop
C. Only B4 passes; there is no false drop
D. B2, B3 and B4 pass; B3 is a false drop
Answer: B. B2 and B4 pass; B2 is a false drop
Explanation: Slide 15. Steps: W = 100001. B2: 110101 & 100001 = 100001 = W → passes; B4: 101101 & 100001 = 100001 = W → passes; B1: 000101 & 100001 = 000001 ≠ W; B3: 100100 & 100001 = 100000 ≠ W. The word is only in block 4, so B2 is a false drop.

43. For the query “text” (signature 000101), the word occurs in blocks 1 and 2. How many false drops occur?
A. None
B. One
C. Two
D. Three
Answer: B. One
Explanation: Slide 15. Steps: W = 000101. B1 = 000101 → passes (real); B2 = 110101: 110101 & 000101 = 000101 → passes (real); B3 = 100100: & = 000100 ≠ W; B4 = 101101: & = 000101 → passes, but “text” is not in block 4. One false drop (B4).

44. The slide reports a 10% overhead giving about 2% false drops and 20% overhead giving 0.046%. What trade-off does this show?
A. A larger signature file raises the false-drop rate but searches faster
B. A larger signature file lowers the false-drop rate, but costs more space
C. A smaller signature file removes all false drops but needs more blocks
D. Overhead and false drops are unrelated to the size of the masks
Answer: B. A larger signature file lowers the false-drop rate, but costs more space
Explanation: Slide 15: more bits per block means fewer false drops (2% at 10% overhead, 0.046% at 20%); the design problem is keeping false drops rare while keeping the file short.

45. At the best setting each word sets ℓ bits and the false-drop rate is (1/2)^ℓ. What is the rate when ℓ = 5?
A. 1/5 = 20%
B. 1/10 = 10%
C. 1/32 ≈ 3.1%
D. 1/64 ≈ 1.6%
Answer: C. 1/32 ≈ 3.1%
Explanation: Slide 15: false-drop rate = (1/2)^ℓ. Steps: (1/2)^5 = 1/32 = 0.03125, about 3.1%.

46. Why do phrase queries get better, not worse, with signature files?
A. A phrase’s words must share a block, so OR-ing their masks filters more; blocks overlap by j words
B. Phrases are stored as a single word in the vocabulary, so the same test applies to them
C. Phrase signatures are shorter than word signatures, which reduces the number of false drops
D. The blocks are always chosen to be exactly one phrase long, so no false drop can happen
Answer: A. A phrase’s words must share a block, so OR-ing their masks filters more; blocks overlap by j words
Explanation: Slide 15: phrases improve because the query masks are OR-ed and all the words must be in one block; blocks overlap by j words so no phrase is split.

47. What is the main weakness of signature files compared with the other indices?
A. Construction needs 4–8 MB per minute of merging
B. Search is a linear scan, about 12 seconds for 250 MB
C. The index is 120–240% of the text size
D. Phrase queries are slower as phrases get longer
Answer: B. Search is a linear scan, about 12 seconds for 250 MB
Explanation: Slides 15–16: signature files have a low overhead (10–20%) and are trivial to build, but search is linear (about 12 s for 250 MB).

48. According to the verdict of the three-index comparison, which index is the most adequate in practice?
A. The inverted file; the others survive in niches
B. The suffix array, because it has no false drops
C. The signature file, because it needs the least space
D. The suffix tree, because it searches in O(m)
Answer: A. The inverted file; the others survive in niches
Explanation: Slide 16: inverted files are the most adequate index in practice; the others survive in niches.

49. How does phrase searching behave as phrases get longer in the three indices?
A. Inverted file: slower; suffix array: no slowdown; signature file: fewer false drops
B. Inverted file: no slowdown; suffix array: slower; signature file: more false drops
C. Inverted file: faster; suffix array: slower; signature file: slower
D. All three behave the same, because a phrase is always one pattern
Answer: A. Inverted file: slower; suffix array: no slowdown; signature file: fewer false drops
Explanation: Slide 16: inverted files merge lists and are slower as phrases grow; suffix arrays search one pattern with no slowdown; signature files improve (fewer false drops).

50. Match each index with its “best for” niche in the comparison.
A. Suffix array: small, rarely queried text; signature file: complex queries and genetic data
B. Suffix array: most applications; signature file: complex queries and phrases of any length
C. Suffix array: Web search engines; signature file: journal archives of regular, daily updates
D. Suffix array: complex queries and genetic data; signature file: small, rarely queried text
Answer: D. Suffix array: complex queries and genetic data; signature file: small, rarely queried text
Explanation: Slide 16 (and 29): suffix arrays suit complex queries and genetic data; signature files suit small, rarely queried text such as office systems.

51. Why can union and intersection of two index results be done in one linear pass?
A. The leaves are sorted document lists, so each operation outputs another sorted list
B. Each leaf is stored as a bit mask that can be OR-ed directly with the mask of the next one
C. The lists are first converted into a trie, and the trie is then walked once for each query
D. Only the first document of each list needs to be compared, since the rest follow in order
Answer: A. The leaves are sorted document lists, so each operation outputs another sorted list
Explanation: Slide 17: leaves are sorted document lists, so every union or intersection is one linear pass that outputs another sorted list.

52. With a = {1, 4, 6}, b = {2, 4} and c = {4, 6, 7}, what does (a OR b) AND c return?
A. {1, 2, 4, 6}
B. {4}
C. {4, 6}
D. {4, 6, 7}
Answer: C. {4, 6}
Explanation: Slide 17. Steps: a OR b = {1, 2, 4, 6}; intersect with c = {4, 6, 7} gives {4, 6}.

53. With a = {1, 4, 6}, b = {2, 4} and c = {4, 6, 7}, what does (a AND b) OR c return?
A. {4}
B. {1, 2, 4, 6, 7}
C. {4, 6, 7}
D. {6, 7}
Answer: C. {4, 6, 7}
Explanation: Slide 17 sets. Steps: a AND b = {1, 4, 6} ∩ {2, 4} = {4}; OR with c = {4, 6, 7} gives {4, 6, 7}.

54. The slides say a Boolean tree can be simplified before evaluation. Which simplification is given?
A. a OR (a AND b) = a
B. a AND (a OR b) = b
C. a OR (a AND b) = a AND b
D. a AND (a AND b) = a OR b
Answer: A. a OR (a AND b) = a
Explanation: Slide 17: trees can be simplified first, for example a OR (a AND b) = a.

55. In which order do the three phases of Boolean search proceed?
A. Rank all documents, find the exact positions, then filter the qualifying ones afterwards
B. Find qualifying documents, rank them, then find exact positions in opened documents
C. Find exact positions in all documents, then rank them, and filter them at the very end
D. Find qualifying documents, find exact positions in all of them, and then rank the results
Answer: B. Find qualifying documents, rank them, then find exact positions in opened documents
Explanation: Slide 17: phase 1 decides which documents qualify, phase 2 ranks them, phase 3 finds exact positions only in documents the user opens, so no work is wasted.

56. How do full evaluation and lazy evaluation of Boolean queries differ?
A. Full evaluation delivers results on demand; lazy evaluation computes both operands at once
B. Full evaluation uses signatures for the leaves; lazy evaluation uses only the vocabulary
C. Full evaluation computes both operands; lazy evaluation delivers results on demand
D. Full evaluation needs sorted lists as its input; lazy evaluation requires unsorted lists
Answer: C. Full evaluation computes both operands; lazy evaluation delivers results on demand
Explanation: Slide 17: full evaluation computes both operands completely (sizes are known, so a short list can be binary-searched in a long one); lazy evaluation delivers results on demand.

57. When does the cost of Boolean evaluation hurt users most?
A. When the final answer is as large as the intermediate results
B. When all lists are binary-searched into each other
C. When the query tree has been simplified beforehand
D. When intermediate results are huge but the final answer is small
Answer: D. When intermediate results are huge but the final answer is small
Explanation: Slide 17: the cost is linear in the intermediate results, which can dominate when the final answer is small.

58. What is the cost of the brute-force search algorithm for a pattern of length m in a text of length n?
A. Worst case O(n); average O(n/m), because it skips characters of the text while searching
B. Worst case O(mn); average O(n): a mismatch usually comes after O(1) comparisons
C. Worst case O(m + n); average O(m), because the pattern is compared against a prefix
D. Worst case O(mn) and average O(mn) as well, since every window needs m comparisons
Answer: B. Worst case O(mn); average O(n): a mismatch usually comes after O(1) comparisons
Explanation: Slide 18: brute force tries every window position; worst case O(mn), average O(n).

59. What property distinguishes Knuth-Morris-Pratt (KMP) from brute force in the worst case?
A. The text pointer never moves back: at most 2n comparisons, the first linear worst case
B. It inspects only one text character in every m, which gives O(n/m) even in the worst case
C. It reads the window backwards and shifts by the longest prefix recognized by an automaton
D. It uses a bit mask per character to check the whole window in parallel in a machine word
Answer: A. The text pointer never moves back: at most 2n comparisons, the first linear worst case
Explanation: Slide 19: KMP reuses what already matched; the text pointer never moves back, so at most 2n comparisons.

60. For the pattern “abracadabra”, what is the KMP value next[7]?
A. 0
B. 1
C. 4
D. 7
Answer: B. 1
Explanation: Slide 19: the next table for abracadabra is 0 0 0 0 1 0 1 0 0 0 0 4 for j = 1…12, so next[7] = 1.

61. The window matched “abracab” and failed at j = 7, where next[7] = 1. According to the slide, how many window positions can be skipped safely?
A. 1
B. 4
C. 5
D. 7
Answer: C. 5
Explanation: Slide 19: matched “abracab” and failed at j = 7; since next[7] = 1, 5 window positions can be skipped safely.

62. The KMP next function depends on what, and what does it cost to build?
A. Only on the pattern, in O(m) time
B. On the text and the pattern, in O(mn) time
C. Only on the text, in O(n) time
D. On the alphabet size, in O(σ) time
Answer: A. Only on the pattern, in O(m) time
Explanation: Slide 19: next[j] depends only on the pattern: O(m) to build.

63. What does Aho-Corasick add to KMP, and what is its search cost?
A. It handles errors in the pattern by dynamic programming, and searches in O(kn) overall
B. It checks the window backwards with two heuristics, and searches in O(n log(m)/m) overall
C. It simulates an automaton with bits inside a word, and searches in O(mn/w) in the worst case
D. It handles many patterns in a trie with failure transitions: O(n) for any number
Answer: D. It handles many patterns in a trie with failure transitions: O(n) for any number
Explanation: Slide 19: Aho-Corasick puts all patterns in a trie; build O(m) total, search O(n) with at most 2n inspections.

64. Aho-Corasick searches a text of n = 5,000 characters for 40 patterns. By the slide’s bound, at most how many inspections?
A. 5,000
B. 10,000
C. 200,000
D. 400,000
Answer: B. 10,000
Explanation: Slide 19: search is O(n) however many patterns there are, at most 2n inspections. Steps: 2 × 5,000 = 10,000 (the number of patterns does not matter).

65. Searching “abracadabra”, after matching the suffix “abra” a “b” mismatches. The match heuristic allows a shift of 7 and the occurrence heuristic a shift of 5. What does Boyer-Moore do?
A. Shifts by 5, the shorter, to be safe
B. Shifts by 12, the sum of both
C. Shifts by 7, the longer of the two
D. Shifts by 2, the difference of both
Answer: C. Shifts by 7, the longer of the two
Explanation: Slide 20: the algorithm takes whichever shift is longer; the match heuristic says shift 7, occurrence says 5, so shift by 7.

66. Which Boyer-Moore variant uses the character just AFTER the window, and when is it best?
A. BM-Horspool, which is best for long patterns
B. Simplified BM, which is best for many patterns
C. Commentz-Walter, which is best for short patterns
D. BM-Sunday, which is best for short patterns
Answer: D. BM-Sunday, which is best for short patterns
Explanation: Slide 20: BM-Horspool uses the window’s last character; BM-Sunday uses the character after the window (best for short patterns); Commentz-Walter handles many patterns.

67. Why is the average Boyer-Moore time O(n log(m)/m) called “sublinear”?
A. Many text characters are never inspected at all
B. The preprocessing takes less than O(m) time
C. The worst case is O(n) rather than O(mn)
D. The algorithm works only for alphabets of size log m
Answer: A. Many text characters are never inspected at all
Explanation: Slide 20: on average many text characters are never inspected; the worst case is still O(mn) and preprocessing is O(m + σ).

68. In Shift-Or, how is a match reported, and what speedup does bit-parallelism give?
A. A match is reported when bit 1 of D is 1; the worst case is O(mn/m), a speedup up to m
B. A match is reported when D is all ones; the worst case is O(n/w), a speedup up to n
C. A match is reported when D equals B[c]; the worst case is O(mnw), a slowdown of up to w
D. A match is reported when bit m of D is 0; worst case O(mn/w), a speedup up to w
Answer: D. A match is reported when bit m of D is 0; worst case O(mn/w), a speedup up to w
Explanation: Slide 21: D′ = (D << 1) | B[Tⱼ], D starts as all ones, and a match is reported when bit m is 0; worst case O(mn/w), a speedup of up to w = 32 or 64.

69. How do BDM and BNDM find the shift of the window?
A. They read the window forwards and shift by the failure transition of the node they reached
B. They compare the first and last characters of the window and shift by the pattern length m
C. They read the window backwards in a suffix automaton of the reversed pattern, shifting to the longest prefix
D. They compute a signature of the window and shift the window to the next block of the text
Answer: C. They read the window backwards in a suffix automaton of the reversed pattern, shifting to the longest prefix
Explanation: Slide 21: build the suffix automaton of the reversed pattern, read the window backwards, each final state marks a pattern prefix; BNDM is the bit-parallel version.

70. On random text over 64 letters, which algorithms came out best, and how did KMP fare?
A. KMP and Shift-Or were best; BNDM was slower than brute force
B. BNDM and BM-Sunday were best; KMP was slower than brute force
C. BM-Sunday and KMP were best; Shift-Or was slowest
D. Agrep was best; BNDM was slower than brute force
Answer: B. BNDM and BM-Sunday were best; KMP was slower than brute force
Explanation: Slide 22: random text, 64 letters: BNDM and BM-Sunday lead, with BM and BDM close behind; KMP is slower than brute force.

71. On English text, why did Agrep beat all the other algorithms by far?
A. It uses a signature file over the text
B. It uses a suffix array built on compressed text
C. It is the only algorithm that supports character classes
D. Careful coding of a BM-family algorithm, not a special algorithm
Answer: D. Careful coding of a BM-family algorithm, not a special algorithm
Explanation: Slide 22: Agrep uses a BM-family algorithm; the edge comes from careful coding.

72. For long patterns on DNA, which algorithms were best, and why does the BM family suffer?
A. BM-Sunday, then KMP; the long alphabet hurts the BNDM family
B. Shift-Or, then Aho-Corasick; the small alphabet hurts BNDM
C. KMP, then brute force; the repeated symbols hurt Shift-Or
D. BNDM, then BDM once m > w; the small alphabet hurts the BM family
Answer: D. BNDM, then BDM once m > w; the small alphabet hurts the BM family
Explanation: Slide 22: DNA with long patterns: BNDM for moderate lengths, BDM once m > w; the small alphabet hurts the BM family.

73. Which algorithm do the slides recommend for extended patterns, and what is its limitation?
A. Aho-Corasick, which supports wildcards in the pattern but not classes of characters
B. KMP, which supports both wildcards and classes of characters through its next table
C. BM-Sunday, which supports only exact patterns but is the fastest for short patterns
D. BNDM where it applies (classes, not wildcards); otherwise Shift-Or
Answer: D. BNDM where it applies (classes, not wildcards); otherwise Shift-Or
Explanation: Slide 22: for extended patterns use BNDM when it applies; it supports character classes but not wildcards. Otherwise use Shift-Or.

74. For a phrase whose words are separated in different ways, what search strategy do the slides recommend?
A. Search every word with Aho-Corasick and then intersect the lists of all of the words
B. Search the most frequent word first, and then check each of the other words nearby it
C. Always search the whole phrase as one single pattern, whatever its separators may be
D. Search the rarest or fastest element first (e.g., the longest word), then check neighbours
Answer: D. Search the rarest or fastest element first (e.g., the longest word), then check neighbours
Explanation: Slide 22: if separators are the same, search the phrase as one pattern; otherwise search the rarest or fastest element first, then check its neighbours.

75. Which operations count as errors in matching with errors (Levenshtein distance)?
A. Only insertions and deletions
B. Insertions, deletions and replacements
C. Only replacements of one character
D. Reversals of adjacent characters and deletions
Answer: B. Insertions, deletions and replacements
Explanation: Slide 23: errors are insertions, deletions and replacements, the Levenshtein (edit) distance; the example is “survey” in “surgery” with k = 2.

76. In the dynamic-programming matrix, why is the first row C[0, j] = 0?
A. Because a match may start at any text position
B. Because the text is assumed to start with an empty pattern
C. Because deleting a character costs nothing
D. Because the first row stores the number of insertions
Answer: A. Because a match may start at any text position
Explanation: Slide 23: C[0,j] = 0 and C[i,0] = i; position j is reported when C[m, j] ≤ k (and notes: the first row is zero because a match can start anywhere).

77. Pattern P = “ab” is searched in text T = “ac” with k = 1. Using the dynamic-programming recurrence, at which text positions is a match reported?
A. Only at position 1
B. Only at position 2
C. At no position
D. At positions 1 and 2
Answer: D. At positions 1 and 2
Explanation: Slide 23. Steps: C[0,j] = 0, C[i,0] = i. j = 1 (T = a): C[1,1] = C[0,0] = 0; C[2,1] = 1 + min(0, 2, 1) = 1. j = 2 (T = c): C[1,2] = 1 + min(0, 0, 0) = 1; C[2,2] = 1 + min(1, 1, 0) = 1. C[2,j] ≤ 1 for j = 1 and 2.

78. What are the time and space of the dynamic-programming algorithm for approximate matching, and how can it be improved?
A. O(mn) time, O(m) space (one column kept); neighbouring cells differ by ≤ 1, giving O(kn)
B. O(n) time and O(1) space, because the matrix is never built, and no column is ever kept
C. O(m²) time and O(n) space, and filtering then improves the space to O(m) in the end
D. O(kn) time and O(mn) space, and automata then improve the time to O(n) in the end
Answer: A. O(mn) time, O(m) space (one column kept); neighbouring cells differ by ≤ 1, giving O(kn)
Explanation: Slide 23: time O(mn), only one column is kept so space is O(m); the faster version exploits that neighbouring cells differ by at most one: O(kn) worst case.

79. A pattern must be found with at most k = 3 errors using filtering. Into how many pieces is it split, and why does this work?
A. 3 pieces: each of the pieces may contain at most one error, so none can be missed
B. 4 pieces: each of the pieces appears exactly in every match, so the pieces are searched
C. 6 pieces: every error destroys exactly two of the pieces, so six pieces are required
D. 4 pieces: k errors cannot destroy all k + 1 pieces, so one appears exactly
Answer: D. 4 pieces: k errors cannot destroy all k + 1 pieces, so one appears exactly
Explanation: Slide 23: split P into k + 1 pieces: one must appear exactly. Steps: k = 3, so 3 + 1 = 4 pieces; find them, then verify around them.

80. How do the automaton approach and the bit-parallel approach compare for approximate matching?
A. A DFA is always small in size; bit-parallel simulation is the slowest, at 1–4 MB/s only
B. A DFA searches in O(mn) in time; bit-parallel simulation needs a suffix array to work
C. Both of them are always slower than the simple dynamic programming of the first column
D. A DFA searches in O(n) but can be huge; bit-parallelism is often fastest, 6–10 MB/s
Answer: D. A DFA searches in O(n) but can be huge; bit-parallelism is often fastest, 6–10 MB/s
Explanation: Slide 23: an NFA with one row per error count; a DFA searches in O(n) but can be huge; bit-parallel algorithms are O(n) for short patterns, 6–10 MB/s, often fastest.

81. What are the trade-offs between an NFA and a DFA for searching a regular expression of length m?
A. The NFA searches in O(n) time; the DFA has size O(m) and is always built very fast
B. Both have size O(m) and both search in O(n), so no difference exists between them
C. The NFA needs O(m·2^m) space and time; the DFA is always smaller than the NFA
D. The NFA has size O(m); the DFA searches in O(n) but may need O(m·2^m) to build
Answer: D. The NFA has size O(m); the DFA searches in O(n) but may need O(m·2^m) to build
Explanation: Slide 24: build an NFA of size O(m); converting it to a DFA searches in O(n) (about 6 MB/s), but the DFA can need O(m·2^m) space and time.

82. How does bit-parallelism avoid the cost of building the DFA for a regular expression?
A. It builds the DFA only for the first half of the expression and then simulates the rest
B. It stores one signature per state of the automaton and compares the signatures at search
C. It simulates the NFA with a bit per state, with ε-moves precomputed over 8/16-bit chunks
D. It sorts the states of the NFA with a suffix array and then reads the sorted states in order
Answer: C. It simulates the NFA with a bit per state, with ε-moves precomputed over 8/16-bit chunks
Explanation: Slide 24: bit-parallelism simulates the NFA instead, one bit per state, with ε-moves precomputed over 8- or 16-bit chunks: 2–8 MB/s.

83. How does an inverted file answer a complex pattern query, and what can it not do?
A. It scans the whole text online and ignores its vocabulary; it cannot find single words at all
B. It builds a suffix array of its vocabulary; it cannot find words with a given prefix of them
C. It uses signatures of the pattern in the vocabulary; it cannot report the positions of matches
D. It scans the small vocabulary for matching words, then merges their lists; no cross-word matches
Answer: D. It scans the small vocabulary for matching words, then merges their lists; no cross-word matches
Explanation: Slide 24: inverted files scan the vocabulary online for matching words, then merge their lists; they cannot match across word boundaries.

84. A suffix tree indexing every position takes 10–20 times the text and a suffix array at least 4 times. For a 100 MB text, which sizes result?
A. Tree 10–20 MB; array 4 MB
B. Tree 110–120 MB; array 104 MB
C. Tree 1,000–2,000 MB; array at least 400 MB
D. Tree 400 MB; array at least 1,000 MB
Answer: C. Tree 1,000–2,000 MB; array at least 400 MB
Explanation: Slide 24: indexing every position costs 10–20× the text for trees and 4× or more for arrays. Steps: tree 10 × 100 = 1,000 MB to 20 × 100 = 2,000 MB; array 4 × 100 = at least 400 MB.

85. How can a suffix tree that indexes every position handle approximate matches?
A. By building a separate tree for each possible error
B. By searching only the first m characters of each suffix
C. By converting the tree into an inverted file
D. By exploring the tree only down to depth m + k
Answer: D. By exploring the tree only down to depth m + k
Explanation: Slide 24: suffix trees and arrays allow substrings, ranges, regular expressions in sublinear time, and errors by exploring only to depth m + k.

86. Compare the two ways of storing structure for structural queries.
A. An ad hoc index chooses the structure at search time; tag words are independent of the text
B. Both of the approaches require tree pattern matching, and there are no differences between them
C. An ad hoc index is independent of the text but costly to maintain; tag words are simpler and dynamic
D. Indexing the tags as words needs a separate structure that is built just for the document
Answer: C. An ad hoc index is independent of the text but costly to maintain; tag words are simpler and dynamic
Explanation: Slide 25: an ad hoc index is potentially more efficient but costs development and maintenance; tags indexed as words are often as efficient, simpler to integrate and dynamic.

87. Why do inverted files help when tags are indexed as words?
A. They store the tags as bit masks
B. Their results come in text order
C. They remove the need to combine answers
D. They compress the tags with Hu-Tucker codes
Answer: B. Their results come in text order
Explanation: Slide 25: inverted files help: results come in text order.

88. Which structural query remains hard without an ad hoc index?
A. Direct ancestry
B. Searching a single tag word
C. Combining two sets of areas
D. Finding a word in the content
Answer: A. Direct ancestry
Explanation: Slide 25: an ad hoc index is needed for some queries, such as direct ancestry.

89. Why can combining structural answers be more costly than Boolean set operations?
A. They always require that the text is sorted again before the combination is carried out
B. They are always linear in the answers, in the same way as the Boolean set operations are
C. They are more complex and not always linear; some need NP-complete tree matching
D. They can be evaluated only with signature files, since these store the structure of text
Answer: C. They are more complex and not always linear; some need NP-complete tree matching
Explanation: Slide 25: answers are combined, for example “areas on the left that contain an area on the right”, much like Boolean operations, but they are more complex and not always linear.

90. What makes word-based Huffman compression suitable for searching?
A. Characters are the symbols and codes are single bits; it compresses less than Ziv-Lempel does
B. Words are symbols and codes are whole bytes; it beats Ziv-Lempel and its ratio stays steady
C. Words are the symbols and codes are variable bits; it needs decompression before it is searched
D. Lines are the symbols and codes are fixed 16-bit values; it compresses less as the text grows
Answer: B. Words are symbols and codes are whole bytes; it beats Ziv-Lempel and its ratio stays steady
Explanation: Slide 26: words, not characters, are the symbols, and codes are whole bytes; it compresses better than Ziv-Lempel and its ratio stays steady.

91. What are the steps of searching word-based Huffman compressed text?
A. Decompress the text into memory, build a trie of it, and then scan the decompressed text
B. Search the compressed bytes for the query’s characters, and then mark the vocabulary words
C. Search the vocabulary, mark the matching Huffman-tree leaves, then scan the compressed bytes
D. Build a signature of the query and then compare it with the signature of each compressed block
Answer: C. Search the vocabulary, mark the matching Huffman-tree leaves, then scan the compressed bytes
Explanation: Slide 26: 1 search the vocabulary (any pattern or errors), 2 mark matching leaves, 3 scan the compressed bytes through the tree (a single word with Boyer-Moore on its code, phrases with Shift-Or over leaf masks).

92. Compared with Agrep on plain text, how does searching compressed text perform?
A. About 1–4 MB/s for any query, against Agrep’s 14 MB/s on complex queries, with ⅓ of the I/O
B. About 14 MB/s for any query vs Agrep’s 1–4 MB/s on complex ones, with ⅓ of the I/O
C. About 14 MB/s only for the simple queries, against Agrep’s 1–4 MB/s, with the same I/O
D. About 18 MB/s on the complex queries, against Agrep’s 15 MB/s, with twice the I/O of Agrep
Answer: B. About 14 MB/s for any query vs Agrep’s 1–4 MB/s on complex ones, with ⅓ of the I/O
Explanation: Slide 26: 14 MB/s for any query (18 for simple ones) versus Agrep’s 1–4 MB/s on complex queries (15 on simple ones); less to read from disk (a third of the I/O).

93. How are inverted files compressed, and how large is the reduction?
A. By storing the positions in decreasing order, with fixed codes for all numbers; about 10% smaller
B. By storing the gaps between sorted positions, with short codes for small numbers; up to 90% smaller
C. By replacing each of the words with a signature mask of its bits; about 70% smaller in the end
D. By building the file on text coded with Hu-Tucker codes of the words; about 2× faster in search
Answer: B. By storing the gaps between sorted positions, with short codes for small numbers; up to 90% smaller
Explanation: Slide 27: inverted files shrink up to 90% by storing the gaps between sorted positions, coded so small numbers take few bits (reported for 1 KB blocks, with similar query times).

94. A sorted occurrence list is 100, 108, 120, 121. Which gaps between consecutive positions would be stored?
A. 8, 12, 1
B. 8, 20, 21
C. 12, 8, 1
D. 100, 8, 12
Answer: A. 8, 12, 1
Explanation: Slide 27: store the gaps between sorted positions. Steps: 108 − 100 = 8; 120 − 108 = 12; 121 − 120 = 1; so the gaps are 8, 12, 1 (small numbers get short codes).

95. Why are suffix arrays hard to compress, and what is done instead?
A. Its entries are sorted and contain no repetitions at all, so it is built on a signature file
B. Its stored gaps are too large for any code to shorten them, so it is split into small blocks
C. Its pointers are very few in number, so it is built on a Patricia tree of the compressed text
D. An almost random permutation of pointers, so it is built on Hu-Tucker coded text
Answer: D. An almost random permutation of pointers, so it is built on Hu-Tucker coded text
Explanation: Slide 27: suffix arrays are an almost random permutation; instead build them on text compressed with order-keeping Hu-Tucker codes (2–3% worse than Huffman), which nearly doubles speed.

96. How are signature files compressed, and with what result?
A. Huffman coding of the words in each of the blocks of the file, which saves about 90% of it
B. Hu-Tucker coding of the masks of the blocks of the file, which makes the file 2× faster
C. Run-length coding of the gaps between 1s in the sparse masks, saving about 70%
D. Gap coding of the block numbers of the file in sorted order, which saves about 40% of it
Answer: C. Run-length coding of the gaps between 1s in the sparse masks, saving about 70%
Explanation: Slide 27: signature files are sparse, so run-length coding of the gaps between 1s compresses them by about 70%.

97. Which ordering of the techniques by space overhead, from lowest to highest, matches the slides?
A. Sequential search, signature file, block addressing, suffix array, full inverted index, suffix tree
B. Block addressing, sequential search, full inverted index, signature file, suffix tree, suffix array
C. Sequential search, full inverted index, signature file, block addressing, suffix tree, suffix array
D. Sequential search, block addressing, signature file, full inverted index, suffix array, suffix tree
Answer: D. Sequential search, block addressing, signature file, full inverted index, suffix array, suffix tree
Explanation: Slide 28: sequential 0%, block addressing ~5%, signature file 10–20%, full inverted index 30–40%, suffix array ~40%, suffix tree 120–240%.

98. What is the search cost of block addressing, compared with a full inverted index?
A. Still sublinear, but with an extra scan of candidate blocks
B. Linear, in the same way as a signature file, with a small constant factor in the cost
C. O(log n), by a binary search over the sorted list of blocks that the index contains
D. O(m), because the blocks are stored in a trie that is kept in the main memory itself
Answer: A. Still sublinear, but with an extra scan of candidate blocks
Explanation: Slide 28: full inverted index sublinear, O(n^α); block addressing (~5% space) sublinear plus a scan of the blocks.

99. The slides’ “big trade-off” summary says there is no single winner. What should drive the choice of technique?
A. Only the speed of search, since space is cheap and the update cost can be ignored fully
B. Only the size of the vocabulary of the text, because that decides how the index is built
C. Only whether the text is natural language or not, since that decides which index it needs
D. The text size, the types of query, and the space and update cost you can accept
Answer: D. The text size, the types of query, and the space and update cost you can accept
Explanation: Slides 28–29: more space buys faster search, and the index is chosen by the queries to be answered and the space (and update cost) you can afford.

100. Which statement matches the “compression stars” trend and the chapter’s takeaway?
A. Compression makes search slower but saves disk space, so it should usually be avoided in indices
B. Only the index should be compressed and never the text, because the text must stay readable
C. Compression saves disk and speeds search, so text, index and search can be compressed together
D. Compression helps only the suffix arrays and not the inverted files, as these are too sparse
Answer: C. Compression saves disk and speeds search, so text, index and search can be compressed together
Explanation: Slide 29: compression gives less disk and faster search at once; choose the index by the queries and space you can afford, and the text, index and search can all be compressed together.

