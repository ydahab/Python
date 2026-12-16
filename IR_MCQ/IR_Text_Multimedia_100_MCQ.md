# Information Retrieval: 100 Multiple-Choice Questions
## Text and Multimedia Languages and Properties

**1. How do the slides define a “document”?**

- A. Only a file stored on disk in a fixed format chosen by the application
- B. Only a complete book, article or manual that is written by one author
- C. A single unit of information, usually digital text, defined loosely
- D. Any text that carries the 15 Dublin Core fields describing how it was made

**Answer: C.** Slide 3: a document is a single unit of information, usually digital text but possibly other media; the definition is deliberately loose, so it can be cut logically or physically.

**2. Which pair contains only LOGICAL units of a document, as described in the slides?**

- A. A paragraph and a dictionary entry
- B. A file and an email
- C. An email and a Web page
- D. A Web page and a judge’s opinion

**Answer: A.** Slide 3: logical units include a whole article, a paragraph or passage, a dictionary entry and a judge’s opinion. Files, emails and Web pages are physical units. Only the paragraph/dictionary-entry pair has no physical unit.

**3. A colleague claims, “A document must be a complete file.” Which judgment is best supported?**

- A. The claim is correct because a document is always a physical file stored on a device
- B. The claim is too narrow: a document may be a paragraph, entry or email too
- C. The claim is correct because logical units such as passages are not documents at all
- D. The claim is wrong because documents must always be whole books or complete manuals

**Answer: B.** Slide 3: the definition is deliberately loose; documents can be logical units (passage, entry, opinion) or physical ones (file, email, Web page).

**4. In the “four sides” of a document, what does SEMANTICS refer to?**

- A. The rules it is written in, such as TeX
- B. Its meaning, given by the author, who is not always the creator
- C. How it is organized, usually set by the application or creator
- D. How it is displayed or printed

**Answer: B.** Slide 4: semantics is the meaning of the document, given by the author. Syntax is the rules, structure is the organization, and presentation style is the display.

**5. Why do the slides say open, generic syntax is better than proprietary formats?**

- A. It makes documents smaller than binary formats
- B. It removes the need for metadata
- C. It guarantees faster display in every browser
- D. Documents can move between applications

**Answer: D.** Slide 4: open, generic syntax beats proprietary formats because documents can move between applications.

**6. A team stores all its documents in a proprietary binary word-processing format. Which recommendation is best supported by the slides?**

- A. Keep the proprietary format because binary formats are more portable than ASCII
- B. Switch to a format with more presentation style options
- C. Convert every document into raw bitmaps
- D. Prefer an open, generic syntax, because documents can then move between applications

**Answer: D.** Slides 4 and 8: open, generic syntax beats proprietary formats because documents can move between applications; proprietary binary formats are also hard to filter.

**7. Which item is an example of SEMANTIC metadata?**

- A. The author’s name
- B. A Library of Congress subject code
- C. The publication date
- D. The length of the document

**Answer: B.** Slide 5: semantic metadata says what the document is about (e.g., Library of Congress subject codes, MEDLINE topics). Author, date, source and length are descriptive metadata.

**8. What does the Dublin Core Metadata Element Set propose?**

- A. A binary record format for library catalogs
- B. A hierarchy of subject terms such as MEDLINE topics
- C. A set of 15 fields to describe a document
- D. A language for interactive 3D worlds

**Answer: C.** Slide 5: the Dublin Core Metadata Element Set proposes 15 fields to describe a document (an example of descriptive metadata).

**9. Classify these two metadata items: (1) the author of a book, (2) a MEDLINE topic such as a disease.**

- A. (1) semantic, (2) descriptive
- B. Both descriptive
- C. Both semantic
- D. (1) descriptive, (2) semantic

**Answer: D.** Slide 5: descriptive metadata covers how the document was created (author, date, source, length); semantic metadata says what it is about (MEDLINE topics, Library of Congress codes).

**10. How does RDF describe a Web resource?**

- A. As a URI-identified node with attribute/value pairs (values: text or other nodes)
- B. As a document type definition plus text marked with tags that name its parts
- C. As a fixed record of 15 library fields such as title, creator and subject
- D. As a library of symbols, each mark stored as a pointer into that library

**Answer: A.** Slide 6: RDF describes nodes (any Web resource, identified by a URI) with attribute/value pairs; values are text or other nodes.

**11. What is MARC?**

- A. The standard for describing Web resources with URIs and attribute/value pairs
- B. A language for hypermedia that supports linking, timing and rendition
- C. The most used format for library records, with fields such as title and author
- D. A markup language derived from XML for describing timed multimedia

**Answer: C.** Slide 6: MARC (Machine Readable Cataloging Record) is the most used format for library records; USMARC is maintained by the Library of Congress.

**12. Which statement about standards and their primary setting is correct?**

- A. MARC is for Web metadata; RDF is for library records
- B. Dublin Core is a binary record format for libraries
- C. RDF is a 3D modeling language
- D. MARC is used for library records; RDF for Web metadata

**Answer: D.** Slide 6: MARC is the most used format for library records; RDF is the standard for Web metadata. Slide 5: Dublin Core proposes 15 descriptive fields.

**13. A site owner wants images to be searchable by text right now. Which approach is best supported by the slides?**

- A. Convert every image to 16-bit Unicode symbols so that a text engine can read it
- B. Rely on symbol matching in the compressed image, which is already widely used
- C. Store the images as raw bitmaps, which improves search because nothing is lost
- D. Attach keywords as metadata that describe each image and use normal text search

**Answer: D.** Slides 6 and 20: metadata lets us search images through keywords that describe them; the keyword approach works for any media, while symbol matching is promising but not yet pursued.

**14. Why did text coding grow from 7 and 8 bits to 16 bits (Unicode)?**

- A. To cover languages such as Chinese or Japanese Kanji, with thousands of symbols
- B. To store accents and diacritical marks for several European languages
- C. To allow binary data to travel over 7-bit lines in email systems
- D. To compress text better than ISO-Latin could with its 8-bit codes

**Answer: A.** Slide 7: ASCII/EBCDIC use 7 bits, ISO-Latin extends ASCII to 8 bits for accents, and Unicode uses 16 bits for languages with thousands of symbols.

**15. A text of 1,000 symbols is stored in Unicode (16 bits per symbol) instead of ISO-Latin (8 bits per symbol). How many extra bits does Unicode need?**

- A. 1,000 bits
- B. 8,000 bits
- C. 16,000 bits
- D. 24,000 bits

**Answer: B.** Slide 7. Steps: Unicode = 1,000 × 16 = 16,000 bits; ISO-Latin = 1,000 × 8 = 8,000 bits; difference = 16,000 − 8,000 = 8,000 bits.

**16. Why did ISO-Latin extend ASCII from 7 to 8 bits?**

- A. To add accents and diacritical marks for several languages
- B. To represent thousands of Kanji symbols in a single code for Asian languages
- C. To allow compression of email messages on slow connections
- D. To mark empty tags in XML so that every end tag can be omitted

**Answer: A.** Slide 7: ISO-Latin is ASCII extended for several languages, with accents and diacritical marks; Unicode (16 bits) handles Chinese or Japanese.

**17. Why do retrieval systems need filters for text formats?**

- A. All text formats are ASCII, so filters only remove markup
- B. There is no single text format, and many are proprietary or binary
- C. Filters make documents editable in their original application
- D. Filters replace the need for compression

**Answer: B.** Slide 8: there is no single text format, so retrieval systems need filters; proprietary binary formats are hard to filter.

**18. Which purpose–format pairing is correct according to the table of text formats?**

- A. Interchange: PDF; Display and print: RTF; Email: uuencode
- B. Interchange: MIME; Display and print: ZIP; Email: RTF
- C. Interchange: RTF; Display and print: PDF/Postscript; Email: MIME
- D. Interchange: Postscript; Display and print: MIME; Email: binhex

**Answer: C.** Slide 8: RTF is for interchange (ASCII syntax), PDF and Postscript are for display and print, and MIME handles email with many character sets, languages and media.

**19. What problem do uuencode/uudecode and binhex address?**

- A. Compressing files with ZIP
- B. Converting Unicode to ISO-Latin
- C. Displaying Postscript on screen
- D. Sending binary data over 7-bit lines

**Answer: D.** Slide 8: binary-to-ASCII tools such as uuencode and binhex send binary over 7-bit lines.

**20. Older retrieval systems converted every document to an internal format. What critique is supported?**

- A. It was necessary because every document format is ASCII and could not be read otherwise
- B. It lost the link to the original application and prevented editing
- C. It made documents more portable between applications by hiding the original format
- D. It removed the need for metadata by merging all fields into the text itself

**Answer: B.** Slide 8 notes: older systems converted to an internal format, losing the link to the original application and preventing editing; modern systems use filters for popular formats.

**21. A team must pick a text format that is as portable and easy to edit as possible. Which choice is best justified by the slides’ rule of thumb?**

- A. A proprietary binary word-processor format
- B. A human-readable ASCII format such as TeX or RTF
- C. A compressed ZIP archive
- D. A raw bitmap of each page

**Answer: B.** Slide 8: human-readable ASCII formats (like TeX) are more portable and easier to edit; RTF has ASCII syntax and is designed for interchange.

**22. According to the slides, why does entropy matter for compression?**

- A. It limits how far a text can be compressed, given a text model
- B. It sets the number of distinct words that appear in the text
- C. It measures how similar two strings are by counting differing positions
- D. It decides which markup language should be used to tag the text

**Answer: A.** Slide 9: entropy limits how far a text can be compressed, given a text model.

**23. A text uses four symbols, each appearing equally often. Using E = −Σ p(i)·log2 p(i), what is its entropy?**

- A. 1 bit
- B. 2 bits
- C. 4 bits
- D. 0.25 bits

**Answer: B.** Slide 9 formula. Steps: p(i) = 1/4 for each symbol; log2(1/4) = −2; each term = (1/4)(−2) = −0.5; sum of four terms = −2; E = −(−2) = 2 bits.

**24. A text has three symbols with probabilities 0.5, 0.25 and 0.25. What is its entropy (E = −Σ p·log2 p)?**

- A. 0.75 bits
- B. 1 bit
- C. 1.5 bits
- D. 2 bits

**Answer: C.** Slide 9 formula. Steps: 0.5·log2 0.5 = 0.5·(−1) = −0.5; 0.25·log2 0.25 = 0.25·(−2) = −0.5 (twice); sum = −1.5; E = 1.5 bits.

**25. A file consists of 1,000 copies of the same single character. What is its entropy?**

- A. 0 bits
- B. 1 bit
- C. 10 bits
- D. 1,000 bits

**Answer: A.** Slide 9: when only one symbol appears, E = 0. Steps: p = 1; log2 1 = 0; E = −(1·0) = 0 bits (no surprise, no information).

**26. Text A has four equally likely symbols; text B has three symbols with probabilities 0.5, 0.25, 0.25. Given the same kind of model, which text can be compressed further, and why?**

- A. A, because its entropy (2 bits) is lower than B’s
- B. B, because its entropy (1.5 bits) is lower than A’s (2 bits)
- C. Neither, because both entropies are above 1 bit
- D. B, because its entropy (2 bits) is higher than A’s

**Answer: B.** Slide 9: entropy limits compression. Steps: E(A) = −4·(1/4)·log2(1/4) = 2 bits; E(B) = −(0.5·(−1) + 0.25·(−2) + 0.25·(−2)) = 1.5 bits. Lower entropy leaves more room for compression.

**27. A colleague says a text in which one symbol appears almost all the time carries a lot of information. Evaluate this claim.**

- A. Correct: frequent symbols maximize entropy
- B. Correct: entropy equals the frequency of the top symbol
- C. Incorrect: such a text is highly predictable, so its entropy is close to 0
- D. Incorrect: entropy is only defined for two symbols

**Answer: C.** Slide 9: with only one symbol, E = 0 (no surprise, no information); a text where one symbol dominates tells us very little.

**28. In a k-order Markov model of text, what does the next symbol depend on?**

- A. Only its own overall probability
- B. The grammar of a context-free language
- C. The size of the vocabulary
- D. The previous k symbols

**Answer: D.** Slide 10: a k-order Markov model makes the next symbol depend on the previous k; the 0-order (binomial) model ignores context.

**29. A 5-order word model trained on the Bible can produce grammatical text that differs from the original. What does the slide imply?**

- A. Markov models of any order reproduce the Bible exactly, so the grammar problem is solved
- B. Grammars for natural language are fully solved, so models need no context at all
- C. Context-aware models capture some dependencies, yet the right grammar for natural language is still an open problem
- D. Context is irrelevant to text generation because symbols are drawn independently

**Answer: C.** Slide 10: k-order models use previous symbols; finite-state and grammar models define regular and context-free languages, and the right grammar for natural language is still open.

**30. What limitation does a binomial (0-order) model of text have?**

- A. It ignores context, so it cannot capture dependence of a symbol on the previous ones
- B. It cannot assign probabilities to symbols, so it cannot model letter frequencies
- C. It requires a context-free grammar, which is hard to define for natural language
- D. It only works for words, not letters, so letter frequencies cannot be modeled

**Answer: A.** Slide 10: the binomial model gives each symbol its own probability, ignoring context; k-order Markov models make the next symbol depend on the previous k.

**31. A researcher claims that k-order Markov models solve the problem of finding the right grammar for natural language. Evaluate this claim.**

- A. Supported: Markov models define context-free languages
- B. Supported: a 5-order word model reproduces the Bible exactly
- C. Not supported: grammars are impossible to define for any language
- D. Not supported: the right grammar for natural language is still an open problem

**Answer: D.** Slide 10: the right grammar for natural language is still an open problem; the 5-order word model produced grammatical text, yet different from the original.

**32. Which statement expresses Zipf’s law?**

- A. Vocabulary size grows with text size as K·n^β, with β mostly between 0.4 and 0.6
- B. Word frequency is identical for all words of equal length in any natural text
- C. The most frequent word makes up exactly 50% of the text in every collection
- D. The i-th most frequent word appears about 1/i^θ times as often as the top word

**Answer: D.** Slide 11: the i-th most frequent word appears about 1/i^θ times as often as the most frequent one. V = K·n^β is Heaps’ law.

**33. Why can stopwords be left out of an index?**

- A. They carry little meaning, and a few hundred fill about half the text
- B. They are always the longest words in the text and slow searching
- C. They never appear in queries, so no index entry would ever be used
- D. They are not part of the vocabulary of any language, so cannot be indexed

**Answer: A.** Slide 11: stopwords such as “the”, “of”, “and”, “a” carry little meaning; a few hundred words take up about 50% of a text, so dropping them shrinks index space significantly.

**34. Under Zipf’s law with θ = 1, the most frequent word occurs 1,200 times. About how often does the 6th most frequent word occur?**

- A. 100
- B. 200
- C. 400
- D. 720

**Answer: B.** Slide 11: frequency ≈ (top frequency)/i^θ. Steps: i = 6, θ = 1, so 1,200 / 6^1 = 200.

**35. Under Zipf’s law with θ = 2, the most frequent word occurs 800 times. About how often does the 4th most frequent word occur?**

- A. 50
- B. 100
- C. 200
- D. 400

**Answer: A.** Slide 11. Steps: i = 4, θ = 2, so 4^2 = 16; 800 / 16 = 50.

**36. With θ = 1 in Zipf’s law, how does the frequency of the 10th most frequent word compare with that of the 2nd?**

- A. One fifth as often
- B. One tenth as often
- C. Five times as often
- D. Half as often

**Answer: A.** Slide 11. Steps: relative frequency of rank i is 1/i. Rank 10 → 1/10; rank 2 → 1/2. Ratio = (1/10)/(1/2) = 2/10 = 1/5, i.e., one fifth as often.

**37. A text has 1,000,000 words. If a few hundred stopwords take up about 50% of it, about how many words remain to index after removing them?**

- A. 50,000
- B. 250,000
- C. 500,000
- D. 950,000

**Answer: C.** Slide 11: a few hundred words take up about 50% of a text. Steps: 1,000,000 × 0.5 = 500,000 words remain.

**38. Compare the relative frequency of the 4th most frequent word under Zipf with θ = 1 and θ = 2. Which statement is correct?**

- A. θ = 1 gives 0.0625 and θ = 2 gives 0.25, so θ = 1 is more skewed toward the top
- B. Both give 0.25 because rank 4 is the same, so the skew does not depend on θ
- C. θ = 1 gives 0.25 and θ = 2 gives 0.0625, so θ = 2 is more skewed toward the top words
- D. θ = 1 gives 0.5 and θ = 2 gives 0.25, so θ = 2 is more skewed toward the top

**Answer: C.** Slide 11. Steps: θ = 1: 1/4^1 = 0.25; θ = 2: 1/4^2 = 1/16 = 0.0625. Larger θ makes frequency fall faster, a more skewed distribution; real data fits θ between 1.5 and 2.0.

**39. Which conclusion follows from combining Zipf’s and Heaps’ laws as presented in the slides?**

- A. The vocabulary stops growing once the stopwords have been indexed in the collection
- B. Vocabulary grows in direct proportion to the text size, so doubling text doubles it
- C. Every word appears with the same frequency in a large text, so rank does not matter
- D. A few words dominate the text, yet vocabulary keeps growing, more and more slowly

**Answer: D.** Slides 11–12 and 24: a few words dominate (Zipf), and vocabulary grows near √n (Heaps), i.e., sublinearly.

**40. Average word length is about 5 letters for all words in the text, 6–7 without stopwords and 8–9 for vocabulary words only. Which explanation is most consistent with these figures?**

- A. Very frequent words such as “the”, “of”, “and”, “a” are short, so dropping them or counting words once raises the average
- B. Stopwords are longer than other words, so removing them would lower the average length
- C. The vocabulary contains only words from non-English texts, which are always longer
- D. Removing stopwords adds extra letters to the remaining words in the index

**Answer: A.** Slides 11–12: the stopword examples are short, and a few hundred frequent words take about half of the text. Removing them, or counting each distinct word once, raises the average length.

**41. An analyst says: “Stopwords must always be removed because they carry no meaning.” Which evaluation is best supported?**

- A. Overstated: they carry little meaning and can be dropped to save index space, but nothing says always
- B. Correct: the slides say they must always be removed because they carry no meaning at all
- C. Wrong: removing them increases index space because each stopword needs its own posting
- D. Wrong: stopwords are rare words, so removing them saves almost nothing in the index

**Answer: A.** Slide 11: stopwords carry little meaning and can be left out; dropping them shrinks index space significantly. The slides do not say they must always be removed.

**42. An analyst plans index size assuming Zipf’s law with θ = 1 and expects the 5th most frequent word to occur 200 times when the top word occurs 1,000 times. Real data has θ = 2. Evaluate the plan.**

- A. It overestimates by a factor of 5: with θ = 2 the 5th word occurs about 40 times
- B. It underestimates: with θ = 2 the 5th word occurs about 500 times
- C. It is exact, because θ does not change frequencies
- D. It overestimates by a factor of 2: the real count is about 100

**Answer: A.** Slide 11. Steps: θ = 1 → 1,000/5 = 200; θ = 2 → 1,000/5^2 = 1,000/25 = 40; 200/40 = 5. Real data fits θ between 1.5 and 2.0 better, so θ = 1 is only the simplest form.

**43. What does Heaps’ law describe?**

- A. V grows with text size n roughly as K·n^β, more and more slowly
- B. Word frequency falls with rank roughly as 1/i^θ, so a few words dominate the text
- C. The number of bits per symbol is −Σ p(i)·log2 p(i) for the symbol probabilities
- D. The fewest insertions, deletions and substitutions that make two strings equal

**Answer: A.** Slide 12: V = K·n^β; with β mostly 0.4–0.6 the vocabulary grows roughly with the square root of the text size.

**44. Using Heaps’ law V = K·n^β with K = 50 and β = 0.5, estimate the vocabulary of a text of n = 10,000 words.**

- A. 500
- B. 2,500
- C. 5,000
- D. 50,000

**Answer: C.** Slide 12. Steps: n^0.5 = √10,000 = 100; V = 50 × 100 = 5,000 distinct words.

**45. Using Heaps’ law with K = 10 and β = 0.5, estimate the vocabulary of a text of one million words.**

- A. 1,000
- B. 5,000
- C. 10,000
- D. 100,000

**Answer: C.** Slide 12. Steps: √1,000,000 = 1,000; V = 10 × 1,000 = 10,000.

**46. With β = 0.5 in Heaps’ law, the text grows from 10,000 to 40,000 words. By what factor does the vocabulary grow?**

- A. ×1.5
- B. ×2
- C. ×4
- D. ×16

**Answer: B.** Slide 12: V = K·n^β, so V2/V1 = (n2/n1)^β. Steps: n2/n1 = 4; 4^0.5 = 2; the vocabulary doubles (K cancels).

**47. Using Heaps’ law with K = 20 and β = 0.5, estimate the vocabulary of a text of 2,500 words.**

- A. 100
- B. 500
- C. 1,000
- D. 2,500

**Answer: C.** Slide 12. Steps: √2,500 = 50; V = 20 × 50 = 1,000.

**48. On TREC-2, words in the text average about 5 letters. Roughly how many letters are in a 2,000-word text?**

- A. 2,500
- B. 5,000
- C. 10,000
- D. 18,000

**Answer: C.** Slide 12: average word length ≈ 5 letters for all words in the text. Steps: 2,000 × 5 = 10,000 letters.

**49. Two collections follow Heaps’ law with β = 0.5: one has K = 10, the other K = 100. For n = 10,000 words, how do their vocabularies compare?**

- A. The second is twice as large (5,000 versus 10,000)
- B. They are equal because β is the same
- C. The second is ten times larger (1,000 versus 10,000)
- D. The second is a hundred times larger (100 versus 10,000)

**Answer: C.** Slide 12. Steps: √10,000 = 100; collection 1: 10 × 100 = 1,000; collection 2: 100 × 100 = 10,000; ratio = 10 (equal to K2/K1).

**50. A planner expects the vocabulary to double whenever the text doubles. Using Heaps’ law with β = 0.5, evaluate this expectation.**

- A. It overestimates: doubling n multiplies V by about 2^0.5 ≈ 1.41
- B. It is correct: V grows linearly with n, so doubling the text doubles V
- C. It underestimates: V quadruples when the text size doubles under Heaps’ law
- D. It is correct because K·n^β doubles whenever n doubles, whatever β is

**Answer: A.** Slide 12. Steps: V2/V1 = (n2/n1)^β = 2^0.5 ≈ 1.41, not 2. Vocabulary grows sublinearly, roughly with the square root of the text size.

**51. A planner will process a 4,000,000-word text, assumes Heaps’ law with K = 10 and β = 0.5, and reserves space for 200,000 distinct words. Evaluate the reservation.**

- A. It is about right: the estimate is 200,000 words
- B. It is too small: the estimate is 2,000,000 words
- C. It is about twice too large: the estimate is 100,000 words
- D. It is about ten times too large: the estimate is 20,000 distinct words

**Answer: D.** Slide 12. Steps: √4,000,000 = 2,000; V = 10 × 2,000 = 20,000; 200,000 / 20,000 = 10.

**52. What does the edit (Levenshtein) distance between two strings count?**

- A. The number of differing positions in equal-length strings
- B. Only the deletions needed to reach a common subsequence of both strings
- C. The fewest insertions, deletions and substitutions needed to make them equal
- D. The number of lines shared by two files

**Answer: C.** Slide 13: edit distance is the fewest insertions, deletions and substitutions; Hamming counts differing positions; LCS allows only deletions.

**53. What is the edit (Levenshtein) distance between “cat” and “cart”?**

- A. 0
- B. 1
- C. 2
- D. 3

**Answer: B.** Slide 13: fewest insertions, deletions and substitutions. Steps: insert “r” after “a” → “cart”; one operation, so the distance is 1 (like color → colour = 1).

**54. What is the Hamming distance between 10110 and 11100?**

- A. 1
- B. 2
- C. 3
- D. 4

**Answer: B.** Slide 13: count the differing positions of equal-length strings. Steps: compare position by position: 1/1 same, 0/1 differ, 1/1 same, 1/0 differ, 0/0 same → 2 differences.

**55. What is the Hamming distance between “toned” and “roses”?**

- A. 2
- B. 3
- C. 4
- D. 5

**Answer: B.** Slide 13. Steps: t/r differ, o/o same, n/s differ, e/e same, d/s differ → 3 differing positions.

**56. What is the length of the longest common subsequence of “abcde” and “axcye”?**

- A. 2
- B. 3
- C. 4
- D. 5

**Answer: B.** Slide 13: LCS keeps what both strings keep, in order (only deletions). Steps: the letters a, c, e appear in both in that order; b, d, x, y do not match → LCS = “ace”, length 3.

**57. Unix diff treats each line as a symbol. File 1 has lines A, B, C, D and file 2 has lines A, C, D, E. How many lines does the LCS of lines contain?**

- A. 2
- B. 3
- C. 4
- D. 5

**Answer: B.** Slide 13: diff finds the LCS of lines. Steps: lines A, C, D occur in both files in the same order; B is only in file 1 and E only in file 2 → LCS length 3.

**58. Why can the Hamming distance NOT be used to compare “survey” and “surgery”, and what is their edit distance?**

- A. They have different lengths (6 and 7); the edit distance is 2
- B. They share the same letters; the edit distance is 0
- C. They have different lengths; the edit distance is 1
- D. Hamming distance needs three strings; the edit distance is 3

**Answer: A.** Slide 13: Hamming distance applies to strings of equal length. The slide gives survey → surgery = 2 for the edit distance.

**59. For color → colour the edit distance is 1. Which single operation explains this?**

- A. Inserting the letter “u”
- B. Substituting “o” with “u”
- C. Deleting the letter “r”
- D. Reversing the last two letters

**Answer: A.** Slide 13: color → colour = 1; colour has one extra letter “u”, so one insertion makes the strings equal.

**60. Survey and surgery have the LCS “surey” (5 letters) and edit distance 2. Why do deletions to reach the LCS (3 in total) not equal the edit distance?**

- A. Because the LCS counts substitutions twice, which inflates its total relative to edit distance
- B. Because edit distance ignores insertions, so it always reports fewer operations than the LCS
- C. Because the LCS allows only deletions, while edit distance also allows substitutions and insertions
- D. Because the LCS is defined only for strings of equal length, unlike the edit distance

**Answer: C.** Slide 13. Steps: survey → surey needs 1 deletion (v); surgery → surey needs 2 deletions (g and one r); total 3. Edit distance uses one substitution (v → g) and one insertion (r) = 2.

**61. A tool compares versions of documents with Unix diff, which treats each line as a symbol. Which limitation follows from this design?**

- A. It cannot compare files with more than one line, so long documents are impossible
- B. It reports only insertions, never deletions, because lines are treated as symbols
- C. A one-character change makes the whole line count as a different symbol
- D. It requires both files to have equal length, because it counts differing positions

**Answer: C.** Slide 13: diff treats each line as a symbol and finds the LCS of lines, so a changed line is a different symbol even if most of its characters match.

**62. A proposed function gives d(A, B) = 2 but d(B, A) = 5. Should it be accepted as a distance for similarity, according to the slides’ notes?**

- A. Yes: any non-negative function is a valid distance between two documents
- B. No: a distance function should be symmetric and satisfy the triangle inequality
- C. Yes: asymmetry is required for the edit distance to work properly
- D. No: a distance must always return 0 whenever the two strings are different

**Answer: B.** Slide 13 notes: similarity is measured with a distance function that should be symmetric and satisfy the triangle inequality. Here d(A,B) ≠ d(B,A).

**63. What is markup, as defined in the slides?**

- A. Extra syntax that describes the text (formatting, structure, meaning, attributes), usually with start and end tags
- B. A compression method that stores repeated symbols once in a library and points to them
- C. A way to encode every character of a text as a 16-bit symbol for many languages
- D. A distance function that counts the insertions and deletions between two documents

**Answer: A.** Slide 14: markup is extra syntax that describes the text; formal markup uses tags, usually a start tag and an end tag around the marked text.

**64. What is the relationship between SGML and HTML?**

- A. HTML is a metalanguage; SGML is a language defined with HTML
- B. SGML is a metalanguage; HTML is a language defined with SGML
- C. Both are style-sheet languages
- D. HTML is a simplified subset of XML

**Answer: B.** Slides 14 and 22: SGML is the standard metalanguage (rules for defining markup languages); HTML is defined with SGML.

**65. Which analysis of SGML versus XML is supported by the slides?**

- A. XML is a simplified subset of SGML that stays a metalanguage but imposes stricter rules
- B. XML is a language defined with SGML in the same way that HTML is, with a fixed tag set
- C. XML removes the ability to define new tags in order to simplify the rules of SGML
- D. XML and SGML differ only in the style sheet languages that are applied to them

**Answer: A.** Slides 14, 17, 22: XML is a simplified subset of SGML and a metalanguage; it keeps user-defined tags but requires end tags, quoted attributes and case sensitivity.

**66. A student says, “XML is just HTML with some extra rules.” Which judgment is best supported?**

- A. Correct: both are languages with a small fixed tag set that cannot be extended by the user
- B. Correct: HTML is a simplified subset of XML with extra tags for hypertext and multimedia
- C. Incorrect: XML is a style sheet language that is applied to HTML pages after the content
- D. Incorrect: XML is a metalanguage (a simplified subset of SGML), whereas HTML is one language defined with SGML

**Answer: D.** Slides 14, 17 and 22: SGML and XML are metalanguages; HTML is defined with SGML; XML allows user-defined tags while HTML has a small fixed set.

**67. What does an SGML document type definition (DTD) do?**

- A. It specifies fonts and page layout for each part of the document
- B. It stores the text of the document, marked with start and end tags
- C. It defines the meaning of each tag for the human reader of the page
- D. It names the parts of a document and how they relate, but not meaning or appearance

**Answer: D.** Slide 15: the DTD names the parts and how they relate; it does not define meaning or appearance. Output specifications such as DSSSL and FOSI add formatting.

**68. Using the e-mail DTD from the slides, which element may appear directly inside <contents>?**

- A. sender
- B. subject
- C. audio
- D. prolog

**Answer: C.** Slide 15: <!ELEMENT contents (par | image | audio)+> allows par, image or audio. sender and subject belong to the prolog, and prolog is a sibling of contents.

**69. Why do SGML users need output specifications such as DSSSL and FOSI?**

- A. Because the DTD defines neither meaning nor appearance, formatting is specified separately
- B. Because the DTD defines appearance but not structure, so structure must be added separately
- C. Because SGML documents contain no tags, so formatting rules must supply every tag
- D. Because HTML cannot be displayed on the Web unless an output specification is added

**Answer: A.** Slide 15: SGML separates structure from format; the DTD does not define meaning or appearance, so DSSSL and FOSI add formatting.

**70. Which sequence best describes the separation trend running through the markup slides?**

- A. SGML separates structure from format, CSS separates presentation from content, and XML brings structured, meaningful markup to the Web
- B. XML separates style from HTML, CSS separates structure from SGML, SGML brings meaning to the Web
- C. HTML separates structure from format, SGML separates presentation from content, XML removes structure
- D. CSS defines structure, SGML defines presentation, XML defines style sheets

**Answer: A.** Slides 15, 16, 18: the big shift is from how a page looks to what the data means.

**71. What is the purpose of CSS according to the slides?**

- A. To let users define their own tags
- B. To validate the structure of data
- C. To describe music between instruments
- D. To separate presentation from content

**Answer: D.** Slide 16: CSS (1997) is a style sheet language that separates presentation from content, giving easier maintenance, better accessibility and faster pages.

**72. A project needs its own tags, nested structures and automatic validation of the data’s structure. Which language fits, according to the slides?**

- A. HTML
- B. XML
- C. CSS
- D. CGM

**Answer: B.** Slides 16–17: HTML has a small fixed tag set and cannot let users define tags, represent nested structures or validate structure; XML allows all three.

**73. Which of the following is something HTML CANNOT do, according to the slides?**

- A. Embed media in a page
- B. Embed metadata and scripts (DHTML)
- C. Let users define their own tags
- D. Be styled with style sheets

**Answer: C.** Slide 16: HTML can embed media, metadata and scripts and works with CSS, but it cannot let users define tags, represent nested structures or let applications validate structure.

**74. A project must store product data with nested structures and let applications validate its structure. Which choice is best justified?**

- A. HTML, because it lets users define their own tags and validate nested structures
- B. CSS, because style sheets can validate the structure of data for applications
- C. CGM, because it exchanges structured product data between different applications
- D. XML, because it allows nested structures and validation, which HTML cannot

**Answer: D.** Slides 16–17: HTML cannot let users define tags, represent nested structures or validate structure; XML supports all three.

**75. A project needs hypermedia with linking and timing independent of presentation. Why is HyTime a better fit than plain HTML?**

- A. HTML already schedules media along time axes, so HyTime only adds a second syntax for the same thing
- B. HyTime is a style sheet language that is applied to HTML pages one after another
- C. HyTime is limited to 2D vector graphics exchange between devices, like CGM
- D. HyTime provides linking and addressing, scheduling along time or space axes, and rendition, while HTML has a small fixed tag set

**Answer: D.** Slides 16 and 21: HTML has a small fixed tag set; HyTime is an SGML architecture for hypermedia with three parts: linking/addressing, scheduling, rendition.

**76. Which statement is a syntax requirement of XML?**

- A. End tags may be omitted
- B. Attribute values must be in quotes
- C. img and IMG are the same tag
- D. A DTD is mandatory

**Answer: B.** Slide 17: XML requires end tags, marked empty tags such as <br/>, case sensitivity, and quoted attribute values; a DTD is optional.

**77. Which fragment follows the XML syntax rules listed in the slides?**

- A. <img src=a.png>
- B. <img src="a.png"/>
- C. <IMG src="a.png"></img>
- D. <img src="a.png">

**Answer: B.** Slide 17: end tags cannot be omitted, empty tags are marked (<br/>), case matters (img ≠ IMG) and attribute values are quoted. Only the first option satisfies all four rules.

**78. Evaluate this XML fragment: <Title>Poems</title>**

- A. Not valid XML: case matters, so Title and title do not match
- B. Valid: tag names are not case sensitive, so Title and title are the same
- C. Valid: end tags may differ from start tags in XML as long as they close
- D. Not valid: XML does not allow an element named title anywhere in a file

**Answer: A.** Slide 17: in XML case matters (img ≠ IMG), so the start and end tags must match exactly.

**79. A claim states: “Every XML document must have a DTD.” Evaluate it.**

- A. Correct: without a DTD, tags cannot be written
- B. Incorrect: a DTD is optional in XML
- C. Correct: XML is a style sheet language that needs a DTD
- D. Incorrect: XML never allows a DTD

**Answer: B.** Slide 17 lists “A DTD is optional” among the XML requirements.

**80. What kind of compression does JPEG use?**

- A. Lossy and tunable, dropping what the eye barely sees
- B. Lossless, with a fixed palette of few colors
- C. None: it stores raw bitmaps
- D. Pointers into a library of symbols

**Answer: A.** Slide 19: JPEG is lossy and tunable, dropping what the eye barely sees. GIF is compressed with few colors; XBM, BMP and PCX are raw bitmaps.

**81. How does MPEG code video?**

- A. It stores every frame as a separate raw bitmap, with no audio at all
- B. It stores only short digital audio clips, such as AU and WAVE files
- C. It turns each frame into a keyword list that is kept as metadata
- D. It codes changes from periodic base images, together with audio

**Answer: D.** Slide 19: MPEG codes changes from periodic base images, with audio.

**82. Which format does the slide list for sending music between instruments and computers?**

- A. JPEG
- B. WAVE
- C. TIFF
- D. MIDI

**Answer: D.** Slide 19: MIDI is for music between instruments and computers. AU and WAVE are short digital audio clips; JPEG and TIFF are image formats.

**83. Which statement correctly distinguishes the image formats in the slides?**

- A. GIF is lossy and tunable; JPEG has few colors; BMP is a compressed format
- B. XBM and PCX are compressed with symbol libraries; PNG is a raw bitmap format
- C. TIFF is lossy and tunable; JPEG is used only for exchange with metadata
- D. XBM, BMP and PCX are raw bitmaps (large); GIF has few colors; JPEG is lossy and tunable

**Answer: D.** Slide 19 gives these properties for each format.

**84. A team must send many photographs where small quality loss is acceptable but file size matters. Which format choice is best justified?**

- A. BMP, because raw bitmaps are the smallest files and lose no quality at all
- B. GIF, because it supports unlimited colors with a very high compression ratio
- C. JPEG, because it is lossy and tunable and avoids the huge size of raw bitmaps
- D. MIDI, because it is the tunable format for sending images between devices

**Answer: C.** Slide 19: raw bitmaps (XBM, BMP, PCX) are very large, GIF is compressed with few colors, and JPEG is lossy and tunable.

**85. Which judgment about MPEG video is best supported by the slides?**

- A. MPEG stores each frame as a complete raw bitmap, so every frame is kept in full detail
- B. MPEG is a format for short audio clips only and has no way to represent moving images
- C. MPEG is only used for textual images, where it builds a library of symbols for the page
- D. Coding only the changes from periodic base images, with audio, avoids storing every frame in full

**Answer: D.** Slide 19: MPEG codes changes from periodic base images, with audio.

**86. The takeaway says multimedia formats trade size for quality. Which evidence from the slides best supports it?**

- A. GIF and PNG are both raw bitmaps, which shows that smaller files never lose quality
- B. MIDI sends music as large images, so smaller audio always means a lower quality
- C. MPEG stores each frame in full, so size and quality are unrelated in video formats
- D. JPEG is lossy but tunable and drops what the eye barely sees, while raw bitmaps are very large

**Answer: D.** Slides 19 and 24: raw bitmaps are very large; JPEG trades some quality for size; the takeaway is that multimedia formats trade size for quality.

**87. How are scanned text pages (textual images) compressed using symbols?**

- A. Each page is converted to ASCII by OCR and the image is then discarded entirely
- B. Every pixel is stored with 16 bits so that no information is lost
- C. Symbols go into a library, and each mark is stored as a pointer into it
- D. The page is split into keywords that are stored as metadata about the image

**Answer: C.** Slide 20: extract each symbol, build a library, and store each mark as a pointer; repeated symbols give strong compression.

**88. A scanned typed page contains the letter “e” hundreds of times. How does symbol-library compression store each “e”?**

- A. As a separate 16-bit Unicode character stored at each position of the page
- B. As a pointer to one copy of the “e” symbol in the library
- C. As a keyword in the metadata of the scanned page
- D. As a full bitmap repeated at each position where the letter appears

**Answer: B.** Slide 20: each symbol is extracted once into a library and each mark is stored as a pointer into it; repeated symbols therefore compress strongly.

**89. An archive of scanned pages is converted by OCR, but the output has recognition errors. Which technique do the slides suggest for searching this text?**

- A. Approximate search
- B. Exact Boolean matching only
- C. Hamming distance on whole documents
- D. Dropping the original images

**Answer: A.** Slide 20: OCR output can be poor, so approximate search helps.

**90. Which statement correctly contrasts the three ways to retrieve textual images?**

- A. OCR always gives perfect text; keywords work only for text; symbol matching is widely used
- B. Symbol matching needs metadata; OCR works for any media; keywords need a symbol library
- C. All three require the original application that created the scan in order to extract anything
- D. Keywords work for any media; OCR may be poor so approximate search helps; symbol matching is promising but unpursued

**Answer: D.** Slide 20 lists exactly these three ways and their status.

**91. A team proposes symbol matching in the compressed image as its main strategy for retrieving scanned pages today. Evaluate this proposal.**

- A. Sound: the slides say it is the most widely used method because it needs no keywords or OCR
- B. Risky as a main strategy: the slides call it promising but not yet pursued, whereas keywords work for any media
- C. Unnecessary: OCR always gives perfect text, so matching symbols in the image adds nothing
- D. Impossible: scanned pages contain no symbols, so nothing could be matched in the image

**Answer: B.** Slide 20: keywords/metadata work for any media, OCR can be poor (approximate search helps), and symbol matching is promising but not yet pursued.

**92. What is HyTime?**

- A. A format for exchanging 2D vector and raster graphics independent of any device
- B. A language for describing interactive 3D objects and worlds on the Web
- C. An SGML architecture for hypermedia: locating, linking and timing objects
- D. A markup language for mathematical formulas derived from XML tags

**Answer: C.** Slide 21: HyTime (ISO/IEC 10744) is an SGML architecture for hypermedia: locating objects, linking them and timing them, independent of presentation.

**93. Which HyTime part would you use to place objects along a time axis?**

- A. Base linking and addressing
- B. Rendition
- C. Scheduling
- D. The DTD for e-mail

**Answer: C.** Slide 21: HyTime’s three parts are base linking and addressing, scheduling along time or space axes, and rendition.

**94. Which requirement–standard pairing is correct?**

- A. Interactive 3D worlds: CGM; 2D graphics exchange: HyTime; hypermedia: VRML
- B. Interactive 3D worlds: VRML; 2D graphics exchange: CGM; hypermedia linking and timing: HyTime
- C. Interactive 3D worlds: HyTime; 2D graphics: VRML; hypermedia: CGM
- D. Interactive 3D worlds: MARC; 2D graphics: RDF; hypermedia: DOM

**Answer: B.** Slide 21: CGM (ISO 8632) exchanges 2D graphics; VRML (ISO/IEC 14772-1) models interactive 3D worlds; HyTime (ISO/IEC 10744) handles hypermedia.

**95. A company needs interactive 3D worlds on the Web. Which standard is best justified?**

- A. CGM, which exchanges 2D vector and raster graphics
- B. MARC, which stores library records
- C. DSSSL, which formats SGML output
- D. VRML (ISO/IEC 14772-1), the de facto 3D standard for the Web

**Answer: D.** Slide 21: VRML describes interactive 3D objects and worlds; CGM is for 2D graphics exchange.

**96. Which pairing of style sheet language and markup family matches the taxonomy of Web languages?**

- A. CSS with SGML, DSSSL with HTML, XSL with RDF
- B. XSL with SGML, CSS with XML, DSSSL with HTML
- C. DSSSL with SGML, CSS with HTML, XSL with XML
- D. DSSSL with XML, CSS with RDF, XSL with HTML

**Answer: C.** Slide 22: DSSSL is the style sheet for SGML, CSS for HTML, and XSL (derived from DSSSL) for XML.

**97. Which set contains only languages defined with XML in the taxonomy?**

- A. HTML, TEI Lite, RDF
- B. SMIL, TEI Lite, HTML
- C. MathML, HTML, DSSSL
- D. RDF, MathML, SMIL

**Answer: D.** Slide 22: languages defined with XML are RDF, MathML, SMIL and the next-generation HTML. HTML and TEI Lite are defined with SGML; DSSSL is a style sheet language.

**98. A student states, “XSL is derived from CSS.” Evaluate this claim using the taxonomy of Web languages.**

- A. Incorrect: XSL is the style sheet language for XML, derived from DSSSL
- B. Correct: XSL is the style sheet language for HTML and is derived from CSS
- C. Correct: XSL replaces SGML as the metalanguage for the next-generation Web
- D. Incorrect: XSL is a metalanguage derived from HyTime for hypermedia

**Answer: A.** Slide 22: XML’s style sheets are XSL (derived from DSSSL); CSS belongs to HTML.

**99. Which pattern do the “trends and research issues” slides describe?**

- A. Each standard is being replaced by its own proprietary binary format that cannot move between applications
- B. XML is being abandoned in favor of the small fixed tag set of HTML for all new Web data
- C. The standards are diverging into unrelated efforts that deliberately avoid the Web as the main application
- D. Existing standards are being combined or re-encoded around SGML/XML and the Web (e.g., STEP with SGML, MARC and CGM into XML)

**Answer: D.** Slide 23: the main trend is convergence and integration, with the Web at the center (DOM, VRML + Dynamic HTML, STEP + SGML, MARC and CGM meet XML).

**100. A commentator says, “ODA will replace SGML because it is the dominant standard.” Which judgment is supported?**

- A. Supported: ODA is now used more widely than SGML in Europe and elsewhere
- B. Supported: ODA is a part of XML and extends it
- C. Unsupported: ODA (ISO 8613), a European alternative to SGML, saw little use
- D. Unsupported: ODA is a style sheet language for SGML documents

**Answer: C.** Slide 23: ODA, a European alternative to SGML (ISO 8613), saw little use.

