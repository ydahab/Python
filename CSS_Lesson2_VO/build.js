const fs = require("fs");
const D = require("docx");
const { Document, Packer, Paragraph, TextRun, AlignmentType, Footer, PageNumber, BorderStyle, Table, TableRow, TableCell, WidthType, ShadingType, PageBreak } = D;
const slides = require("./script.js");
const FONT = "Arial", CODE = "Consolas", BLUE = "1D4ED8", INK = "1F2937", GREY = "6B7280";
const rtl = (o) => ({ bidirectional: true, alignment: AlignmentType.START, ...o });
// inline markup: [[English term]] -> bold blue LTR run, `code` -> monospace LTR run
function runs(text, size = 28) {
  const out = []; const re = /\[\[(.+?)\]\]|`(.+?)`/g; let last = 0, m;
  const plain = (t) => t && out.push(new TextRun({ text: t, font: FONT, size, rightToLeft: true, color: INK }));
  while ((m = re.exec(text))) {
    plain(text.slice(last, m.index));
    if (m[1]) out.push(new TextRun({ text: m[1], font: FONT, size, bold: true, color: BLUE, rightToLeft: false }));
    else out.push(new TextRun({ text: m[2], font: CODE, size: size - 2, color: "9D174D", rightToLeft: false, shading: { type: ShadingType.CLEAR, fill: "F3F4F6", color: "auto" } }));
    last = m.index + m[0].length;
  }
  plain(text.slice(last)); return out;
}
const para = (text, o = {}) => new Paragraph(rtl({ children: runs(text, o.size || 28), spacing: { after: 180, line: 380 }, ...o.p }));
const words = (arr) => arr.join(" ").split(/\s+/).length;
const mins = (w) => { const s = Math.round(w / 110 * 60); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; };
const children = [];
const tw = slides.reduce((a, s) => a + words(s.p), 0);
// cover
children.push(new Paragraph(rtl({ children: [new TextRun({ text: "CSS", font: FONT, size: 72, bold: true, color: BLUE, rightToLeft: false })], alignment: AlignmentType.CENTER, spacing: { before: 1800, after: 120 } })));
children.push(new Paragraph(rtl({ alignment: AlignmentType.CENTER, spacing: { after: 160 }, children: [new TextRun({ text: "الدرس الثاني: الألوان والخطوط والنصوص", font: FONT, size: 44, bold: true, rightToLeft: true, color: INK })] })));
children.push(new Paragraph(rtl({ alignment: AlignmentType.CENTER, spacing: { after: 160 }, children: [new TextRun({ text: "Lesson 2: Colors, Fonts & Text", font: FONT, size: 30, rightToLeft: false, color: GREY })] })));
children.push(new Paragraph(rtl({ alignment: AlignmentType.CENTER, spacing: { before: 400, after: 120 }, border: { top: { style: BorderStyle.SINGLE, size: 12, color: "F59E0B", space: 12 } }, children: [new TextRun({ text: "نص التعليق الصوتي المرافق للشرائح", font: FONT, size: 36, bold: true, rightToLeft: true, color: BLUE })] })));
children.push(new Paragraph(rtl({ alignment: AlignmentType.CENTER, spacing: { after: 100 }, children: [new TextRun({ text: "بالعامية المصرية المهذّبة", font: FONT, size: 28, rightToLeft: true, color: INK })] })));
children.push(new Paragraph(rtl({ alignment: AlignmentType.CENTER, spacing: { after: 600 }, children: [new TextRun({ text: `${slides.length} شريحة  |  حوالي ${Math.round(tw / 110)} دقيقة تعليق`, font: FONT, size: 26, rightToLeft: true, color: GREY })] })));
children.push(new Paragraph(rtl({ spacing: { after: 120 }, shading: { type: ShadingType.CLEAR, fill: "EFF6FF", color: "auto" }, children: [new TextRun({ text: "كيف تستخدم هذا النص؟", font: FONT, size: 28, bold: true, rightToLeft: true, color: BLUE })] })));
[ "النص مكتوب لتقرأه بصوتك كما هو، شريحة بشريحة، بنبرة هادئة وودودة.",
  "كل مصطلح فني يظهر بالإنجليزية بخط عريض أزرق، ومعه ترجمته العربية بين قوسين، مثل: [[hex code]] (الكود السداسي عشري). انطق المصطلح بالإنجليزية ثم ترجمته.",
  "الأكواد تظهر في خانة رمادية بخط ثابت، مثل `var(--brand)`، وتُقرأ بالإنجليزية كما هي. وقد كتبنا طريقة نطق الأكواد الطويلة داخل الكلام.",
  "الزمن المكتوب تحت كل عنوان تقدير تقريبي لزمن القراءة، بمعدّل قراءة هادئ." ].forEach((t) => children.push(new Paragraph(rtl({ numbering: undefined, spacing: { after: 100, line: 340 }, bullet: undefined, indent: { start: 360 }, children: [new TextRun({ text: "•  ", font: FONT, size: 28, rightToLeft: true, color: "F59E0B", bold: true }), ...runs(t, 26)] }))));
children.push(new Paragraph({ children: [new PageBreak()] }));
// slides
slides.forEach((s, i) => {
  children.push(new Paragraph(rtl({ keepNext: true, spacing: { before: i ? 360 : 0, after: 60 }, shading: { type: ShadingType.CLEAR, fill: "1D4ED8", color: "auto" },
    children: [new TextRun({ text: `الشريحة ${s.n}`, font: FONT, size: 30, bold: true, rightToLeft: true, color: "FFFFFF" }), new TextRun({ text: "   |   ", font: FONT, size: 30, color: "93C5FD", rightToLeft: false }), new TextRun({ text: s.en, font: FONT, size: 28, bold: true, rightToLeft: false, color: "FFFFFF" })] })));
  children.push(new Paragraph(rtl({ keepNext: true, spacing: { after: 40 }, children: [new TextRun({ text: s.ar, font: FONT, size: 28, bold: true, rightToLeft: true, color: INK })] })));
  children.push(new Paragraph(rtl({ keepNext: true, spacing: { after: 160 }, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "D1D5DB", space: 6 } }, children: [new TextRun({ text: `زمن القراءة التقريبي: ${mins(words(s.p))} دقيقة`, font: FONT, size: 22, rightToLeft: true, color: GREY })] })));
  s.p.forEach((t) => children.push(para(t)));
});
// glossary
const terms = [
 ["CSS", "أوراق الأنماط المتتالية"], ["HTML", "لغة ترميز النص التشعبي"], ["Colors, Fonts & Text", "الألوان والخطوط والنصوص"], ["readable", "سهل القراءة"], ["on-brand", "متّسق مع هوية العلامة"], ["easy to maintain", "سهل الصيانة"],
 ["color names", "أسماء الألوان"], ["hex code", "الكود السداسي عشري"], ["rgb()", "دالة الأحمر والأخضر والأزرق"], ["hsl()", "دالة الدرجة اللونية والتشبّع والإضاءة"], ["hue", "الدرجة اللونية"], ["saturation", "التشبّع"], ["lightness", "الإضاءة / السطوع"],
 ["font-family", "عائلة الخط"], ["font-size", "حجم الخط"], ["line-height", "ارتفاع السطر"], ["text-align", "محاذاة النص"], ["letter-spacing", "المسافة بين الحروف"], ["typeface", "نوع الخط"], ["serif / sans-serif", "خط بزوائد / خط بلا زوائد"],
 ["fallback", "خط بديل"], ["contrast", "التباين"], ["unit", "وحدة القياس"], ["px (pixel)", "بكسل"], ["rem / root font size", "وحدة نسبية / حجم خط الجذر"],
 ["CSS variable / custom property", "متغيّر CSS / خاصية مخصّصة"], [":root", "جذر الصفحة"], ["accent", "اللون المميِّز"], ["padding", "المسافة الداخلية"], ["margin", "الهامش الخارجي"], ["border / border-radius", "الحدود / تدوير الزوايا"], ["hover", "تمرير الماوس على العنصر"],
 ["accessibility", "إتاحة الوصول"], ["DevTools / Computed", "أدوات المطوّر / القيم المحسوبة"], ["quick check", "اختبار سريع"], ["Box Model", "نموذج الصندوق"] ];
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(new Paragraph(rtl({ spacing: { after: 200 }, children: [new TextRun({ text: "قاموس المصطلحات", font: FONT, size: 40, bold: true, rightToLeft: true, color: BLUE }), new TextRun({ text: "   Glossary", font: FONT, size: 28, color: GREY, rightToLeft: false })] })));
const cell = (t, fill, bold, ltr) => new TableCell({ width: { size: 4500, type: WidthType.DXA }, shading: fill ? { type: ShadingType.CLEAR, fill, color: "auto" } : undefined, margins: { top: 70, bottom: 70, left: 120, right: 120 },
  borders: ["top", "bottom", "left", "right"].reduce((a, k) => (a[k] = { style: BorderStyle.SINGLE, size: 4, color: "D1D5DB" }, a), {}),
  children: [new Paragraph(rtl({ alignment: ltr ? AlignmentType.LEFT : AlignmentType.START, children: [new TextRun({ text: t, font: ltr ? FONT : FONT, size: 24, bold: !!bold, rightToLeft: !ltr, color: fill === "1D4ED8" ? "FFFFFF" : INK })] }))] });
children.push(new Table({ width: { size: 9000, type: WidthType.DXA }, columnWidths: [4500, 4500], visuallyRightToLeft: true, rows: [new TableRow({ tableHeader: true, children: [cell("المصطلح بالعربية", "1D4ED8", true, false), cell("Term", "1D4ED8", true, true)] }), ...terms.map(([e, a], k) => new TableRow({ children: [cell(a, k % 2 ? "F9FAFB" : null, false, false), cell(e, k % 2 ? "F9FAFB" : null, true, true)] }))] }));
const doc = new Document({
  styles: { default: { document: { run: { font: FONT, size: 28 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } }, bidi: true }, 
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "CSS Lesson 2 — التعليق الصوتي  |  ", font: FONT, size: 20, color: GREY }), new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 20, color: GREY })] })] }) }, children }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync("CSS_Lesson2_Voiceover_Egyptian_Arabic.docx", b); console.log("written", slides.length, "slides,", tw, "words"); });
