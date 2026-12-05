const fs = require("fs");
const D = require("docx");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, AlignmentType, HeadingLevel, Footer, PageNumber, LevelFormat } = D;
const FONT = "Calibri", INK = "1F2937", BLUE = "1B4B8A", LIGHT = "EAF1FB", ACC = "F5A623";
const W = [1900, 3600, 3106, 1300];
const bd = { style: BorderStyle.SINGLE, size: 4, color: "C9D8EE" };
const borders = { top: bd, bottom: bd, left: bd, right: bd };
const t = (text, o = {}) => new TextRun({ text, font: FONT, size: 20, color: INK, ...o });
const p = (text, o = {}) => new Paragraph({ spacing: { after: 100, line: 276 }, ...o, children: Array.isArray(text) ? text : [t(text)] });
const h1 = (s) => new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 320, after: 120 }, keepNext: true, children: [t(s, { size: 30, bold: true, color: BLUE })] });
const h2 = (s) => new Paragraph({ heading: HeadingLevel.HEADING_2, spacing: { before: 260, after: 100 }, keepNext: true, children: [t(s, { size: 24, bold: true, color: BLUE })] });
const bullet = (s) => new Paragraph({ numbering: { reference: "b", level: 0 }, spacing: { after: 60 }, children: Array.isArray(s) ? s : [t(s)] });
const cell = (txt, w, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders, margins: { top: 70, bottom: 70, left: 100, right: 100 },
  shading: o.fill ? { type: ShadingType.CLEAR, fill: o.fill, color: "auto" } : undefined,
  children: (Array.isArray(txt) ? txt : [txt]).map((x) => new Paragraph({ spacing: { after: 40 }, children: [t(x, { size: 18, bold: o.bold, color: o.color || INK })] })) });
const table = (cols, rows, widths = W) => new Table({ width: { size: widths.reduce((a, b) => a + b), type: WidthType.DXA }, columnWidths: widths, rows: [
  new TableRow({ tableHeader: true, children: cols.map((c, i) => cell(c, widths[i], { fill: BLUE, bold: true, color: "FFFFFF" })) }),
  ...rows.map((r, ri) => new TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, widths[i], { fill: ri % 2 ? undefined : LIGHT, bold: i === 0 })) }))] });

const proj = (topic, intro, rows) => [h2(topic), p(intro, { }), table(["Project", "What students do", "Deliverables, tools and data", "Level"], rows), p("")];

const kids = [
  new Paragraph({ spacing: { after: 60 }, children: [t("Search Engine Optimization (BIS3113)", { size: 40, bold: true, color: BLUE })] }),
  new Paragraph({ spacing: { after: 200 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: ACC, space: 4 } }, children: [t("Student project suggestions, 3rd year, based on the Course Description Form", { size: 24, color: "4B5563" })] }),

  h1("1. How to use this list"),
  p("The course covers information retrieval (IR) from modeling and indexing to searching the web. Projects are worth 20% of the grade, the final lectures are devoted to writing a technical report (week 13) and a project presentation (week 14), and outcome 4.3 asks students to work as a team. The suggestions below are arranged by course topic so each one reinforces a lecture and its lab."),
  bullet([t("Team size: ", { bold: true }), t("3 to 4 students. Each project lists a level; Basic suits a first build, Advanced needs more programming time.")]),
  bullet([t("Tools: ", { bold: true }), t("free tools only: Python (with Jupyter), SQLite, HTML/JavaScript, and public text collections such as 20 Newsgroups (available in scikit-learn), Reuters-21578 or the Cranfield collection. Students may also build a small corpus from their own course material.")]),
  bullet([t("Every project must include: ", { bold: true }), t("a working demo or analysis, an evaluation (even a small one), a technical report and a short presentation.")]),
  bullet([t("Ethics: ", { bold: true }), t("crawling and SEO work must respect robots.txt, site terms and privacy. Black-hat techniques (keyword stuffing, link farms, cloaking) may be studied and demonstrated only on a student-owned test site, never on a real one.")]),

  h1("2. Suggestions by course topic"),
  ...proj("Introduction to IR (Lecture 1)", "Goal: see why retrieval differs from database querying, and how information needs become queries.", [
    ["Database vs. IR search", "Load 300 to 500 short documents into SQLite. Answer the same 15 questions with SQL LIKE queries and with a ranked keyword search. Compare completeness, ordering and failures.", ["Side-by-side demo, comparison table, 1-page findings", "Python, SQLite"], "Basic"],
    ["Information needs study", "Collect 25 real information needs from classmates, record the queries they type, then judge result relevance on a 0 to 2 scale. Analyze where queries fail to express the need.", ["Needs and queries log, relevance judgments, report section on vocabulary mismatch", "Any search engine, spreadsheet"], "Basic"] ]),
  ...proj("Modeling of IR systems (Lectures 2-3)", "Goal: implement and compare the classic retrieval models.", [
    ["Three models from scratch", "Implement Boolean, vector space (TF-IDF with cosine) and BM25 on one collection. Evaluate with precision@10, recall and MAP using relevance judgments.", ["Code, evaluation table and charts, discussion of why one model wins", "Python, 20 Newsgroups or Cranfield"], "Intermediate"],
    ["Relevance feedback with Rocchio", "Add a \"mark as relevant\" step to the vector model and show how results change after one and two feedback rounds.", ["Interactive notebook or small web page, before and after metrics", "Python, Flask or Jupyter widgets"], "Intermediate"],
    ["Probabilistic model deep dive", "Implement the binary independence model or BM25 parameter study (vary k1 and b) and report how tuning changes effectiveness.", ["Parameter sweep results, recommended settings", "Python"], "Advanced"] ]),
  ...proj("Query languages (Lecture 4)", "Goal: apply query search languages (outcome 2.5) and understand what a query processor does.", [
    ["Mini query-language parser", "Build a parser for AND, OR, NOT, parentheses, phrase queries and field queries (for example title:cairo). Execute queries against a small index.", ["Grammar description, parser, 20 test queries with expected results", "Python (recursive descent) "], "Intermediate"],
    ["Query suggestion and spell correction", "Use a query log (self-collected or synthetic) and edit distance to propose corrections and completions. Measure how often the suggestion is accepted in a mock test.", ["Prototype with a search box, accuracy table", "Python, JavaScript"], "Intermediate"] ]),
  ...proj("Text and multimedia languages and properties (Lecture 5)", "Goal: see how language and media properties affect retrieval.", [
    ["Arabic text preprocessing study", "Build a pipeline for Arabic: normalization (diacritics, alef and ya variants), stop words and light stemming. Compare retrieval quality with and without each step on an Arabic corpus.", ["Pipeline code, ablation table (one step removed at a time), report", "Python, a news corpus, an Arabic light stemmer library"], "Intermediate"],
    ["Image retrieval by colour", "Represent images by colour histograms and retrieve the most similar images for a query image. Measure precision@5 on a labelled set of about 100 images.", ["Demo page, results gallery, evaluation table", "Python, Pillow, NumPy"], "Intermediate"] ]),
  ...proj("Information theory (Lectures 6-7)", "Goal: connect statistics of text to practical IR decisions.", [
    ["Zipf and Heaps laws explorer", "Measure word frequency and vocabulary growth on three corpora and test whether Zipf's and Heaps' laws hold. Explain what they imply for index size and stop-word choice.", ["Plots, fitted parameters, short report", "Python, matplotlib"], "Basic"],
    ["Compression of postings lists", "Compare raw storage, gap encoding and variable-byte or Huffman coding on a real index. Report size savings and lookup speed.", ["Size and speed table, explanation using entropy", "Python"], "Intermediate"],
    ["Keyword extraction", "Extract document keywords with TF-IDF and with an information-theoretic score (for example mutual information) and compare them with human-chosen keywords.", ["Comparison table on 30 documents", "Python"], "Intermediate"] ]),
  ...proj("Indexing and searching (Lecture 8)", "Goal: build the core data structure behind every search engine.", [
    ["Inverted index engine", "Build an index with term frequencies and positions, support phrase search, and report build time and index size as the collection grows.", ["Index code, benchmark chart, 15 test queries", "Python, 10,000+ documents"], "Intermediate"],
    ["Autocomplete with a trie", "Implement a prefix tree for query autocomplete with ranking by frequency, and compare its speed with a sorted list.", ["Demo, timing comparison, discussion of sorting algorithms (outcome 3.4)", "Python or JavaScript"], "Basic"],
    ["Incremental indexing", "Design how new documents are added without rebuilding everything (for example a small in-memory index merged periodically) and test it.", ["Design diagram, working prototype, merge cost measurements", "Python"], "Advanced"] ]),
  ...proj("Parallel and distributed IR (Lecture 9)", "Goal: understand how search scales beyond one machine.", [
    ["Sharded search simulation", "Split the index into N shards served by separate processes, send a query to all, merge results, and measure speed-up for N = 1, 2, 4.", ["Architecture diagram, speed-up chart, discussion of load balancing and failures", "Python multiprocessing"], "Advanced"],
    ["MapReduce-style index building", "Build an inverted index with map and reduce steps over a corpus split across workers, and compare with a single process.", ["Code, timing table", "Python"], "Advanced"] ]),
  ...proj("Visualization and user interface (Lectures 10-11)", "Goal: design interfaces that make retrieval simpler and more efficient (outcome 1.6).", [
    ["Search UI A/B usability test", "Design two result-page prototypes (for example list with snippets versus grouped results). Run both with at least 10 users on set tasks and compare time and success rate.", ["Two prototypes, task script, results with simple statistics", "HTML, CSS, JavaScript"], "Intermediate"],
    ["Faceted search", "Build a faceted browser (filters by category, year, price) over a product or article catalogue and test it against plain keyword search.", ["Working page, user feedback summary", "JavaScript, JSON data"], "Intermediate"],
    ["Result visualization", "Show results as clusters, a timeline or a keyword map, and evaluate whether users find answers faster.", ["Visual prototype, small user study", "JavaScript, D3 or Chart.js"], "Advanced"] ]),
  ...proj("Searching the web and SEO (Lecture 12 and Web Searching lab)", "Goal: the heart of the course. Students learn how pages are found and ranked, and how to improve a page's visibility legitimately.", [
    ["On-page SEO audit and fix", "Audit a real, permitted site (a club, a small business or a student-owned site): titles, headings, meta descriptions, content, internal links, mobile friendliness and speed. Fix the issues on a test copy and measure the change.", ["Audit checklist, before and after scores, prioritized recommendations", "Lighthouse in Chrome, free SEO crawlers, Google Search Console if the site owner allows"], "Basic"],
    ["Keyword research and content plan", "Pick a niche, research keywords (volume, difficulty, intent), group them into topics and write a content plan with 10 page outlines.", ["Keyword spreadsheet, content calendar, justification of choices", "Free keyword tools, spreadsheets"], "Basic"],
    ["SEO experiment on a test site", "Build a small site with two versions of a page that target the same keyword in different ways. Track rankings and visits over several weeks.", ["Experiment design, tracking log, conclusions with caveats about small samples", "Free hosting, Search Console, analytics"], "Intermediate"],
    ["Mini web crawler and search engine", "Crawl one permitted site (with robots.txt and a polite delay), index the pages and add a search page that ranks results.", ["Crawler, index, search page, crawl statistics", "Python, requests, BeautifulSoup"], "Intermediate"],
    ["PageRank from scratch", "Implement PageRank on a link graph collected from a small site and show how adding or removing links changes scores.", ["Code, ranked table, sensitivity experiments", "Python, NetworkX optional"], "Intermediate"],
    ["Compare web search engines", "Run 25 queries on three engines. Judge the top 10 results and compare precision@10 and result diversity (outcome 2.3), then suggest improvements (outcome 2.4).", ["Judgment sheet, comparison charts, recommendations", "Any three engines, spreadsheet"], "Basic"] ]),
  ...proj("Personalization, systems and trends (outcomes 3.2, 4.1, 4.2)", "Goal: tailor results to users, and report on where the field is going.", [
    ["Personalized re-ranking", "Build simple user profiles from past clicks or chosen interests and re-rank a base result list for each user. Show cases where personalization helps and where it hurts.", ["Prototype, per-user result comparison, privacy discussion", "Python"], "Intermediate"],
    ["Trends report: keyword vs. semantic search", "Write a researched report on neural and semantic retrieval, and conversational search, compared with classic keyword retrieval. Include a small experiment, for example comparing results for 10 queries.", ["Technical report, demo, annotated bibliography", "Public embedding models or web tools"], "Basic"] ]),
  ...proj("Database design for retrieval systems (outcomes 4.3 to 4.5)", "Goal: apply conceptual and logical database design to an IR system.", [
    ["Schema for a search system", "Design an ER diagram and relational schema for documents, terms, postings, users and query logs. Implement it in SQLite, load sample data and write queries for common reports.", ["ER diagram, SQL scripts, normalization notes, 10 sample queries", "SQLite, draw.io or similar"], "Basic"] ]),

  h1("3. Capstone option: a campus search engine"),
  p("Strong teams of four can combine several topics in one integrated project. Each member owns a part, and all parts appear in the report."),
  table(["Component", "Owner", "Covers"], [
    ["Crawl or ingest the university's public pages or course notes", "Member 1", "Searching the web, text properties"],
    ["Text processing and inverted index", "Member 2", "Indexing, compression, Arabic and English text"],
    ["Ranking with TF-IDF or BM25, plus a link or freshness signal", "Member 3", "Modeling, web ranking"],
    ["Search page, evaluation set and SEO audit of the search page", "Member 4", "Interface, evaluation, SEO"] ], [4900, 1500, 3506]),
  p(""),

  h1("4. Suggested timeline"),
  table(["Week", "Milestone"], [
    ["3", "Teams formed, topic chosen, one-page proposal (problem, data, tools, who does what)"],
    ["6", "Design review: architecture or study design, data collected, evaluation plan"],
    ["7", "First written assessment (project not assessed here, but use it to check progress)"],
    ["10", "Working prototype or first results; instructor feedback"],
    ["12", "Evaluation complete; draft results"],
    ["13", "Technical report due (aligned with the technical-report lecture and lab)"],
    ["14", "Project presentation and live demo"] ], [1200, 8706]),
  p(""),

  h1("5. Suggested marking scheme (20 marks)"),
  table(["Criterion", "Marks", "What earns full marks"], [
    ["Technical quality", "6", "Works as described, correct use of IR concepts, clean and documented code or a sound study design"],
    ["Evaluation", "4", "Clear metric or user test, a baseline for comparison, honest discussion of limits"],
    ["Technical report", "4", "Clear structure, figures and tables, references, reproducible steps"],
    ["Presentation and demo", "3", "Concise talk, live or recorded demo, handles questions"],
    ["Teamwork", "3", "Fair division of work shown by a contribution log and a peer-evaluation form"] ], [2800, 900, 6206]),
  p(""),

  h1("6. Note on the course description"),
  p("Some listed learning outcomes appear to come from other courses: 3.3 (tail recursion and accumulators), 3.4 (sorting algorithms) and 4.3 to 4.5 (database design). I included the autocomplete project for sorting and the schema project for database design so those outcomes are not left untouched. If these outcomes are not intended for this course, those two projects can be dropped.")
];

const doc = new Document({
  numbering: { config: [{ reference: "b", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  styles: { default: { document: { run: { font: FONT, size: 20 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 1000, left: 1000, right: 1000 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t("BIS3113 Search Engine Optimization  |  Student project suggestions  |  Page ", { size: 16, color: "6B7280" }), new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: "6B7280" })] })] }) },
    children: kids }]
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("SEO_Student_Project_Suggestions.docx", b); console.log("ok"); });
