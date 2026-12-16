const fs = require("fs");
const D = require("docx");

const { Document, Packer, Paragraph, TextRun, AlignmentType, Footer, PageNumber, BorderStyle } = D;

// ---- assemble questions ----
const DROP = ["Which index does the chapter map", "In the 200 MB column of Table 8.1", "Why do the slides say sublinear space", "According to the slides, how can extended patterns", "Which index is “trivial” to build"];
const patches = require("./patches.js");
const raw = require("./data.js").filter((q) => !DROP.some((d) => q[0].startsWith(d)));
let all = raw.map((q, i) => ({ key: "Q" + i, text: q[0], c: (patches["Q" + i] || {}).c || q[1], w: (patches["Q" + i] || {}).w || q[2], exp: q[3], fixed: q[4], slide: parseInt((q[3].match(/Slides? (\d+)/) || [0, 99])[1]) }));
all.sort((a, b) => a.slide - b.slide || a.key.localeCompare(b.key, undefined, { numeric: true }));
// seeded RNG
let seed = 20261206; const rnd = () => (seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296;
const L = ["A", "B", "C", "D"];
const counts = { A: 0, B: 0, C: 0, D: 0 };
all.forEach((q) => { if (q.fixed) { q.opts = q.fixed.fixed; q.ans = q.fixed.ans; counts[L[q.ans]]++; } });
const free = all.filter((q) => !q.fixed);
let pool = []; L.forEach((l) => { for (let i = 0; i < 25 - counts[l]; i++) pool.push(L.indexOf(l)); });
while (pool.length < free.length) pool.push(Math.floor(rnd() * 4));
pool = pool.slice(0, free.length);
for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
free.forEach((q, i) => { q.ans = pool[i]; const w = q.w.slice(); q.opts = []; for (let s = 0; s < 4; s++) q.opts.push(s === q.ans ? q.c : w.shift()); });
all.forEach((q, i) => { q.n = i + 1; q.letter = L[q.ans]; });

// ---- validation ----
const fail = [];
all.forEach((q) => {
  if (q.opts.length !== 4 || new Set(q.opts).size !== 4) fail.push("options " + q.n);
  if (/slide\s*\d+/i.test(q.text)) fail.push("slide ref in stem " + q.n);
});
if (new Set(all.map((q) => q.text)).size !== all.length) fail.push("duplicate stem");
const dist = { A: 0, B: 0, C: 0, D: 0 }; all.forEach((q) => dist[q.letter]++);
const longest = all.filter((q) => !q.fixed && q.opts.every((o, i) => i === q.ans || o.length < q.opts[q.ans].length)).length;
if (all.length !== 100) throw new Error("count " + all.length);
console.log("questions", all.length, "answers", JSON.stringify(dist), "correct-strictly-longest", longest, "of", free.length, fail.length ? "FAIL " + fail : "ok");
const slides = new Set(all.flatMap((q) => [...q.exp.matchAll(/Slides? ([\d–, and]+)/g)].flatMap((m) => (m[1].match(/\d+/g) || []).map(Number))));
console.log("slides referenced:", [...slides].sort((a, b) => a - b).join(","));
fs.writeFileSync("questions.json", JSON.stringify(all, null, 1));

// ---- Word + Markdown ----
const FONT = "Calibri", BLUE = "1B4B8A", INK = "1F2937";
const t = (s, o = {}) => new TextRun({ text: s, font: FONT, size: 22, color: INK, ...o });
const par = (kids, o = {}) => new Paragraph({ spacing: { after: 60, line: 276 }, ...o, children: kids });
const kids = [
  par([t("Information Retrieval: 100 Multiple-Choice Questions", { size: 36, bold: true, color: BLUE })], { spacing: { after: 40 } }),
  par([t("Indexing and Searching", { size: 26, color: "4B5563" })], { border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: "F5A623", space: 4 } }, spacing: { after: 160 } }),
  par([t("Based only on the 29 slides of the course deck. Questions follow the order of the slides; each has four choices (A–D), one correct answer, and an explanation that cites the slide. Calculation questions show their steps.", { size: 20, color: "4B5563" })], { spacing: { after: 240 } })
];
let md = "# Information Retrieval: 100 Multiple-Choice Questions\n## Indexing and Searching\n\n";
all.forEach((q) => {
  kids.push(par([t(`${q.n}. `, { bold: true, color: BLUE }), t(q.text, { bold: true })], { keepNext: true, spacing: { before: 220, after: 80 } }));
  q.opts.forEach((o, i) => kids.push(par([t(`${L[i]}.  `, { bold: true }), t(o)], { indent: { left: 400 }, keepNext: true, spacing: { after: 30 } })));
  kids.push(par([t("Answer: ", { bold: true, color: "0F7B4F" }), t(`${q.letter}. ${q.opts[q.ans]}`, { bold: true, color: "0F7B4F" })], { indent: { left: 400 }, keepNext: true, spacing: { before: 60, after: 30 } }));
  kids.push(par([t("Explanation: ", { bold: true }), t(q.exp, { size: 20 })], { indent: { left: 400 }, spacing: { after: 100 } }));
  md += `${q.n}. ${q.text}\n` + q.opts.map((o, i) => `${L[i]}. ${o}`).join("\n") + `\nAnswer: ${q.letter}. ${q.opts[q.ans]}\nExplanation: ${q.exp}\n\n`;
});
const doc = new Document({ styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1100, bottom: 1000, left: 1200, right: 1200 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t("IR · Indexing and Searching · MCQ bank · page ", { size: 16, color: "6B7280" }), new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: "6B7280" })] })] }) },
    children: kids }] });
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("IR_Indexing_Searching_100_MCQ.docx", b); fs.writeFileSync("IR_Indexing_Searching_100_MCQ.md", md); console.log("written"); });
