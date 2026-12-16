module.exports = {
  n: 1, file: "Searching_the_Web.pptx", short: "Searching the Web",
  slides: [
    ["title", { title: "Searching the Web", subtitle: "How search engines find, organize and rank information, and how you can get better results", meta: "Information Retrieval  |  General audience" }],
    ["objectives", { items: [
      "Describe the main stages of web search: crawling, indexing, ranking and presenting",
      "Explain how an inverted index lets a search engine answer queries in milliseconds",
      "Name the signals that decide which results appear first",
      "Refine queries with operators, better wording and filters to find relevant results" ] }],
    ["bullets", { title: "Why searching the web is hard", items: [
      ["Enormous.", "Billions of pages, far too many to scan one by one for each query."],
      ["Messy.", "Pages vary in language, format, quality and structure; there is no common schema."],
      ["Changing.", "Pages appear, change and disappear constantly, so yesterday's copy may be stale."],
      ["Adversarial.", "Some authors try to game rankings with spam, so the engine must judge trust."],
      ["Ambiguous.", "Queries are short. The word \"jaguar\" could mean an animal, a car or software."] ],
      why: "A search engine must answer a vague question, over a huge and unreliable collection, in a fraction of a second.", whyHead: "The challenge", whyH: 2.8 }],
    ["steps", { title: "How web search works: the big picture", items: [
      ["Crawl", "Programs follow links to discover and download pages."],
      ["Index", "Page text is analyzed and stored in a structure built for fast lookup."],
      ["Rank", "When you search, matching pages are scored and sorted."],
      ["Present", "Results appear with titles, snippets and useful extras." ] ],
      footHead: "Two timelines", foot: "Crawling and indexing happen continuously in the background. Ranking and presenting happen live, each time someone types a query." }],

    ["bullets", { title: "Step 1: Crawling the web", items: [
      ["Start with seeds.", "The crawler begins with known pages and downloads them."],
      ["Follow links.", "Every link found on a page is a new address to visit, so discovery spreads outward."],
      ["Be polite.", "Crawlers respect site rules such as robots.txt and limit how fast they request pages."],
      ["Stay fresh.", "Pages that change often are revisited more often than static ones."],
      ["Skip duplicates.", "Near-identical copies of a page are detected so they do not crowd the results."] ],
      why: "A page that no other page links to, and that nobody submits, may never be found.", whyHead: "Good to know" }],
    ["table", { title: "Decisions a crawler must make", cols: ["Question", "Why it matters"], colW: [5.0, 7.13], rowH: 0.7, rows: [
      ["Which pages to visit first?", "Resources are limited, so important pages should be fetched early."],
      ["How often to come back?", "News changes hourly; an old article may never change."],
      ["How fast to fetch?", "Too fast can overload a website; too slow leaves the index outdated."],
      ["Which pages to ignore?", "Blocked, duplicate or low-value pages waste effort."] ] }],
    ["bullets", { title: "Step 2: Turning pages into searchable text", items: [
      ["Parse.", "Strip the page markup and extract the readable text, title and links."],
      ["Tokenize.", "Split the text into individual words, called tokens."],
      ["Normalize.", "Lowercase everything and unify variants so \"Running\" and \"running\" match."],
      ["Remove filler.", "Very common words such as \"the\" or \"and\" carry little meaning and may be dropped."],
      ["Stem.", "Reduce words to a root form, so \"dogs\" matches \"dog\"."] ],
      why: "The same processing is applied to your query, so the words you type and the words in the index speak the same language.", whyHead: "Why it matters", whyH: 3.0 }],
    ["table", { title: "Text processing by example", cols: ["Stage", "Result"], colW: [4.0, 8.13], rowH: 0.6, rows: [
      ["Original text", "The Running Dogs are barking!"],
      ["After tokenizing", "The | Running | Dogs | are | barking"],
      ["After lowercasing", "the | running | dogs | are | barking"],
      ["After removing filler words", "running | dogs | barking"],
      ["After stemming", "run | dog | bark"] ],
      note: "A query for \"dog barks\" also becomes dog | bark, so it matches this page even though the exact words differ.", noteHead: "Payoff", noteH: 1.1 }],

    ["bullets", { title: "Step 3: The inverted index", items: [
      ["The idea.", "Like the index at the back of a book: for each term, list the pages that contain it."],
      ["Terms to pages.", "Instead of asking \"what words are in this page?\", we store \"which pages contain this word?\"."],
      ["Postings.", "The list of pages for a term is its postings list; it can also store counts and positions."],
      ["Built offline.", "The work is done once per page, so each query is just a fast lookup."] ],
      why: "Scanning every page for every query would take far too long. Looking up a term in an index takes a tiny fraction of that time.", whyHead: "Why not scan?", whyH: 3.0 }],
    ["table", { title: "A tiny inverted index", cols: ["Term", "Pages containing it"], colW: [3.6, 8.53], rowH: 0.55, rows: [
      ["cairo", "Page 1, Page 2, Page 3"],
      ["cheap", "Page 1, Page 3"],
      ["flights", "Page 1"],
      ["guide", "Page 2"],
      ["hotels", "Page 3"],
      ["travel", "Page 2"] ],
      note: "Page 1: \"cheap flights to Cairo\"   Page 2: \"Cairo travel guide\"   Page 3: \"cheap hotels in Cairo\"", noteHead: "The three pages behind this index", noteH: 1.2 }],
    ["steps", { title: "Answering a query: \"cheap cairo\"", items: [
      ["Process", "Apply the same cleaning to the query: cheap | cairo."],
      ["Look up", "cheap → Pages 1, 3.  cairo → Pages 1, 2, 3."],
      ["Combine", "Keep pages in both lists: Pages 1 and 3."],
      ["Score", "Order the candidates by how well they match." ] ],
      footHead: "Result", foot: "Page 2 mentions Cairo but not \"cheap\", so it is excluded here. Real engines also use scoring to rank pages that match only some terms." }],

    ["section_placeholder"],
  ].filter((x) => x[0] !== "section_placeholder").concat([
    ["bullets", { title: "Step 4: Ranking the results", items: [
      ["Many matches.", "A popular query can match millions of pages; order matters more than the count."],
      ["Scoring.", "Each candidate page gets a score that combines many signals."],
      ["Sorting.", "Pages are sorted by score, and the top results are shown first."],
      ["Learning.", "Modern engines learn from large amounts of data how signals should be weighted."] ],
      why: "Most people never look past the first page of results, so ranking quality is what users experience as search quality.", whyHead: "Why ranking matters", whyH: 3.0 }],
    ["table", { title: "Signals that influence ranking", cols: ["Signal", "Question it answers", "Example"], colW: [2.9, 4.8, 4.43], rowH: 0.7, fs: 15, rows: [
      ["Term match", "Do the query words appear, and where?", "Words in the title count for more than in a footer"],
      ["Term rarity", "How distinctive are the matched words?", "\"quantum\" says more than \"the\""],
      ["Link authority", "Do trusted pages link here?", "A page cited by many reputable sites"],
      ["Freshness", "Is the information recent enough?", "News versus a timeless recipe"],
      ["Context", "Where and who is asking?", "\"pharmacy\" shows nearby results"],
      ["Quality", "Is the page useful and trustworthy?", "Original content over thin copies"] ] }],
    ["bullets", { title: "Links as votes of confidence", items: [
      ["Core idea.", "A link from one page to another works like a recommendation."],
      ["Not all votes equal.", "A link from a respected page counts for more than a link from an unknown one."],
      ["Recursive.", "A page is important if important pages link to it. This idea is behind PageRank."],
      ["Limits.", "Links can be bought or faked, so link signals are combined with many others."] ],
      why: "Text matching alone cannot tell a reliable page from a careless one. Links add a measure of authority.", whyHead: "Why use links?", whyH: 2.8 }],
    ["compare", { title: "Measuring result quality", h: 3.5, cols: [
      { head: "Precision", items: ["Of the results shown, how many are relevant?", "High precision: few useless results", "Matters most on the first page"] },
      { head: "Recall", items: ["Of all relevant pages, how many were found?", "High recall: little is missed", "Matters for thorough research"] } ],
      note: "There is a trade-off. Broad searches raise recall but lower precision; narrow searches do the opposite.", noteHead: "Trade-off" }],

    ["bullets", { title: "Refining your search: start with the need", items: [
      ["Know what you want.", "Decide whether you need a fact, a guide, a product, a person or a document."],
      ["Choose key words.", "Use the words an expert page would contain, not a full chatty sentence."],
      ["Be specific.", "Add a topic, place, year or type of content to cut ambiguity."],
      ["Expect to iterate.", "The first query is a draft. Read the results and adjust."] ],
      why: "Your query is a short summary of what you really need. The clearer the summary, the better the match.", whyHead: "Remember", whyH: 2.8 }],
    ["table", { title: "From weak to strong queries", cols: ["Weak query", "Stronger query", "What improved"], colW: [3.6, 5.1, 3.43], rowH: 0.75, fs: 15, rows: [
      ["jaguar", "jaguar top speed km/h animal", "Meaning and goal are clear"],
      ["python", "python list sorting tutorial", "Topic narrowed to the task"],
      ["flights", "flights Cairo to Dubai December", "Route and date added"],
      ["how do I make my computer faster please", "speed up slow laptop startup", "Filler removed, key terms kept"] ] }],
    ["table", { title: "Search operators", cols: ["Operator", "What it does", "Example"], colW: [2.6, 5.0, 4.53], rowH: 0.6, fs: 15, rows: [
      ["\" \" (quotes)", "Match an exact phrase", "\"information retrieval\""],
      ["- (minus)", "Exclude a word", "jaguar speed -car"],
      ["OR", "Accept either term", "laptop OR notebook"],
      ["site:", "Search within one website", "site:wikipedia.org inverted index"],
      ["filetype:", "Find a document format", "filetype:pdf search engine report"],
      ["intitle:", "Require a word in the page title", "intitle:crawler guide"],
      ],
      note: "Support and exact syntax vary by search engine, so check the engine's help page.", noteHead: "Note", noteH: 0.75 }],
    ["steps", { title: "A refinement workflow", items: [
      ["Start", "Run a clear, short query with the key terms."],
      ["Scan", "Read titles, snippets and sources. Note useful words."],
      ["Adjust", "Add specific terms, remove noise, or use operators."],
      ["Filter", "Narrow by date, type or region, then repeat if needed."] ],
      footHead: "Too many results?", foot: "Add specifics or exclude words. Too few results? Remove a term, use a synonym or try a more general phrase." }],
    ["bullets", { title: "Filters and specialized search", items: [
      ["Time.", "Limit to the past day, month or year when freshness matters."],
      ["Type.", "Switch between web, images, news, video or academic sources."],
      ["Region and language.", "Narrow to a country or language for local relevance."],
      ["Advanced search.", "Many engines offer a form for exact phrases, excluded words and domains."],
      ["Questions.", "Natural-language questions work in many engines, but concise key terms are still reliable."] ],
      why: "Filters add conditions to your query without changing its words.", whyHead: "Think of filters as", whyH: 2.3 }],
    ["bullets", { title: "Judging the results you find", items: [
      ["Source.", "Who published it, and are they an authority on the subject?"],
      ["Date.", "Is the information current enough for your purpose?"],
      ["Evidence.", "Does it cite sources, and do other reliable pages agree?"],
      ["Purpose.", "Is it informing, selling or persuading? Sponsored results are paid placements."],
      ["Rank is not truth.", "A high position means the engine predicts relevance, not that the claim is correct."] ],
      why: "Search finds candidates. Deciding which to trust is your job.", whyHead: "Final check", whyH: 2.3 }],
    ["takeaways", { items: [
      "Web search runs in four stages: crawl, index, rank and present.",
      "Pages are cleaned into terms, and an inverted index maps each term to the pages containing it.",
      "Ranking combines signals such as term match, link authority, freshness and context.",
      "Precision and recall measure quality; broad and narrow searches trade one for the other.",
      "Better results come from specific words, operators, filters and iterating on your query." ],
      next: "Retrieval models: how scoring functions turn a query and a page into a number.", check: "Using the tiny index, which pages match the query \"travel cairo\"?" }]
  ])
};
