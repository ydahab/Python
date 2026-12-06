const fs = require("fs");
const D = require("docx");
const { Document, Packer, Paragraph, TextRun, AlignmentType, Footer, PageNumber, BorderStyle, Table, TableRow, TableCell, WidthType, ShadingType } = D;
const patches = fs.existsSync("./patches.js") ? require("./patches.js") : {};
const raw = require("./data.js");
let all = raw.map((q, i) => ({ key: "Q" + i, level: q[0], text: q[1], c: (patches["Q" + i] || {}).c || q[2], w: (patches["Q" + i] || {}).w || q[3], exp: q[4], slide: parseInt((q[4].match(/Slides? (\d+)/) || [0, 99])[1]) }));
all.sort((a, b) => a.slide - b.slide || parseInt(a.key.slice(1)) - parseInt(b.key.slice(1)));
let seed = 7061206; const rnd = () => (seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296;
const L = ["A", "B", "C", "D"];
let pool = []; L.forEach((l, i) => { for (let k = 0; k < 25; k++) pool.push(i); });
for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
all.forEach((q, i) => { q.ans = pool[i]; const w = q.w.slice(); q.opts = []; for (let s = 0; s < 4; s++) q.opts.push(s === q.ans ? q.c : w.shift()); q.n = i + 1; q.letter = L[q.ans]; });

// validation
const fail = [], lv = {};
all.forEach((q) => {
  lv[q.level] = (lv[q.level] || 0) + 1;
  if (all.length !== 100) fail.push("count");
  if (q.opts.length !== 4 || new Set(q.opts).size !== 4) fail.push("options " + q.n);
  if (q.opts.some((o) => /all of the above|none of the above/i.test(o))) fail.push("aota " + q.n);
});
if (new Set(all.map((q) => q.text)).size !== 100) fail.push("dup stem");
const dist = {}; all.forEach((q) => (dist[q.letter] = (dist[q.letter] || 0) + 1));
const longest = all.filter((q) => q.opts.every((o, i) => i === q.ans || o.length < q.opts[q.ans].length)).length;
const much = all.filter((q) => q.opts[q.ans].length > 1.3 * Math.max(...q.opts.filter((o, i) => i !== q.ans).map((o) => o.length))).length;
console.log(all.length, JSON.stringify(lv), JSON.stringify(dist), "longest", longest, "much-longer(>1.3x)", much, fail.length ? "FAIL " + fail : "ok");
fs.writeFileSync("questions.json", JSON.stringify(all, null, 1));

const FONT = "Calibri", BLUE = "1B4B8A", INK = "1F2937";
const t = (s, o = {}) => new TextRun({ text: s, font: FONT, size: 22, color: INK, ...o });
const par = (kids, o = {}) => new Paragraph({ spacing: { after: 60, line: 276 }, ...o, children: kids });
const bd = { style: BorderStyle.SINGLE, size: 4, color: "C9D8EE" };
const cell = (s, w, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: { top: bd, bottom: bd, left: bd, right: bd }, margins: { top: 60, bottom: 60, left: 100, right: 100 }, shading: o.fill ? { type: ShadingType.CLEAR, fill: o.fill, color: "auto" } : undefined, children: [new Paragraph({ children: [t(s, { size: 20, bold: o.bold, color: o.color || INK })] })] });
const names = ["Understand", "Apply", "Analyze", "Evaluate"];
const kids = [
  par([t("Information Retrieval: 100 Multiple-Choice Questions", { size: 36, bold: true, color: BLUE })], { spacing: { after: 40 } }),
  par([t("Visualization and User Interface in Information Retrieval Systems", { size: 26, color: "4B5563" })], { border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: "F5A623", space: 4 } }, spacing: { after: 160 } }),
  par([t("Based only on the 30 slides of the lecture deck (slide text and speaker notes). Each question is labelled with its Bloom’s taxonomy level and has four choices (A–D), one correct answer and a short explanation. Questions follow the order of the slides.", { size: 20, color: "4B5563" })], { spacing: { after: 160 } }),
  par([t("Questions per level", { bold: true, color: BLUE })], { spacing: { after: 60 } }),
  new Table({ width: { size: 5400, type: WidthType.DXA }, columnWidths: [2700, 2700], rows: [
    new TableRow({ children: [cell("Bloom’s level", 2700, { fill: BLUE, bold: true, color: "FFFFFF" }), cell("Questions", 2700, { fill: BLUE, bold: true, color: "FFFFFF" })] }),
    ...names.map((n) => new TableRow({ children: [cell(`${["2","3","4","5"][names.indexOf(n)]} · ${n}`, 2700), cell(String(lv[n]), 2700)] })),
    new TableRow({ children: [cell("Total", 2700, { bold: true }), cell("100", 2700, { bold: true })] })] }),
  par([t("")], { spacing: { after: 120 } })
];
let md = `# Information Retrieval: 100 Multiple-Choice Questions\n## Visualization and User Interface in Information Retrieval Systems\n\nQuestions per level: ${names.map((n, i) => `${n} (level ${i + 2}) ${lv[n]}`).join(" · ")} · Total 100\n\n`;
all.forEach((q) => {
  kids.push(par([t(`${q.n}. `, { bold: true, color: BLUE }), t(`[Bloom’s level: ${q.level}]`, { bold: true, color: "8A5A00" })], { keepNext: true, spacing: { before: 240, after: 40 } }));
  kids.push(par([t(q.text, { bold: true })], { keepNext: true, spacing: { after: 70 } }));
  q.opts.forEach((o, i) => kids.push(par([t(`${L[i]}.  `, { bold: true }), t(o)], { indent: { left: 400 }, keepNext: true, spacing: { after: 30 } })));
  kids.push(par([t("Answer: ", { bold: true, color: "0F7B4F" }), t(q.letter, { bold: true, color: "0F7B4F" })], { indent: { left: 400 }, keepNext: true, spacing: { before: 60, after: 30 } }));
  kids.push(par([t("Explanation: ", { bold: true }), t(q.exp, { size: 20 })], { indent: { left: 400 }, spacing: { after: 100 } }));
  md += `${q.n}. [Bloom’s level: ${q.level}]\n${q.text}\n` + q.opts.map((o, i) => `${L[i]}. ${o}`).join("\n") + `\nAnswer: ${q.letter}\nExplanation: ${q.exp}\n\n`;
});
const doc = new Document({ styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1100, bottom: 1000, left: 1200, right: 1200 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t("IR · Visualization and User Interface · MCQ bank · page ", { size: 16, color: "6B7280" }), new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: "6B7280" })] })] }) },
    children: kids }] });
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("IR_Visualization_UI_100_MCQ.docx", b); fs.writeFileSync("IR_Visualization_UI_100_MCQ.md", md); console.log("written"); });
