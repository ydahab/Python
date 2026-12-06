# Information Retrieval: 100 Multiple-Choice Questions
## Searching the Web

Level 2: Understand: 25 · Level 3: Apply: 25 · Level 4: Analyze: 25 · Level 5: Evaluate: 25 · Total 100

Question 1 — Bloom’s Level: Level 2: Understand
Why can a search engine not read every page one by one each time someone searches?
A. There are billions of pages, far too many to scan for each query
B. Pages are written in too many languages for any engine to read
C. Most pages are blocked from being read by the engine
D. Each page can be read only once, on the day it is created
Answer: A. There are billions of pages, far too many to scan for each query
Explanation: Slide 3 (“Enormous”): billions of pages, too many to scan one by one for each query.

Question 2 — Bloom’s Level: Level 2: Understand
What does the slide mean when it calls the web “messy”?
A. Pages vary in language, format, quality and structure, with no common schema
B. Pages are always stored in the wrong order on the servers of the web
C. Every page contains spam that has to be removed by the engine first
D. Pages disappear from the web before the engine has had time to read them
Answer: A. Pages vary in language, format, quality and structure, with no common schema
Explanation: Slide 3 (“Messy”): pages vary in language, format, quality and structure; there is no common schema.

Question 3 — Bloom’s Level: Level 2: Understand
Why must a search engine judge trust and not only match words?
A. Most queries contain spelling mistakes
B. Pages change faster than they can be downloaded
C. Short queries can mean several different things
D. Some authors try to game rankings with spam
Answer: D. Some authors try to game rankings with spam
Explanation: Slide 3 (“Adversarial”): some authors try to game rankings with spam, so the engine must judge trust.

Question 4 — Bloom’s Level: Level 2: Understand
What does the index stage do?
A. It analyzes page text and stores it in a structure built for fast lookup
B. It follows links in order to discover and download pages from the web
C. It scores the pages that match when someone types a query into the engine
D. It shows titles, snippets and extras to the person who is searching on the web
Answer: A. It analyzes page text and stores it in a structure built for fast lookup
Explanation: Slide 4: Index — page text is analyzed and stored in a structure built for fast lookup.

Question 5 — Bloom’s Level: Level 2: Understand
According to the “two timelines” note, which steps happen live, each time someone types a query?
A. Ranking and presenting
B. Crawling and indexing
C. Crawling and ranking
D. Indexing and presenting
Answer: A. Ranking and presenting
Explanation: Slide 4: crawling and indexing run continuously in the background; ranking and presenting happen live for each query.

Question 6 — Bloom’s Level: Level 2: Understand
How does a crawler discover new pages?
A. It follows the links found on pages it has already downloaded
B. It asks every website for a list of its newest pages
C. It guesses addresses by changing letters in known URLs
D. It reads the queries that people type
Answer: A. It follows the links found on pages it has already downloaded
Explanation: Slide 5: every link found on a page is a new address to visit, so discovery spreads outward from the seeds.

Question 7 — Bloom’s Level: Level 2: Understand
What does it mean for a crawler to “be polite”?
A. It downloads only the pages that other sites have linked to from their own pages
B. It respects site rules such as robots.txt and limits how fast it requests pages
C. It revisits the static pages more often than the pages that change all the time
D. It ignores every page that is a near-identical copy of another page on the web
Answer: B. It respects site rules such as robots.txt and limits how fast it requests pages
Explanation: Slide 5: crawlers respect site rules such as robots.txt and limit how fast they request pages.

Question 8 — Bloom’s Level: Level 2: Understand
Why does a crawler skip near-identical copies of a page?
A. So that the index can store only short pages
B. So that they do not crowd the results
C. So that every page is visited exactly once a day
D. So that pages from the same site are ranked equally
Answer: B. So that they do not crowd the results
Explanation: Slide 5 (“Skip duplicates”): near-identical copies are detected so they do not crowd the results.

Question 9 — Bloom’s Level: Level 2: Understand
Why must a crawler decide which pages to visit first?
A. All pages must be fetched in alphabetical order of their addresses on the web
B. Resources are limited, so important pages should be fetched early
C. Pages change only at the moment when the crawler fetches them from their site
D. Websites accept only one visit per day from a crawler, whatever the page may be
Answer: B. Resources are limited, so important pages should be fetched early
Explanation: Slide 6: “Which pages to visit first?” — resources are limited, so important pages should be fetched early.

Question 10 — Bloom’s Level: Level 2: Understand
In text processing, what is a “token”?
A. A root form that several words share
B. A common word that is dropped from the index
C. A link that points to another page
D. An individual word obtained by splitting the text
Answer: D. An individual word obtained by splitting the text
Explanation: Slide 7 (“Tokenize”): split the text into individual words, called tokens.

Question 11 — Bloom’s Level: Level 2: Understand
Why is the same text processing applied to the user’s query?
A. So the words typed and the words in the index speak the same language
B. So that the queries can be stored in the index in the same way as the pages
C. So that the query is never longer than the page that it is compared against
D. So that the links which a query contains can be followed by the crawler later
Answer: A. So the words typed and the words in the index speak the same language
Explanation: Slide 7 callout: the same processing is applied to your query, so both sides match.

Question 12 — Bloom’s Level: Level 2: Understand
What is the purpose of stemming?
A. To split the text of a page into the separate words that it is made up of
B. To reduce words to a root form, so “dogs” matches “dog”
C. To change all the letters of the words in the text into lowercase letters
D. To remove the very common words, such as “the”, from the text of the page
Answer: B. To reduce words to a root form, so “dogs” matches “dog”
Explanation: Slide 7 (“Stem”): reduce words to a root form so “dogs” matches “dog”.

Question 13 — Bloom’s Level: Level 2: Understand
What does an inverted index store?
A. For each page, the list of terms it contains
B. For each link, the pages that follow it
C. For each user, the queries typed so far
D. For each term, the list of pages that contain it
Answer: D. For each term, the list of pages that contain it
Explanation: Slide 9: for each term, list the pages that contain it, like the index at the back of a book.

Question 14 — Bloom’s Level: Level 2: Understand
What is a postings list?
A. The list of the terms that are found on one single page of the web
B. The list of links that a crawler has not yet had time to follow from a page
C. The list of the results that are shown to the user on the first page of results
D. The list of pages for a term, which can also hold counts and positions
Answer: D. The list of pages for a term, which can also hold counts and positions
Explanation: Slide 9 (“Postings”): the list of pages for a term is its postings list; it can also store counts and positions.

Question 15 — Bloom’s Level: Level 2: Understand
Why is the inverted index built offline?
A. Because queries cannot be answered while the web changes
B. Because the index must be rebuilt for every query
C. The work is done once per page, so each query is just a fast lookup
D. Because users prefer to wait for results
Answer: C. The work is done once per page, so each query is just a fast lookup
Explanation: Slide 9 (“Built offline”): the work is done once per page, so each query is a fast lookup.

Question 16 — Bloom’s Level: Level 2: Understand
In the “cheap cairo” example, what does the combine step do?
A. It adds together all pages from both lists
B. It keeps only the pages that appear in one list
C. It orders the pages by their publication date
D. It keeps the pages that appear in both lists
Answer: D. It keeps the pages that appear in both lists
Explanation: Slide 11 (“Combine”): keep pages in both lists: Pages 1 and 3.

Question 17 — Bloom’s Level: Level 2: Understand
What happens to the scored pages after ranking?
A. They are sorted by the date they were crawled
B. They are removed from the index
C. They are shown in the order the crawler found them
D. They are sorted by score, and the top results are shown first
Answer: D. They are sorted by score, and the top results are shown first
Explanation: Slide 12: pages are sorted by score, and the top results are shown first.

Question 18 — Bloom’s Level: Level 2: Understand
What does the “term rarity” signal ask?
A. Whether trusted pages link to the page
B. How distinctive the matched words are
C. Whether the information is recent enough
D. Where the person asking is located
Answer: B. How distinctive the matched words are
Explanation: Slide 13: term rarity — how distinctive are the matched words? “quantum” says more than “the”.

Question 19 — Bloom’s Level: Level 2: Understand
What is the core idea behind using links in ranking?
A. A link means the two pages contain the same words
B. A link from one page to another works like a recommendation
C. A link shows that a page is recent
D. A link proves that a page is not spam
Answer: B. A link from one page to another works like a recommendation
Explanation: Slide 14 (“Core idea”): a link from one page to another works like a recommendation.

Question 20 — Bloom’s Level: Level 2: Understand
What does precision measure?
A. Of all relevant pages, how many were found
B. How quickly results are shown
C. Of the results shown, how many are relevant
D. How many pages the engine has indexed
Answer: C. Of the results shown, how many are relevant
Explanation: Slide 15: precision — of the results shown, how many are relevant?

Question 21 — Bloom’s Level: Level 2: Understand
What does recall measure?
A. Of all relevant pages, how many were found
B. Of the results shown, how many are relevant
C. How many results appear on the first page
D. How often users return to the engine
Answer: A. Of all relevant pages, how many were found
Explanation: Slide 15: recall — of all relevant pages, how many were found?

Question 22 — Bloom’s Level: Level 2: Understand
Why does the operators slide tell readers to check the engine’s help page?
A. Operators work only on the first page of results
B. Support and exact syntax vary by search engine
C. Operators are removed when pages are indexed
D. Operators change the ranking signals
Answer: B. Support and exact syntax vary by search engine
Explanation: Slide 18 note: support and exact syntax vary by search engine, so check the engine’s help page.

Question 23 — Bloom’s Level: Level 2: Understand
What do filters add to a search?
A. New words that are chosen and added to the query by the engine on its own
B. A new ranking signal that is attached to every page of the results list
C. Conditions on the query, without changing its words
D. A separate copy of the query that is sent to each of the websites in turn
Answer: C. Conditions on the query, without changing its words
Explanation: Slide 20 callout: filters add conditions to your query without changing its words.

Question 24 — Bloom’s Level: Level 2: Understand
What does “rank is not truth” mean?
A. A high position means the page has been checked and approved by experts
B. A low position means the page contains false claims and wrong information
C. A high position means the engine predicts relevance, not a correct claim
D. Position depends only on how recent the page is, and not on anything else
Answer: C. A high position means the engine predicts relevance, not a correct claim
Explanation: Slide 21: a high position means the engine predicts relevance, not that the claim is correct.

Question 25 — Bloom’s Level: Level 2: Understand
How do the takeaways describe the stages of web search?
A. Index, crawl, present and rank
B. Crawl, index, rank and present
C. Filter, crawl, index and present
D. Rank, filter, refine and present
Answer: B. Crawl, index, rank and present
Explanation: Slide 22: web search runs in four stages: crawl, index, rank and present.

Question 26 — Bloom’s Level: Level 3: Apply
After lowercasing and removing filler words, a text reads “running | dogs | barking”. What does stemming produce?
A. running | dog | bark
B. run | dog | bark
C. run | dogs | barking
D. the | run | dog
Answer: B. run | dog | bark
Explanation: Slide 8: after stemming the example becomes run | dog | bark.

Question 27 — Bloom’s Level: Level 3: Apply
A user searches “dog barks”. According to the processing example, what happens with the page about “The Running Dogs are barking!”?
A. The query does not match, because the word “barks” is not the word “barking”
B. The query matches only if the user adds the word “running” to the query
C. The query is rejected, because it does not contain any filler words at all
D. The query becomes dog | bark, so it matches although the exact words differ
Answer: D. The query becomes dog | bark, so it matches although the exact words differ
Explanation: Slide 8 callout: a query for “dog barks” also becomes dog | bark, so it matches the page.

Question 28 — Bloom’s Level: Level 3: Apply
Using the tiny index, which page contains both “cheap” and “hotels”?
A. Page 1
B. Page 2
C. Page 3
D. No page
Answer: C. Page 3
Explanation: Slide 10: cheap → Pages 1, 3; hotels → Page 3; the common page is Page 3.

Question 29 — Bloom’s Level: Level 3: Apply
Using the tiny index, which pages match the query “travel cairo”?
A. Pages 1 and 3
B. Pages 1, 2 and 3
C. Page 2 only
D. No page
Answer: C. Page 2 only
Explanation: Slide 10: travel → Page 2; cairo → Pages 1, 2, 3; the common page is Page 2 (the deck’s “check yourself” question).

Question 30 — Bloom’s Level: Level 3: Apply
Using the tiny index, how many pages match the query “cheap travel”?
A. One page
B. Two pages
C. None
D. Three pages
Answer: C. None
Explanation: Slide 10: cheap → Pages 1, 3 and travel → Page 2; no page appears in both lists.

Question 31 — Bloom’s Level: Level 3: Apply
Which single term in the tiny index returns exactly Pages 1 and 3?
A. cairo
B. cheap
C. flights
D. travel
Answer: B. cheap
Explanation: Slide 10: cheap → Pages 1, 3; cairo → 1, 2, 3; flights → 1; travel → 2.

Question 32 — Bloom’s Level: Level 3: Apply
Using the tiny index, which page matches “cairo guide”?
A. Page 1
B. Page 3
C. Pages 1 and 3
D. Page 2
Answer: D. Page 2
Explanation: Slide 10: cairo → Pages 1, 2, 3; guide → Page 2; the common page is Page 2.

Question 33 — Bloom’s Level: Level 3: Apply
A user searches “cheap flights”. Using the tiny index, which page is returned?
A. Page 2
B. Page 3
C. Pages 1 and 3
D. Page 1
Answer: D. Page 1
Explanation: Slide 10: cheap → Pages 1, 3; flights → Page 1; the common page is Page 1 (“cheap flights to Cairo”).

Question 34 — Bloom’s Level: Level 3: Apply
A user wants today’s news. Which ranking signal matters most for this query?
A. Term rarity
B. Link authority
C. Quality of thin copies
D. Freshness
Answer: D. Freshness
Explanation: Slide 13: freshness — news versus a timeless recipe.

Question 35 — Bloom’s Level: Level 3: Apply
A user types “pharmacy” and sees nearby results. Which signal is at work?
A. Term rarity
B. Freshness
C. Link authority
D. Context
Answer: D. Context
Explanation: Slide 13: context — where and who is asking; “pharmacy” shows nearby results.

Question 36 — Bloom’s Level: Level 3: Apply
Two pages contain the query words. One has them in the title and the other only in a footer. Which signal favours the first page?
A. Freshness
B. Context
C. Term match
D. Link authority
Answer: C. Term match
Explanation: Slide 13: term match — words in the title count for more than in a footer.

Question 37 — Bloom’s Level: Level 3: Apply
Page A is linked to by a respected page, and Page B by an unknown page. Which page does link analysis favour?
A. Page A, because a link from a respected page counts for more
B. Page B, because unknown pages link more honestly
C. Neither, because all links count equally
D. Both equally, because each has one link
Answer: A. Page A, because a link from a respected page counts for more
Explanation: Slide 14 (“Not all votes equal”): a link from a respected page counts for more than a link from an unknown one.

Question 38 — Bloom’s Level: Level 3: Apply
An engine shows 10 results and 6 of them are relevant. What is the precision of this result list?
A. 6 out of the total number of relevant pages
B. 4 out of 10
C. 10 out of 6
D. 6 out of 10
Answer: D. 6 out of 10
Explanation: Slide 15: precision is the fraction of shown results that are relevant: 6 of 10.

Question 39 — Bloom’s Level: Level 3: Apply
There are 20 relevant pages on the web, and the engine found 5 of them. What is the recall?
A. 5 out of the number of results shown
B. 20 out of 5
C. 5 out of 20
D. 15 out of 20
Answer: C. 5 out of 20
Explanation: Slide 15: recall is the fraction of all relevant pages that were found: 5 of 20.

Question 40 — Bloom’s Level: Level 3: Apply
A user finds that many of the top 10 results are useless. Which quality measure is low?
A. Recall
B. Freshness
C. Precision
D. Link authority
Answer: C. Precision
Explanation: Slide 15: high precision means few useless results; it matters most on the first page.

Question 41 — Bloom’s Level: Level 3: Apply
A user wants the animal’s top speed, but the query “jaguar” is ambiguous. Which stronger query does the slide give?
A. jaguar please tell me about it
B. jaguar top speed km/h animal
C. the fast jaguar in the world
D. jaguar car or the cat species
Answer: B. jaguar top speed km/h animal
Explanation: Slide 17: jaguar → jaguar top speed km/h animal (meaning and goal are clear).

Question 42 — Bloom’s Level: Level 3: Apply
How should “how do I make my computer faster please” be rewritten according to the slide?
A. how to make faster computer
B. computer please faster
C. faster
D. speed up slow laptop startup
Answer: D. speed up slow laptop startup
Explanation: Slide 17: filler removed, key terms kept: “speed up slow laptop startup”.

Question 43 — Bloom’s Level: Level 3: Apply
A user wants pages that contain the exact phrase information retrieval. Which operator should be used?
A. The minus sign before the phrase
B. Quotation marks around the phrase
C. The word OR between the two words
D. The filetype: operator
Answer: B. Quotation marks around the phrase
Explanation: Slide 18: quotes match an exact phrase, e.g., “information retrieval”.

Question 44 — Bloom’s Level: Level 3: Apply
A user wants results about the animal and not about cars. Which query follows the slide?
A. jaguar speed OR car
B. jaguar speed filetype:car
C. jaguar speed -car
D. jaguar speed intitle:car
Answer: C. jaguar speed -car
Explanation: Slide 18: the minus sign excludes a word, e.g., jaguar speed -car.

Question 45 — Bloom’s Level: Level 3: Apply
A user wants to search only inside wikipedia.org for “inverted index”. Which query follows the slide?
A. intitle:wikipedia.org inverted index
B. filetype:wikipedia.org inverted index
C. inverted index OR wikipedia.org
D. site:wikipedia.org inverted index
Answer: D. site:wikipedia.org inverted index
Explanation: Slide 18: site: searches within one website, e.g., site:wikipedia.org inverted index.

Question 46 — Bloom’s Level: Level 3: Apply
A user wants PDF documents about search engine reports. Which query follows the slide?
A. site:pdf search engine report
B. intitle:pdf search engine report
C. search engine report OR pdf
D. filetype:pdf search engine report
Answer: D. filetype:pdf search engine report
Explanation: Slide 18: filetype: finds a document format, e.g., filetype:pdf search engine report.

Question 47 — Bloom’s Level: Level 3: Apply
A search returns far too many results. What does the workflow slide suggest?
A. Remove a term and use a more general phrase
B. Add specifics or exclude words
C. Use a synonym for each word
D. Repeat the same query with a different engine
Answer: B. Add specifics or exclude words
Explanation: Slide 19: too many results? add specifics or exclude words.

Question 48 — Bloom’s Level: Level 3: Apply
A search returns very few results. What does the workflow slide suggest?
A. Remove a term, use a synonym or try a more general phrase
B. Add more specific words and exclude some of the others from the query
C. Add the date of the page to the query to cut down the number of results
D. Stop searching and accept that the web has no pages about the topic
Answer: A. Remove a term, use a synonym or try a more general phrase
Explanation: Slide 19: too few results? remove a term, use a synonym or try a more general phrase.

Question 49 — Bloom’s Level: Level 3: Apply
A user needs only pages from the past month. Which tool from the filters slide helps?
A. The time filter
B. The region filter
C. The advanced search form’s excluded-words field
D. The natural-language question
Answer: A. The time filter
Explanation: Slide 20 (“Time”): limit to the past day, month or year when freshness matters.

Question 50 — Bloom’s Level: Level 3: Apply
A user sees a result labelled “sponsored”. How should it be read, according to the slides?
A. As the most trustworthy result that can be found on the whole page
B. As a result that was chosen only because of its link authority score
C. As a paid placement, so its purpose should be considered
D. As a result that was picked because of the location of the person searching
Answer: C. As a paid placement, so its purpose should be considered
Explanation: Slide 21 (“Purpose”): is it informing, selling or persuading? Sponsored results are paid placements.

Question 51 — Bloom’s Level: Level 4: Analyze
Which pairing of challenge and cause is correct?
A. Changing: pages vary in their language, format and structure from site to site
B. Messy: some of the authors try to game the rankings with spam on their pages
C. Ambiguous: there are billions of pages and too many of them to scan one by one
D. Changing: pages appear, change and disappear, so a copy may go stale
Answer: D. Changing: pages appear, change and disappear, so a copy may go stale
Explanation: Slide 3 gives each challenge with its explanation.

Question 52 — Bloom’s Level: Level 4: Analyze
Crawling is slow and continuous, yet answers appear in a fraction of a second. Which feature of the design explains this?
A. Each query starts a new crawl of only those pages that seem relevant to the words typed
B. Ranking is carried out before the user types the query, so no work is left to do at query time
C. The index is built from the query that the user types, one query after another, in real time
D. Crawling and indexing run in the background, so a query only looks up prepared structures
Answer: D. Crawling and indexing run in the background, so a query only looks up prepared structures
Explanation: Slide 4 (two timelines) and slide 9: background work is done once per page; each query is a lookup.

Question 53 — Bloom’s Level: Level 4: Analyze
Which stage produces the structure that the ranking stage looks up at query time?
A. Crawl
B. Present
C. Index
D. Filter
Answer: C. Index
Explanation: Slides 4 and 11: the index stores terms with their pages; at query time the engine looks up the lists, then combines and scores.

Question 54 — Bloom’s Level: Level 4: Analyze
Given how crawlers discover pages, why might a new page that no other page links to be missing from results?
A. Crawlers find pages by following links, so an unlinked page may never be found
B. The page is ranked so low that the engine never shows it to anyone who searches
C. The crawler deliberately removes every page that is new to the web at that time
D. The page contains too many words for the engine to be able to store it in the index
Answer: A. Crawlers find pages by following links, so an unlinked page may never be found
Explanation: Slide 5 callout: a page that no other page links to, and that nobody submits, may never be found.

Question 55 — Bloom’s Level: Level 4: Analyze
How do the crawler decisions “How fast to fetch?” and “How often to come back?” differ?
A. The first balances site overload against an outdated index; the second depends on how much a page changes
B. The first concerns spam on the pages; the second concerns the duplicates of the pages that were found
C. The first concerns the ranking of the pages; the second concerns the snippets that are shown for them
D. The first concerns the pages to be ignored; the second concerns the seed pages that the crawler starts from
Answer: A. The first balances site overload against an outdated index; the second depends on how much a page changes
Explanation: Slide 6: too fast can overload a website and too slow leaves the index outdated; news changes hourly while an old article may never change.

Question 56 — Bloom’s Level: Level 4: Analyze
Which statement correctly contrasts normalizing and stemming?
A. Normalizing lowercases and unifies variants, whereas stemming reduces words to a root form
B. Normalizing drops common words, whereas stemming splits the text
C. Normalizing splits text into tokens, whereas stemming lowercases letters
D. Normalizing follows links, whereas stemming ranks the pages
Answer: A. Normalizing lowercases and unifies variants, whereas stemming reduces words to a root form
Explanation: Slide 7: normalize — lowercase everything and unify variants; stem — reduce words to a root form.

Question 57 — Bloom’s Level: Level 4: Analyze
In the text-processing table, at which stage does the number of tokens first fall from five to three?
A. After tokenizing the text
B. After lowercasing the tokens
C. After stemming the words
D. After removing filler
Answer: D. After removing filler
Explanation: Slide 8: tokenizing and lowercasing keep five tokens; removing filler words leaves running | dogs | barking; stemming keeps three tokens.

Question 58 — Bloom’s Level: Level 4: Analyze
How does an inverted index reverse the question that a page-by-page scan asks?
A. Instead of “which pages contain this word?” it stores “what words are in this page?”
B. Instead of “what words are in this page?” it stores “which pages contain this word?”
C. Instead of storing words it stores the links of every page
D. Instead of listing pages it lists the users who visited them
Answer: B. Instead of “what words are in this page?” it stores “which pages contain this word?”
Explanation: Slide 9 (“Terms to pages”): the question is flipped, hence “inverted”.

Question 59 — Bloom’s Level: Level 4: Analyze
Which pair of terms in the tiny index has identical lists of pages?
A. cairo and cheap
B. flights and hotels
C. cheap and flights
D. guide and travel
Answer: D. guide and travel
Explanation: Slide 10: guide → Page 2 and travel → Page 2; the other pairs differ.

Question 60 — Bloom’s Level: Level 4: Analyze
Which term in the tiny index would help least to tell the three pages apart?
A. cairo
B. flights
C. guide
D. hotels
Answer: A. cairo
Explanation: Slide 10: cairo appears in all three pages, whereas flights, guide and hotels each point to a single page.

Question 61 — Bloom’s Level: Level 4: Analyze
How do the combine and score steps differ in answering a query?
A. Combine selects the candidate pages; score orders them by how well they match
B. Combine orders the pages that were found; score selects the candidate pages to be shown
C. Combine downloads the pages from their sites; score removes the duplicates from the index
D. Combine and score are one and the same step, only carried out in a different order of time
Answer: A. Combine selects the candidate pages; score orders them by how well they match
Explanation: Slide 11: combine keeps pages in both lists; score orders the candidates by how well they match.

Question 62 — Bloom’s Level: Level 4: Analyze
Why does the slide say that order matters more than the number of matches?
A. The number of matches is always unknown to the engine, so it cannot be shown to anyone
B. A popular query can match millions of pages, and most people never look past page one
C. Pages are removed from the index after they have been shown once to a person searching
D. A count of the matches is displayed only on the first page, so it is of no use to anybody
Answer: B. A popular query can match millions of pages, and most people never look past page one
Explanation: Slide 12: a popular query can match millions of pages; most people never look past the first page, so ranking quality is what users experience.

Question 63 — Bloom’s Level: Level 4: Analyze
How does “term match” differ from “term rarity”?
A. Term match asks how recent a page is; term rarity asks which trusted pages are linking to the page
B. Term match asks whether and where the words appear; rarity asks how distinctive the matched words are
C. Term match asks where the user is located; term rarity asks what words the user has typed in
D. Term match is a signal used for ranking the pages; term rarity is a signal used for crawling them
Answer: B. Term match asks whether and where the words appear; rarity asks how distinctive the matched words are
Explanation: Slide 13: term match — do the query words appear, and where? Term rarity — how distinctive are the matched words?

Question 64 — Bloom’s Level: Level 4: Analyze
What does the contrast between news and a timeless recipe imply about the freshness signal?
A. How much freshness matters depends on the topic of the query
B. Freshness should be ignored for all topics
C. Freshness is more important than every other signal
D. Freshness matters only for pages with many links
Answer: A. How much freshness matters depends on the topic of the query
Explanation: Slide 13: freshness — news versus a timeless recipe.

Question 65 — Bloom’s Level: Level 4: Analyze
A page is cited by many reputable sites but its content is out of date. Which two ranking signals could disagree about it?
A. Term rarity and term match
B. Link authority and freshness
C. Context and quality
D. Term match and context
Answer: B. Link authority and freshness
Explanation: Slide 13: link authority asks whether trusted pages link to a page, while freshness asks whether the information is recent enough.

Question 66 — Bloom’s Level: Level 4: Analyze
Why are link signals combined with many others instead of being used alone?
A. Links can be bought or faked
B. Links are not stored in the index
C. Links make the index larger than the web
D. Links cannot be followed by crawlers
Answer: A. Links can be bought or faked
Explanation: Slide 14 (“Limits”): links can be bought or faked, so link signals are combined with many others.

Question 67 — Bloom’s Level: Level 4: Analyze
Which statement describes the “recursive” idea behind PageRank as presented?
A. A page is important if it links to many pages
B. A page is important if it was crawled many times
C. A page is important if important pages link to it
D. A page is important if its title is short
Answer: C. A page is important if important pages link to it
Explanation: Slide 14 (“Recursive”): a page is important if important pages link to it.

Question 68 — Bloom’s Level: Level 4: Analyze
Which change in search scope raises recall but lowers precision?
A. Making the search narrower
B. Showing only the first page
C. Making the search broader
D. Removing every operator
Answer: C. Making the search broader
Explanation: Slide 15 callout: broad searches raise recall but lower precision; narrow searches do the opposite.

Question 69 — Bloom’s Level: Level 4: Analyze
Why does the slide call the first query “a draft”?
A. Reading the results shows how to adjust the query
B. Queries are saved as drafts by the engine
C. The engine ignores the first query
D. Drafts are shorter than final queries
Answer: A. Reading the results shows how to adjust the query
Explanation: Slide 16 (“Expect to iterate”): the first query is a draft; read the results and adjust.

Question 70 — Bloom’s Level: Level 4: Analyze
What do all four rewrites in the weak-to-strong table have in common?
A. They remove filler or ambiguity and add topic, task or context
B. They add operators to every query
C. They make each query longer than a full sentence
D. They replace nouns with synonyms
Answer: A. They remove filler or ambiguity and add topic, task or context
Explanation: Slide 17: meaning and goal are clear, topic narrowed to the task, route and date added, filler removed.

Question 71 — Bloom’s Level: Level 4: Analyze
In the rewrite “flights” → “flights Cairo to Dubai December”, which kinds of details were added?
A. The price and the airline
B. The page title and the source
C. The route and the date
D. The file type and the language
Answer: C. The route and the date
Explanation: Slide 17: route and date added.

Question 72 — Bloom’s Level: Level 4: Analyze
How do quotation marks differ from the OR operator?
A. Quotes accept either term; OR requires the exact phrase
B. Quotes search within one site; OR excludes a word
C. Quotes find a file type; OR finds a title word
D. Quotes require the exact phrase; OR accepts either term
Answer: D. Quotes require the exact phrase; OR accepts either term
Explanation: Slide 18: quotes match an exact phrase; OR accepts either term.

Question 73 — Bloom’s Level: Level 4: Analyze
Which operators narrow a search by requiring or excluding something, and which widens it?
A. OR narrows the search; minus and site: widen it by adding more pages
B. Minus and site: narrow; OR widens by accepting either
C. Quotes widen the search; minus and OR narrow it by cutting down results
D. All of the operators have the very same effect on the pages that are returned
Answer: B. Minus and site: narrow; OR widens by accepting either
Explanation: Slide 18: minus excludes a word, site: restricts to one website, OR accepts either term.

Question 74 — Bloom’s Level: Level 4: Analyze
Why does the workflow place “Scan” before “Adjust”?
A. Adjusting is possible only after one of the filters on the results page has been applied first
B. Scanning removes the spam pages from the list of results before the user has to read them
C. Reading titles, snippets and sources shows useful words to use when adjusting
D. Scanning rewrites the query of the user automatically, so that no adjusting is needed at all
Answer: C. Reading titles, snippets and sources shows useful words to use when adjusting
Explanation: Slide 19: scan — read titles, snippets and sources and note useful words; adjust — add specific terms, remove noise or use operators.

Question 75 — Bloom’s Level: Level 4: Analyze
Which of the five checks on the judging slide addresses whether a page is trying to sell something?
A. Purpose
B. Source
C. Date
D. Evidence
Answer: A. Purpose
Explanation: Slide 21: purpose — is it informing, selling or persuading? Sponsored results are paid placements.

Question 76 — Bloom’s Level: Level 5: Evaluate
A student proposes that an engine can simply scan every page for each query. How sound is this plan?
A. Sound: scanning avoids the cost of building and keeping an index of all the pages up to date
B. Unsound: billions of pages make scanning for every query far too slow, hence the index
C. Sound: an index is not able to represent pages that have no fixed structure or common schema
D. Unsound: because a scan of the pages would not be able to find phrases that are exact ones
Answer: B. Unsound: billions of pages make scanning for every query far too slow, hence the index
Explanation: Slides 3 and 9: billions of pages are too many to scan for each query; an index turns each query into a fast lookup.

Question 77 — Bloom’s Level: Level 5: Evaluate
The owner of a new site expects it to appear in results at once, with no links to it and no submission. Judge this expectation.
A. Unrealistic: a page nobody links to or submits may never be found by the crawler
B. Realistic: the engines index every page that is published on the web right away
C. Realistic: pages are found by reading the words that the people type into the engine
D. Unrealistic: because the new pages are always ranked last in the list of the results
Answer: A. Unrealistic: a page nobody links to or submits may never be found by the crawler
Explanation: Slide 5 callout: a page that no other page links to, and that nobody submits, may never be found.

Question 78 — Bloom’s Level: Level 5: Evaluate
A crawler is set to request pages as fast as possible to keep the index fresh. Judge this setting.
A. Good: speed is the one and only goal that matters for a crawler that runs on the web
B. Poor: crawlers should be polite and limit speed, since fast fetching can overload a site
C. Good: websites never limit the number of requests that they accept from a crawler
D. Poor: because fresh pages are never needed by an engine that answers the queries of users
Answer: B. Poor: crawlers should be polite and limit speed, since fast fetching can overload a site
Explanation: Slides 5 and 6: crawlers limit how fast they request pages; fetching too fast can overload a website.

Question 79 — Bloom’s Level: Level 5: Evaluate
A team plans to revisit every page every hour. Judge this plan.
A. Ideal: all of the pages on the web change at about the same rate as each other do
B. Wasteful: news may change hourly, but an old article may never change
C. Ideal: pages must be revisited before they can be ranked and shown in the results
D. Wasteful: because the pages of the web are never changed by their authors at all
Answer: B. Wasteful: news may change hourly, but an old article may never change
Explanation: Slide 6: “How often to come back?” — news changes hourly; an old article may never change.

Question 80 — Bloom’s Level: Level 5: Evaluate
A team wants its crawler to fetch blocked, duplicate and low-value pages as well, to be thorough. Judge this plan.
A. Sound: every page that exists on the web must be fetched by the crawler, whatever it is
B. Sound: duplicate pages are going to improve the ranking of a site in the results list
C. Wasteful: such pages waste effort, so the crawler should decide which to ignore
D. Wasteful: because crawlers are never allowed to ignore any of the pages that they find
Answer: C. Wasteful: such pages waste effort, so the crawler should decide which to ignore
Explanation: Slide 6: “Which pages to ignore?” — blocked, duplicate or low-value pages waste effort.

Question 81 — Bloom’s Level: Level 5: Evaluate
A system does not normalize case, so “Running” and “running” are separate entries. Evaluate the effect.
A. It improves matching, since every variant of a word is kept as a separate entry
B. It has no effect at all, because the queries of users are not processed in any way
C. It improves ranking, because the rare words then get more weight in the score of pages
D. It weakens matching, since the same word becomes two different terms
Answer: D. It weakens matching, since the same word becomes two different terms
Explanation: Slide 7 (“Normalize”): lowercase and unify variants so “Running” and “running” match.

Question 82 — Bloom’s Level: Level 5: Evaluate
A student claims that a postings list can record only which pages contain a term, never counts or positions. Judge this claim.
A. Correct: counts and positions are stored only in the pages themselves
B. Correct: a postings list stores one page per term, with no other detail
C. Incorrect: a postings list stores only the positions and never the pages
D. Incorrect: a postings list can also store counts and positions
Answer: D. Incorrect: a postings list can also store counts and positions
Explanation: Slide 9 (“Postings”): the list of pages for a term is its postings list; it can also store counts and positions.

Question 83 — Bloom’s Level: Level 5: Evaluate
A designer proposes rebuilding the inverted index from scratch for every query. Judge this proposal.
A. Good: this keeps the results fresh for every one of the queries that people type in
B. Good: an index cannot be reused from one query to the next query that is typed in
C. Poor: the index is built offline once per page, so queries stay fast lookups
D. Poor: because an index stores only the queries of the users and not the pages at all
Answer: C. Poor: the index is built offline once per page, so queries stay fast lookups
Explanation: Slide 9 (“Built offline”): the work is done once per page, so each query is just a fast lookup.

Question 84 — Bloom’s Level: Level 5: Evaluate
For the query “cheap cairo”, a student concludes that Page 2 is a poor page. Judge this conclusion.
A. Supported: any page left out of the results is poor
B. Supported: Page 2 contains no mention of Cairo
C. Unsupported: Page 2 was left out only because it lacks the word “cheap”
D. Unsupported: Page 2 was left out by the index, not the query
Answer: C. Unsupported: Page 2 was left out only because it lacks the word “cheap”
Explanation: Slide 11: Page 2 mentions Cairo but not “cheap”, so it is excluded here; real engines also score pages that match only some terms.

Question 85 — Bloom’s Level: Level 5: Evaluate
A manager says that ranking does not matter because the engine finds all the matching pages. Judge this claim.
A. Mistaken: a popular query matches millions of pages and most people stay on page one
B. Correct: all of the matching pages are read by the users who type the query in
C. Correct: ranking affects only the number of matches that are found for a query
D. Mistaken: because the ranking of the matching pages is done by the user and not by the engine
Answer: A. Mistaken: a popular query matches millions of pages and most people stay on page one
Explanation: Slide 12: order matters more than the count; ranking quality is what users experience as search quality.

Question 86 — Bloom’s Level: Level 5: Evaluate
A team ranks pages only by whether the query words appear. Evaluate this design.
A. Adequate: term match is the only signal that is listed in the slides for ranking the pages
B. Inadequate: the slides list other signals too, such as rarity, links, freshness, context and quality
C. Adequate: the other signals are used only for crawling pages, not for ranking the pages
D. Inadequate: because the words of the query never appear on the pages that engines index
Answer: B. Inadequate: the slides list other signals too, such as rarity, links, freshness, context and quality
Explanation: Slide 13 lists six signals that influence ranking.

Question 87 — Bloom’s Level: Level 5: Evaluate
A designer says freshness should be the strongest signal for every query. Judge this claim.
A. Correct: all of the information on the web goes out of date after a short time
B. Correct: freshness is the only signal that users ever notice in a list of results
C. Overstated: freshness matters for news but not for a timeless recipe
D. Overstated: because freshness is never used as a signal by the engines that rank pages
Answer: C. Overstated: freshness matters for news but not for a timeless recipe
Explanation: Slide 13: freshness — news versus a timeless recipe.

Question 88 — Bloom’s Level: Level 5: Evaluate
An engine treats every link as an equal vote. Judge this approach.
A. Weak: a link from a respected page counts for more than one from an unknown page
B. Strong: equal votes make sure that there is no bias towards any particular page
C. Strong: respected pages never put links on them that point to other pages of the web
D. Weak: because links cannot be counted by any engine that is able to crawl the web
Answer: A. Weak: a link from a respected page counts for more than one from an unknown page
Explanation: Slide 14 (“Not all votes equal”).

Question 89 — Bloom’s Level: Level 5: Evaluate
A page-ranking proposal relies on the number of links alone. Judge the proposal.
A. Safe: the links of a page cannot be influenced in any way by the authors of the pages
B. Safe: links are the only signal that is reliable enough to be used on its own for ranking
C. Risky: because crawlers are not able to count the links that point to the pages they find
D. Risky: links can be bought or faked, so they must be combined with other signals
Answer: D. Risky: links can be bought or faked, so they must be combined with other signals
Explanation: Slide 14 (“Limits”): links can be bought or faked, so they are combined with many other signals.

Question 90 — Bloom’s Level: Level 5: Evaluate
For the first page of results, which measure should a designer give most weight, and why?
A. Recall, because it matters most on the first page
B. Precision, because it matters most on the first page
C. Recall, because users read every page
D. Neither, because the first page is not important
Answer: B. Precision, because it matters most on the first page
Explanation: Slide 15: precision matters most on the first page; recall matters for thorough research.

Question 91 — Bloom’s Level: Level 5: Evaluate
A user says, “If I narrow my search enough I get both higher recall and higher precision.” Judge this statement.
A. Correct: narrowing a search improves both of the measures at the very same time
B. Correct: only the broad searches have a trade-off between precision and recall
C. Incorrect: there is a trade-off, since narrow searches raise precision but lower recall
D. Incorrect: because narrow searches improve recall only and leave precision unchanged
Answer: C. Incorrect: there is a trade-off, since narrow searches raise precision but lower recall
Explanation: Slide 15 callout: there is a trade-off; broad searches raise recall but lower precision, and narrow searches do the opposite.

Question 92 — Bloom’s Level: Level 5: Evaluate
A user decides that the first query must be perfect and refuses to revise it after seeing results. Judge this approach.
A. Wise: revising a query always lowers the quality of the results that are returned
B. Wise: the engine adjusts the query automatically, so users never have to change it
C. Unwise: the first query is a draft, so read the results and use them to adjust it
D. Unwise: because the results of the first query are never read by the user of the engine
Answer: C. Unwise: the first query is a draft, so read the results and use them to adjust it
Explanation: Slide 16 (“Expect to iterate”): the first query is a draft; read the results and adjust.

Question 93 — Bloom’s Level: Level 5: Evaluate
A user says, “The site: operator works the same in every search engine.” Judge this statement.
A. Supported: all engines use identical operators
B. Not supported: support and exact syntax vary by search engine
C. Supported: the slide gives one syntax for all engines
D. Not supported: because site: is not an operator
Answer: B. Not supported: support and exact syntax vary by search engine
Explanation: Slide 18 note: support and exact syntax vary by search engine, so check the engine’s help page.

Question 94 — Bloom’s Level: Level 5: Evaluate
A search returns almost nothing, so the user adds three more specific words. Judge this move.
A. Unhelpful: the slide suggests removing a term, using a synonym or a more general phrase
B. Helpful: more specific words always give back more results for the user to look at
C. Helpful: the slide suggests adding more words whenever there are few results shown
D. Unhelpful: because the specific words of a query are always ignored by the search engines
Answer: A. Unhelpful: the slide suggests removing a term, using a synonym or a more general phrase
Explanation: Slide 19: too few results? remove a term, use a synonym or try a more general phrase.

Question 95 — Bloom’s Level: Level 5: Evaluate
A student needs recent scholarly sources. Which choice from the filters slide is best justified?
A. Use the region filter only
B. Switch to the video type and use a natural-language question
C. Switch to the academic type and limit the time period
D. Use the news type with no time limit
Answer: C. Switch to the academic type and limit the time period
Explanation: Slide 20: type lets users switch between web, images, news, video or academic sources; time limits results when freshness matters.

Question 96 — Bloom’s Level: Level 5: Evaluate
A student claims that a full natural-language question always beats concise key terms. Judge this claim.
A. Correct: concise key terms are never reliable in any of the search engines in use
B. Correct: the engines of today read only full sentences and ignore the keywords of queries
C. Overstated: questions work in many engines, but concise key terms remain reliable
D. Overstated: because natural-language questions never work in any of the search engines
Answer: C. Overstated: questions work in many engines, but concise key terms remain reliable
Explanation: Slide 20 (“Questions”): natural-language questions work in many engines, but concise key terms are still the more reliable approach.

Question 97 — Bloom’s Level: Level 5: Evaluate
A user believes that the first result must be true because it is ranked first. Judge this belief.
A. Wrong: a high position means the engine predicts relevance, not a correct claim
B. Right: the engine checks and verifies every claim before it ranks the page at the top
C. Right: only the pages that tell the truth can ever be added to the index of an engine
D. Wrong: because the first result in the list is always a sponsored one, never a real one
Answer: A. Wrong: a high position means the engine predicts relevance, not a correct claim
Explanation: Slide 21 (“Rank is not truth”).

Question 98 — Bloom’s Level: Level 5: Evaluate
A student treats sponsored results as neutral information. Judge this approach.
A. Correct: sponsored results are ranked by the link authority of the pages that pay
B. Correct: payment makes a result more reliable than the results that are not paid for
C. Careless: because sponsored results cannot be clicked by the people who look at them
D. Careless: sponsored results are paid placements, so check the purpose of the page
Answer: D. Careless: sponsored results are paid placements, so check the purpose of the page
Explanation: Slide 21 (“Purpose”): sponsored results are paid placements.

Question 99 — Bloom’s Level: Level 5: Evaluate
A user skips checking the date of a result, assuming dates never matter. Evaluate this practice.
A. Safe: dates matter only for the sponsored results that appear on the page of results
B. Risky: the slides advise checking whether the information is current enough
C. Safe: old pages and new pages are equally reliable for every purpose a user may have
D. Risky: because dates are never shown by any search engine next to the results it gives
Answer: B. Risky: the slides advise checking whether the information is current enough
Explanation: Slide 21 (“Date”): is the information current enough for your purpose?

Question 100 — Bloom’s Level: Level 5: Evaluate
Which conclusion best matches the closing message of the deck about finding good results?
A. The first result is always the best one, so it needs no checking by the person who searches
B. Operators and filters are unnecessary whenever the query that is typed in is a long one
C. Engines remove all spam completely, so users do not need to judge the sources they find
D. Search finds candidates; better results come from specific words, operators, filters and iterating, and judging trust is yours
Answer: D. Search finds candidates; better results come from specific words, operators, filters and iterating, and judging trust is yours
Explanation: Slides 21–22: search finds candidates, deciding which to trust is your job; better results come from specific words, operators, filters and iterating on your query.

