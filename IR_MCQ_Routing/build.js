const fs = require("fs");
const D = require("docx");
const { Document, Packer, Paragraph, TextRun, AlignmentType, Footer, PageNumber, BorderStyle, Table, TableRow, TableCell, WidthType, ShadingType } = D;
const raw = require("./data.js"), patches = fs.existsSync("./patches.js") ? require("./patches.js") : {};
const NAMES = { 2: "Level 2: Understand", 3: "Level 3: Apply", 4: "Level 4: Analyze", 5: "Level 5: Evaluate" };
let all = raw.map((q, i) => ({ idx: i, lv: q[0], text: q[1], c: (patches["P" + i] || {}).c || q[2], w: (patches["P" + i] || {}).w || q[3], exp: q[4], fx: q[5], slide: parseInt((q[4].match(/Slides? (\d+)/) || [0, 99])[1]) }));
// grouped by level, slide order inside each level
all.sort((a, b) => a.lv - b.lv || a.slide - b.slide || a.idx - b.idx);
let seed = 12062026; const rnd = () => (seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296;
const L = ["A", "B", "C", "D"];
const used=[0,0,0,0]; all.forEach(q=>{ if(q.fx){ q.c=q.fx.fixed[q.fx.ans]; q.w=q.fx.fixed.filter((_,i)=>i!==q.fx.ans); used[q.fx.ans]++; } });
let pool = []; L.forEach((l, i) => { for (let k = 0; k < 25-used[i]; k++) pool.push(i); });
pool=pool.slice();
for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
let pi = 0;
all.forEach((q, i) => { if (q.fx) { q.ans = q.fx.ans; q.opts = q.fx.fixed.slice(); } else { q.ans = pool[pi++]; const w = q.w.slice(); q.opts = []; for (let s = 0; s < 4; s++) q.opts.push(s === q.ans ? q.c : w.shift()); } q.n = i + 1; q.letter = L[q.ans]; });
const fail = [], lv = {}, dist = {};
all.forEach((q) => { lv[q.lv] = (lv[q.lv] || 0) + 1; dist[q.letter] = (dist[q.letter] || 0) + 1;
  if (q.w.length !== 3 || q.opts.length !== 4 || new Set(q.opts).size !== 4) fail.push("options " + q.n);
  if (q.opts.some((o) => /all of the above|none of the above/i.test(o))) fail.push("aota " + q.n); });
if (all.length !== 100) fail.push("count " + all.length);
if (new Set(all.map((q) => q.text)).size !== 100) fail.push("dup stem");
const longest = all.filter((q) => q.opts.every((o, i) => i === q.ans || o.length < q.opts[q.ans].length)).length;
const much = all.filter((q) => q.opts[q.ans].length > 1.3 * Math.max(...q.opts.filter((o, i) => i !== q.ans).map((o) => o.length)));
console.log(all.length, JSON.stringify(lv), JSON.stringify(dist), "longest", longest, "much-longer", much.map((q) => q.n).join(","), fail.length ? "FAIL " + fail : "ok");
fs.writeFileSync("questions.json", JSON.stringify(all, null, 1));

const FONT = "Calibri", BLUE = "1B4B8A", INK = "1F2937";
const t = (s, o = {}) => new TextRun({ text: s, font: FONT, size: 22, color: INK, ...o });
const par = (kids, o = {}) => new Paragraph({ spacing: { after: 60, line: 276 }, ...o, children: kids });
const bd = { style: BorderStyle.SINGLE, size: 4, color: "C9D8EE" };
const cell = (s, w, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: { top: bd, bottom: bd, left: bd, right: bd }, margins: { top: 60, bottom: 60, left: 100, right: 100 }, shading: o.fill ? { type: ShadingType.CLEAR, fill: o.fill, color: "auto" } : undefined, children: [new Paragraph({ children: [t(s, { size: 20, bold: o.bold, color: o.color || INK })] })] });
const kids = [
  par([t("Information Retrieval: 100 Multiple-Choice Questions", { size: 36, bold: true, color: BLUE })], { spacing: { after: 40 } }),
  par([t("Control Plane: Routing", { size: 26, color: "4B5563" })], { border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: "F5A623", space: 4 } }, spacing: { after: 160 } }),
  par([t("Based only on the attached slides of “Chapter 5: Network Layer: Control Plane (up to the distance vector algorithm)” (Kurose & Ross, 8th edition). Questions are grouped by Bloom’s taxonomy level (25 per level) and, inside each level, follow the order of the slides.", { size: 20, color: "4B5563" })], { spacing: { after: 160 } }),
  new Table({ width: { size: 5400, type: WidthType.DXA }, columnWidths: [3400, 2000], rows: [
    new TableRow({ children: [cell("Bloom’s level", 3400, { fill: BLUE, bold: true, color: "FFFFFF" }), cell("Questions", 2000, { fill: BLUE, bold: true, color: "FFFFFF" })] }),
    ...[2, 3, 4, 5].map((k) => new TableRow({ children: [cell(NAMES[k], 3400), cell(String(lv[k]), 2000)] })),
    new TableRow({ children: [cell("Total", 3400, { bold: true }), cell("100", 2000, { bold: true })] })] }),
  par([t("")], { spacing: { after: 120 } })
];
let md = `# Information Retrieval: 100 Multiple-Choice Questions\n## Control Plane: Routing\n\n${[2, 3, 4, 5].map((k) => `${NAMES[k]}: ${lv[k]}`).join(" · ")} · Total 100\n\n`;
all.forEach((q) => {
  kids.push(par([t(`Question ${q.n} — Bloom’s Level: ${NAMES[q.lv]}`, { bold: true, color: BLUE })], { keepNext: true, spacing: { before: 240, after: 40 } }));
  kids.push(par([t(q.text, { bold: true })], { keepNext: true, spacing: { after: 70 } }));
  q.opts.forEach((o, i) => kids.push(par([t(`${L[i]}.  `, { bold: true }), t(o)], { indent: { left: 400 }, keepNext: true, spacing: { after: 30 } })));
  kids.push(par([t("Answer: ", { bold: true, color: "0F7B4F" }), t(`${q.letter}. ${q.opts[q.ans]}`, { bold: true, color: "0F7B4F" })], { indent: { left: 400 }, keepNext: true, spacing: { before: 60, after: 30 } }));
  kids.push(par([t("Explanation: ", { bold: true }), t(q.exp, { size: 20 })], { indent: { left: 400 }, spacing: { after: 100 } }));
  md += `Question ${q.n} — Bloom’s Level: ${NAMES[q.lv]}\n${q.text}\n` + q.opts.map((o, i) => `${L[i]}. ${o}`).join("\n") + `\nAnswer: ${q.letter}. ${q.opts[q.ans]}\nExplanation: ${q.exp}\n\n`;
});
const doc = new Document({ styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1100, bottom: 1000, left: 1200, right: 1200 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t("IR · Control Plane: Routing · MCQ bank · page ", { size: 16, color: "6B7280" }), new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: "6B7280" })] })] }) },
    children: kids }] });
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("IR_Control_Plane_100_MCQ.docx", b); fs.writeFileSync("IR_Control_Plane_100_MCQ.md", md); console.log("written"); });
