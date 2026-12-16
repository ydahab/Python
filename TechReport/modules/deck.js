module.exports = {
  n: 1, file: "Writing_a_Technical_Report.pptx", short: "Technical Report",
  slides: [
    ["title", { title: "Writing a Technical Report", subtitle: "From planning to a polished, credible final draft", meta: "Clear structure  |  Precise language  |  Evidence you can trust" }],
    ["objectives", { items: [
      "Explain what a technical report is, who reads it, and how to plan one",
      "Structure a report with the standard sections and write each one well",
      "Write clearly, present data with figures and tables, and cite sources correctly",
      "Revise in layers and check the report against a final checklist" ] }],
    ["table", { title: "Roadmap", cols: ["Part", "Topics", "Key question"], colW: [2.3, 5.8, 4.03], rowH: 0.62, fs: 16, rows: [
      ["1. Foundations", "What a report is, audiences, report types", "Who is it for?"],
      ["2. Planning", "Purpose, outline, the writing process", "What must it achieve?"],
      ["3. Structure", "Abstract to references, section by section", "Where does each fact go?"],
      ["4. Style", "Clarity, concision, voice, paragraphs", "Can a reader follow it?"],
      ["5. Visuals and data", "Figures, tables, units, captions", "Does the evidence show?"],
      ["6. Sources and integrity", "Citation styles, plagiarism", "Is it credible?"],
      ["7. Revision", "Editing layers, checklist, common mistakes", "Is it ready?"] ] }],

    ["section", { n: 1, title: "Foundations", sub: "What a technical report is and who reads it" }],
    ["bullets", { title: "What is a technical report?", items: [
      ["Definition.", "A structured document that communicates technical information: a problem, the work done, the results and what they mean."],
      ["Purpose.", "To inform decisions, record work so others can repeat or build on it, and show that conclusions are supported by evidence."],
      ["Qualities.", "Accurate, objective, organized and easy to navigate: readers should find what they need quickly."] ],
      why: "A report is a tool, not a diary. Every choice of content, order and wording should serve the reader's next decision.", whyHead: "Reader first", whyH: 3.0 }],
    ["compare", { title: "Technical report versus academic essay", h: 3.7, cols: [
      { head: "Technical report", items: ["Written to be scanned and consulted", "Numbered headings, figures, tables", "Findings and recommendations up front", "Objective: facts, data, evidence"] },
      { head: "Academic essay", items: ["Written to be read start to finish", "Flowing argument in paragraphs", "Thesis developed gradually", "Interpretation and argument central"] } ],
      note: "Both need clear thinking, but a report is designed for navigation: a busy reader should be able to jump straight to the part they need.", noteHead: "Key difference" }],
    ["compare", { title: "Know your audience", h: 3.7, cols: [
      { head: "Expert", items: ["Wants methods, data and detail", "Will check your reasoning", "Comfortable with jargon"] },
      { head: "Manager", items: ["Wants findings, costs, risks", "Short on time: reads the summary", "Needs clear recommendations"] },
      { head: "General reader", items: ["Needs context and definitions", "Avoids unexplained jargon", "Benefits from examples and visuals"] } ],
      note: "Many reports have all three. Layer the content: summary for managers, body for experts, appendices for detail.", noteHead: "Layer your report" }],
    ["table", { title: "Common types of technical report", cols: ["Type", "Main purpose", "Typical emphasis"], colW: [3.0, 5.0, 4.13], rowH: 0.65, fs: 15, rows: [
      ["Lab / experiment report", "Document an experiment and its results", "Method, data, analysis"],
      ["Design report", "Describe and justify a design", "Requirements, options, decision"],
      ["Feasibility report", "Judge whether a plan is viable", "Criteria, comparison, verdict"],
      ["Progress report", "Update on work in progress", "Done, next, risks"],
      ["Research report", "Present original investigation", "Question, evidence, conclusions"] ] }],

    ["section", { n: 2, title: "Planning", sub: "Decide what the report must do before you write" }],
    ["steps", { title: "Plan before you write", items: [
      ["Define the purpose", "One sentence: what should the reader know or do after reading?"],
      ["Profile the audience", "Who reads it, what do they already know, what will they decide?"],
      ["Gather the material", "Data, figures, calculations, references and notes in one place."],
      ["Outline", "Headings and key points in order, before drafting any prose."] ],
      footHead: "Tip", foot: "If you cannot state the purpose in one sentence, you are not ready to write." }],
    ["flow", { title: "The writing process", laneH: 1.5, lanes: [
      { label: "Four phases", boxes: [["Plan", "Purpose, audience, outline"], ["Draft", "Write fast, fix later"], ["Revise", "Structure, then sentences"], ["Finish", "Proofread and format"]] },
      { label: "Where the effort goes", boxes: [["20%", "Planning"], ["30%", "Drafting"], ["35%", "Revising"], ["15%", "Proofreading"]] } ],
      note: "Treat these proportions as a rough guide. Good reports are rewritten, not just written.", noteHead: "Rewrite" }],
    ["table", { title: "A sample outline", cols: ["Heading", "Key points to include"], colW: [3.4, 8.73], rowH: 0.6, fs: 15, rows: [
      ["1. Introduction", "Problem, objective, scope"],
      ["2. Method", "What was done and how, in enough detail to repeat"],
      ["3. Results", "Data and observations, without interpretation"],
      ["4. Discussion", "What the results mean, limits, comparison"],
      ["5. Conclusions", "Answers to the objectives, recommendations"] ] }],

    ["section", { n: 3, title: "Structure", sub: "The standard sections and what each one does" }],
    ["flow", { title: "Anatomy of a technical report", laneH: 1.4, lanes: [
      { label: "Front matter", boxes: [["Title page", "Title, author, date"], ["Abstract", "Whole report in brief"], ["Contents", "Headings and pages"], ["Lists", "Figures, tables, symbols"]] },
      { label: "Main body", boxes: [["Introduction", "Why and what"], ["Method", "How"], ["Results", "What was found"], ["Discussion", "What it means"]] } ],
      note: "Back matter follows the body: conclusions and recommendations, references and appendices.", noteHead: "Then" }],
    ["table", { title: "Each section has one job", cols: ["Section", "Job", "Answers the question"], colW: [2.8, 5.2, 4.13], rowH: 0.6, fs: 15, rows: [
      ["Abstract", "Summarize the whole report", "What is this and what did you find?"],
      ["Introduction", "Set up the problem and aims", "Why does this matter?"],
      ["Method", "Describe the work done", "How did you do it?"],
      ["Results", "Present the evidence", "What happened?"],
      ["Discussion", "Interpret the evidence", "So what?"],
      ["Conclusions", "State outcomes and advice", "What should we do?"] ] }],
    ["bullets", { title: "The abstract", items: [
      ["What.", "A self-contained summary, usually 150 to 250 words, written last."],
      ["Contains.", "Purpose, method, key results (with numbers) and the main conclusion."],
      ["Avoids.", "Citations, new information, undefined abbreviations and vague phrases like “results are discussed”."] ],
      why: "Many readers read only the abstract. Make it stand on its own.", whyHead: "Think of it as", whyH: 2.6 }],
    ["bullets", { title: "The introduction", items: [
      ["Context.", "The background the reader needs, kept brief."],
      ["Problem.", "What gap, question or need the report addresses."],
      ["Objectives.", "What the report sets out to do, stated precisely."],
      ["Scope.", "What is included and what is deliberately left out."],
      ["Road map.", "A sentence on how the rest of the report is organized."] ],
      why: "Move from general to specific: context, problem, objective.", whyHead: "Funnel shape", whyH: 2.4 }],
    ["bullets", { title: "The method", items: [
      ["Repeatable.", "Give enough detail that a competent reader could repeat the work."],
      ["Materials and setup.", "Equipment, software, data sources, parameters and conditions."],
      ["Procedure.", "Steps in the order they were carried out, past tense."],
      ["Justify choices.", "Say why a method was chosen where alternatives existed."] ],
      why: "Reproducibility is what makes technical work credible.", whyHead: "Why it matters", whyH: 2.4 }],
    ["compare", { title: "Results versus discussion", h: 3.7, cols: [
      { head: "Results", items: ["Report what you found", "Data, figures and tables", "Facts and patterns, no opinion", "Each item tied to a figure or table"] },
      { head: "Discussion", items: ["Explain what results mean", "Compare with expectations or other work", "Address errors and limitations", "Link back to the objectives"] } ],
      note: "Keeping them separate lets the reader judge the evidence before accepting your interpretation.", noteHead: "Separate fact from interpretation" }],
    ["bullets", { title: "Conclusions, recommendations and back matter", items: [
      ["Conclusions.", "Answer the objectives directly. No new data or new arguments."],
      ["Recommendations.", "Specific, actionable next steps that follow from the conclusions."],
      ["References.", "Every source cited in the text, in one consistent style."],
      ["Appendices.", "Raw data, long derivations, code and detailed drawings: material that supports but would interrupt the main text."] ],
      why: "A reader who only reads the conclusions should still know what you found and what to do.", whyHead: "Test", whyH: 3.0 }],
    ["code", { title: "A report skeleton", file: "report_outline.md", code: "Title page\nAbstract\nTable of contents\n1  Introduction\n2  Method\n3  Results\n4  Discussion\n5  Conclusions and recommendations\nReferences\nAppendices", note: { head: "Numbering", text: "Number headings (1, 1.1, 1.2) so readers can navigate and so you can refer to sections precisely." } }],

    ["section", { n: 4, title: "Writing style", sub: "Clear, concise, correct, consistent" }],
    ["table", { title: "The four Cs of technical style", cols: ["Quality", "What it means", "How to achieve it"], colW: [2.3, 4.9, 4.93], rowH: 0.75, fs: 15, rows: [
      ["Clear", "One reading, one meaning", "Precise words, defined terms"],
      ["Concise", "No wasted words", "Cut padding, prefer short sentences"],
      ["Correct", "Accurate facts and grammar", "Check data, units, spelling"],
      ["Consistent", "Same term, format, style", "Style sheet, template, checks"] ] }],
    ["compare", { title: "Before and after", h: 3.7, cols: [
      { head: "Weak", items: ["“It is believed that the test was run at high temperature.”", "“Due to the fact that the sensor failed, we are of the opinion that…”"] },
      { head: "Strong", items: ["“The test ran at 85 °C.”", "“The sensor failed, so we conclude that…”"] } ],
      note: "Replace vague words with measured values, and wordy phrases with short ones.", noteHead: "Rule" }],
    ["table", { title: "Trim wordy phrases", cols: ["Instead of", "Write"], colW: [6.0, 6.13], rowH: 0.6, fs: 16, rows: [
      ["due to the fact that", "because"],
      ["in order to", "to"],
      ["at this point in time", "now"],
      ["a large number of", "many"],
      ["it is possible that", "may"] ] }],
    ["bullets", { title: "Voice, tense and tone", items: [
      ["Voice.", "Prefer active voice (“We measured the current”) unless the doer is unimportant or your institution requires passive."],
      ["Tense.", "Past for what you did and found; present for established facts and for describing the report itself."],
      ["Tone.", "Objective and professional: no slang, no emotive words, no unsupported claims."],
      ["Terms.", "Define abbreviations on first use and keep one name for each concept."] ],
      why: "Consistency matters more than any single rule. Check your house style first.", whyHead: "Follow the guide", whyH: 2.8 }],
    ["steps", { title: "Build a strong paragraph", items: [
      ["Topic sentence", "State the single point of the paragraph first."],
      ["Evidence", "Support it with data, an example or a reference."],
      ["Analysis", "Explain what the evidence shows."],
      ["Link", "Connect to the next paragraph or the objective."] ],
      footHead: "One idea", foot: "If a paragraph covers two ideas, split it. If it covers none, delete it." }],

    ["section", { n: 5, title: "Visuals and data", sub: "Show the evidence clearly and honestly" }],
    ["compare", { title: "Figures versus tables", h: 3.7, cols: [
      { head: "Use a figure when", items: ["Showing trends, patterns or relationships", "Comparing shapes or distributions", "Illustrating a system, circuit or layout"] },
      { head: "Use a table when", items: ["Exact values matter", "Comparing many items on several attributes", "Listing specifications or parameters"] } ],
      note: "Do not repeat the same data in both. Pick the form that serves the reader's question.", noteHead: "Choose one" }],
    ["table", { title: "Choosing the right chart", cols: ["To show", "Use", "Avoid"], colW: [3.6, 4.2, 4.33], rowH: 0.66, fs: 15, rows: [
      ["Change over time", "Line chart", "Pie chart"],
      ["Comparison of categories", "Bar chart", "3D effects"],
      ["Relationship of two variables", "Scatter plot", "Connecting unrelated points"],
      ["Parts of a whole", "Stacked bar or a simple pie (few parts)", "Pies with many slices"],
      ["Distribution", "Histogram or box plot", "Averages only"] ] }],
    ["bullets", { title: "Captions, labels and units", items: [
      ["Number and caption.", "Every figure and table gets a number and a self-explanatory caption (figure captions below, table captions above)."],
      ["Label axes.", "Name the quantity and the unit on every axis; legible font sizes."],
      ["Refer in the text.", "Introduce each figure before it appears and say what to notice."],
      ["Units.", "Use SI units consistently, with a space between number and unit (5 V, 20 °C)."] ],
      why: "A reader should understand a figure from the figure and its caption alone.", whyHead: "Self-contained", whyH: 2.8 }],
    ["equation", { title: "Presenting equations", eq: "Percent error  =  | measured − accepted | / accepted  ×  100 %", eqSize: 26, terms: [
      ["measured", "Value you obtained in the experiment"],
      ["accepted", "Reference or true value"],
      ["| … |", "Absolute value: the sign is ignored"] ],
      why: "Number important equations, define every symbol, and state units. Use the same notation throughout.", whyHead: "Good practice" }],

    ["section", { n: 6, title: "Sources and integrity", sub: "Credit others and stay credible" }],
    ["bullets", { title: "Why cite?", items: [
      ["Credit.", "Acknowledge the work and ideas of others."],
      ["Credibility.", "Show your claims rest on reliable evidence."],
      ["Traceability.", "Let readers find the source and check it."],
      ["Integrity.", "Presenting others' words or ideas as your own is plagiarism, even when unintentional."] ],
      why: "Cite whenever you use someone else's data, ideas, figures or exact words. Quote sparingly; paraphrase and cite.", whyHead: "Rule of thumb", whyH: 3.2 }],
    ["table", { title: "Popular citation styles", cols: ["Style", "In the text", "Common in"], colW: [2.6, 4.6, 4.93], rowH: 0.75, fs: 16, rows: [
      ["IEEE", "Numbered: [1]", "Engineering, computing"],
      ["APA", "Author-date: (Smith, 2020)", "Social sciences, psychology"],
      ["Harvard", "Author-date: (Smith 2020)", "Many universities and fields"] ] }],
    ["code", { title: "An IEEE-style reference", file: "references.txt", code: "In text:\n  Recent work shows a 12% gain [1].\n\nReference list:\n  [1] A. Smith and B. Lee, \"Fast sensor\n      calibration,\" IEEE Sensors J.,\n      vol. 20, no. 3, pp. 100-110, 2020.", note: { head: "Be consistent", text: "Whatever style you use, apply it everywhere. A reference manager (Zotero, Mendeley) prevents most formatting mistakes." } }],

    ["section", { n: 7, title: "Revision and polish", sub: "Edit in layers, then check everything" }],
    ["steps", { title: "Revise in layers", items: [
      ["Structure", "Is the order logical? Is anything missing, repeated or in the wrong section?"],
      ["Paragraphs", "Does each have one idea, a topic sentence and a clear link?"],
      ["Sentences", "Are they concise, active and unambiguous?"],
      ["Proofread", "Spelling, grammar, numbers, units, references, formatting."] ],
      footHead: "Tip", foot: "Take a break before editing and read the report aloud. Your ear catches what your eye misses." }],
    ["bullets", { title: "Final checklist", items: [
      ["Purpose.", "Does the report do what it set out to do, for its intended reader?"],
      ["Consistency.", "Headings, terms, units, figure and table numbers all consistent?"],
      ["Evidence.", "Every claim supported by data or a reference?"],
      ["References.", "All cited sources listed, and all listed sources cited?"],
      ["Presentation.", "Page numbers, contents list, clear fonts, no orphan headings."] ],
      why: "Ask a colleague to read it cold. Fresh eyes find problems you cannot see.", whyHead: "Get feedback", whyH: 2.4 }],
    ["compare", { title: "Common mistakes", h: 3.7, cols: [
      { head: "Avoid", items: ["Burying the main finding", "Mixing results with opinion", "Unlabeled or unreadable figures", "Inconsistent terms and units", "Last-minute writing"] },
      { head: "Instead", items: ["State key findings up front", "Separate results and discussion", "Number, caption and label everything", "Keep a style sheet", "Draft early, revise often"] } ],
      note: "Most weak reports fail on planning and revision, not on technical content.", noteHead: "Insight" }],
    ["table", { title: "Handy tools", cols: ["Need", "Tools"], colW: [4.0, 8.13], rowH: 0.65, fs: 16, rows: [
      ["Writing and layout", "Word processors; LaTeX with Overleaf for equations and long documents"],
      ["References", "Zotero, Mendeley, EndNote"],
      ["Figures", "Python (Matplotlib), Excel, vector graphics editors"],
      ["Language checking", "Built-in spell checkers and style checkers; read aloud"] ], note: "Pick tools your team and institution already use. Consistency beats novelty.", noteHead: "Keep it simple", noteH: 1.1 }],
    ["takeaways", { items: [
      "Write for a specific reader and a specific purpose; plan and outline first.",
      "Use the standard structure so every fact has an obvious home.",
      "Write clearly and concisely: active voice, short sentences, defined terms.",
      "Make figures and tables self-contained, numbered and captioned; always state units.",
      "Cite every source, and revise in layers before you finish." ],
      next: "Apply it: outline your next report on one page before writing a single paragraph.", check: "In one sentence, what should your reader do after reading your report?" }]
  ]
};
