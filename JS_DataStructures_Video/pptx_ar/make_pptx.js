const pptxgen = require("pptxgenjs"), fs = require("fs"), path = require("path");
const dir = path.join(__dirname, "build"); const spec = JSON.parse(fs.readFileSync(path.join(dir, "spec.json"), "utf8"));
const pres = new pptxgen(); pres.layout = "LAYOUT_WIDE"; pres.rtlMode = true; pres.title = "الكائنات والمصفوفات في جافاسكربت";
const FACE = { hand_ar: "Playpen Sans Arabic", head_ar: "Rakkas", hand: "Comic Sans MS", head: "Rakkas", mono: "Consolas" };
for (const sd of spec) {
  const s = pres.addSlide(); s.background = { path: path.join(dir, sd.img) };
  for (const t of sd.texts) {
    const face = t.fk === "mono" ? FACE.mono : FACE[t.fk + (t.ar ? "_ar" : "")];
    const w = Math.max(t.w * 1.45 + 0.3, 0.8), h = t.size / 72 * 1.6;
    const rtl = t.ar; const left = rtl ? t.x + t.w + 0.05 - w : t.x - 0.04;
    s.addText(t.s, { x: left, y: t.y - h / 2, w, h, fontFace: face, fontSize: Math.max(10, t.size), color: t.color, align: rtl ? "right" : "left", valign: "middle", margin: 0, wrap: false, rtlMode: rtl, lang: rtl ? "ar-SA" : "en-US", bold: t.fk === "head" });
  }
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.8, y: 6.5, w: 11.73, h: 0.72, fill: { color: "1F2937", transparency: 8 }, line: { color: "1F2937", width: 0 }, rectRadius: 0.15 });
  s.addText(sd.cap, { x: 1.0, y: 6.5, w: 11.33, h: 0.72, fontFace: "Playpen Sans Arabic", fontSize: 17, color: "FAF9F4", align: "center", valign: "middle", margin: 0, rtlMode: true, lang: "ar-SA" });
}
pres.writeFile({ fileName: path.join(__dirname, "JS_Objects_Arrays_Arabic_Whiteboard.pptx") }).then(f => console.log("wrote", f, spec.length));
