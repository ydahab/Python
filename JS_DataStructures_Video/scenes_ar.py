from wb import *

TOP = 62
def title(b, s, color="blue"):
    t = b.text(1220, TOP, s, 74, "head", color, anchor="r", mirror=False); b.under(1220 - t.w - 10, 1220, TOP + 44, color=color, w=5, par=True)
def dot(b, x, y, r=5, color="ink", **k): return b.path([[(x, y), (x + 0.4, y)]], color=color, w=r * 2, amp=0, dur=0.12, **k)
def code(b, x, y, s, size=30, color="ink", **k): return b.text(x, y, s, size, "mono", color, **k)
def hand(b, x, y, s, size=36, color="ink", **k): return b.text(x, y, s, size, "hand", color, **k)

def squirrel(b, x, y, s=1.0, par=False):
    b.path([ellipse_pts(x, y, 48 * s, 34 * s)], color="orange", w=5, par=par)
    b.path([ellipse_pts(x + 58 * s, y - 30 * s, 24 * s, 22 * s)], color="orange", w=5)
    b.path([[(x + 50 * s, y - 48 * s), (x + 52 * s, y - 70 * s), (x + 66 * s, y - 50 * s)]], color="orange", w=5)
    dot(b, x + 66 * s, y - 34 * s, 4, "ink"); dot(b, x + 80 * s, y - 28 * s, 3, "ink")
    b.curve((x - 44 * s, y + 6 * s), (x - 130 * s, y - 10 * s), (x - 120 * s, y - 120 * s), (x - 40 * s, y - 84 * s), color="orange", w=5)
    b.curve((x - 36 * s, y - 14 * s), (x - 90 * s, y - 30 * s), (x - 92 * s, y - 80 * s), (x - 48 * s, y - 70 * s), color="orange", w=4)
def octopus(b, x, y, s=1.0, color="purple"):
    b.path([ellipse_pts(x, y, 52 * s, 44 * s)], color=color, w=5)
    dot(b, x - 18 * s, y - 6 * s, 5, "ink"); dot(b, x + 18 * s, y - 6 * s, 5, "ink")
    b.curve((x - 14 * s, y + 14 * s), (x - 4 * s, y + 24 * s), (x + 4 * s, y + 24 * s), (x + 14 * s, y + 14 * s), color="ink", w=3, amp=0)
def tentacle(b, x0, y0, x1, y1, color="purple", w=6, bend=40, **k):
    return b.curve((x0, y0), (x0 + bend, (y0 + y1) / 2 - 30), (x1 - bend, (y0 + y1) / 2 + 30), (x1, y1), color=color, w=w, **k)
def cell(b, x, y, w, h, label, color="blue", fillc=None, size=40, par=False):
    f = b.fill(x, y, x + w, y + h, fillc, par=par, dur=0.25) if fillc else None
    r = b.rect(x, y, x + w, y + h, color=color, w=4)
    t = b.text(x + w / 2, y + h / 2, label, size, "hand", "ink", anchor="c", par=True); return f, r, t

def S_title():
    sc = Scene("title"); b = sc.beat("هياكل بيانات جافاسكربت: كيف نجمّع القيم باستخدام المصفوفات والكائنات.", 4.0)
    t = b.text(640, 230, "الكائنات والمصفوفات", 150, "head", "blue", anchor="c"); b.under(640 - t.w / 2, 640 + t.w / 2, 325, color="orange", w=7)
    hand(b, 640, 370, "هياكل بيانات جافاسكربت", 46, "ink", anchor="c")
    squirrel(b, 1020, 500, 1.2); octopus(b, 250, 480, 1.4)
    for i in range(6): tentacle(b, 250 - 55 + i * 22, 540, 250 - 100 + i * 40, 600, bend=14 * (1 if i % 2 else -1), w=5, par=(i > 0))
    b.end(); return sc

def S_problem():
    sc = Scene("problem"); b = sc.beat("قابلوا جاك. في بعض الأمسيات يتحوّل إلى سنجاب، ويريد أن يعرف السبب.", 5)
    title(b, "الإنسان السنجاب", "orange"); squirrel(b, 330, 330, 1.7)
    hand(b, 120, 190, "كل مساء، من الثامنة إلى العاشرة ...", 44); hand(b, 120, 255, "يتغيّر شكله!", 44, "red")
    b.end()
    b = sc.beat("فيحتفظ بسجل يومي: ماذا فعل، وهل تغيّر شكله.", 4)
    b.rect(640, 340, 1170, 560, color="ink", w=4); hand(b, 140, 380, "اليوم 1", 36, "blue"); hand(b, 140, 430, "عمل، لمس شجرة، بيتزا، ركض", 32)
    hand(b, 140, 485, "هل تحوّل إلى سنجاب؟ لا", 32, "green"); b.line((640, 405), (1170, 405), color="grey", w=3, amp=1)
    b.end()
    b = sc.beat("يحتاج إلى بنية بيانات تحمل كل ذلك. المصفوفات والكائنات هي الأدوات.", 4)
    t = b.text(330, 540, "؟", 150, "head", "purple", anchor="c"); b.ellipse(330, 530, 90, 85, color="purple", w=5, par=True)
    b.end(); return sc

def S_arrays():
    sc = Scene("arrays"); b = sc.beat("المصفوفة قائمة من القيم بين أقواس مربعة، تفصل بينها فواصل.", 4)
    title(b, "المصفوفات", "blue"); code(b, 90, 150, "let listOfNumbers = [2, 3, 5, 7, 11];", 34, "ink")
    vals = [2, 3, 5, 7, 11]; xs = [220 + i * 150 for i in range(5)]; boxes = []
    for i, v in enumerate(vals): boxes.append(cell(b, xs[i], 240, 130, 100, str(v), "blue", "lblue" if i != 2 else None, 56))
    for i in range(5): hand(b, xs[i] + 65, 380, str(i), 40, "red", anchor="c", par=True)
    hand(b, 90, 290, "القيمة", 36, "grey"); hand(b, 90, 385, "الفهرس", 36, "red"); b.end()
    b = sc.beat("الأقواس المربعة بعد أي تعبير تجلب العنصر عند ذلك الفهرس. listOfNumbers[2] تساوي 5.", 4)
    code(b, 300, 470, "listOfNumbers[2]", 36, "blue"); b.arrow((470, 438), (xs[2] + 65, 350), color="blue", w=5)
    b.fill(xs[2], 240, xs[2] + 130, 340, "yellow", par=True); code(b, 720, 470, "// 5", 36, "green"); b.end()
    b = sc.beat("العدّ يبدأ من الصفر. فكّر في الفهرس على أنه عدد العناصر التي نتخطاها من البداية.", 4.5)
    b.arrow((xs[0] + 65, 215), (xs[0] + 65, 238), color="orange", w=5); hand(b, xs[0] + 65, 195, "تخطَّ 0", 32, "orange", anchor="c")
    b.arrow((xs[3] + 65, 215), (xs[3] + 65, 238), color="orange", w=5); hand(b, xs[3] + 65, 195, "تخطَّ 3", 32, "orange", anchor="c")
    code(b, 260, 540, "listOfNumbers.length  // 5", 32, "purple"); b.end(); return sc

def S_props():
    sc = Scene("props"); b = sc.beat("تقريبًا كل قيمة لها خصائص. نقرأها بالنقطة أو بالأقواس المربعة.", 4.5)
    title(b, "الخصائص", "teal")
    b.rect(90, 150, 600, 420, color="blue", w=4); b.rect(680, 150, 1190, 420, color="green", w=4)
    code(b, 345, 200, "value.x", 44, "blue", anchor="c"); code(b, 935, 200, "value[x]", 44, "green", anchor="c"); b.end()
    b = sc.beat("مع النقطة، الكلمة بعدها هي اسم الخاصية حرفيًا: x.", 4)
    hand(b, 580, 290, "تبحث عن خاصية", 34, anchor="r", mirror=False); hand(b, 580, 340, "اسمها حرفيًا x", 34, "blue", anchor="r", mirror=False); b.fill(330, 322, 585, 368, "lblue", par=True); b.end()
    b = sc.beat("مع الأقواس يُحسب التعبير أولًا. إذا كانت x تحمل «color» نحصل على value.color.", 5)
    code(b, 710, 270, "let x = \"color\";", 30); hand(b, 1170, 330, "تُحسب x ->", 34, anchor="r", mirror=False); code(b, 710, 385, "value[\"color\"]", 34, "green"); b.end()
    b = sc.beat("الاستثناءان هما null و undefined: طلب خاصية منهما يسبب خطأ.", 4.5)
    code(b, 90, 500, "null.length;", 38, "ink"); b.arrow((390, 500), (500, 500), color="red", w=5)
    hand(b, 520, 500, "TypeError: null has no properties", 36, "red"); b.cross(1130, 500, 22); b.end(); return sc

def S_methods():
    sc = Scene("methods"); b = sc.beat("الخصائص التي تحمل دوال تسمى methods. وللنصوص toUpperCase.", 4.5)
    title(b, "الدوال المرتبطة والمكدّس", "purple"); code(b, 90, 160, "\"Doh\".toUpperCase()", 40, "ink"); b.arrow((600, 160), (720, 160), color="purple", w=5); code(b, 750, 160, "\"DOH\"", 40, "green"); b.end()
    b = sc.beat("للمصفوفة push و pop. push تضيف في النهاية، و pop تزيل آخر قيمة وتعيدها.", 5)
    base = [(1, "lblue"), (2, "lblue"), (3, "lblue")]; stack = []
    for i, (v, fc) in enumerate(base):
        stack.append(cell(b, 560, 500 - i * 80, 150, 70, str(v), "blue", fc, 44))
    code(b, 90, 300, "sequence.push(4)", 34, "orange"); stack.append(cell(b, 560, 500 - 3 * 80, 150, 70, "4", "orange", "yellow", 44))
    code(b, 90, 360, "sequence.push(5)", 34, "orange"); five = cell(b, 560, 500 - 4 * 80, 150, 70, "5", "orange", "yellow", 44)
    b.end()
    b = sc.beat("pop تُخرج الأخيرة: 5. آخر داخل، أول خارج. هذا هو المكدّس (stack).", 4.5)
    code(b, 90, 420, "sequence.pop()  // 5", 34, "red")
    for e in five:
        if e: b.move(e, 360, -30, 0.7, at=b.cur - b.start);
    b.arrow((740, 150), (900, 120), color="red", w=5, at=0.2);
    for e in five:
        if e: b.vanish(e)
    hand(b, 930, 120, "تُرجع 5", 36, "red", mirror=False); b.end(); return sc

def S_objects():
    sc = Scene("objects"); b = sc.beat("الكائن يجمّع قيمًا لها أسماء. تخيّل أخطبوطًا: على كل ذراع اسم مكتوب.", 5)
    title(b, "الكائنات", "purple"); octopus(b, 330, 300, 2.3)
    b.end()
    b = sc.beat("نكتب الخصائص داخل أقواس معقوفة: squirrel قيمتها false، و events مصفوفة نصوص.", 5)
    code(b, 90, 150, "let day1 = { squirrel: false, events: [\"work\", \"pizza\"] };", 30, "ink", at=0)
    t1 = tentacle(b, 380, 340, 700, 250, bend=60, par=True); l1 = code(b, 710, 250, "squirrel: false", 34, "ink")
    t2 = tentacle(b, 360, 390, 700, 390, bend=60); l2 = code(b, 710, 390, "events: [\"work\", \"pizza\"]", 34, "ink"); b.end()
    b = sc.beat("إسناد خاصية جديدة ينبت ذراعًا أخرى. وقراءة خاصية غير موجودة تعطي undefined.", 5)
    t3 = tentacle(b, 330, 395, 700, 480, bend=40, color="green"); l3 = code(b, 710, 480, "wolf: false", 34, "green"); b.end()
    b = sc.beat("العامل delete يقطع الذراع. وبعدها يقول العامل in إن الخاصية اختفت.", 5)
    b.cross(680, 480, 20); b.vanish(t3); b.vanish(l3); code(b, 90, 560, "delete day1.wolf;  \"wolf\" in day1  // false", 28, "red"); b.end(); return sc

def S_mutable():
    sc = Scene("mutable"); b = sc.beat("الأرقام والنصوص والقيم المنطقية غير قابلة للتغيير. النص «cat» لا يمكن أن يصبح «rat».", 5)
    title(b, "قابلية التغيير", "red"); code(b, 110, 190, "\"cat\"", 54, "ink"); b.arrow((330, 190), (520, 190), color="red", w=5); code(b, 540, 190, "\"rat\"", 54, "grey"); b.cross(425, 190, 26); b.end()
    b = sc.beat("الكائنات مختلفة. ربطان قد يشيران إلى الكائن نفسه، أو كائنان منفصلان قد يتشابهان.", 5.5)
    code(b, 110, 330, "object1", 32, "blue"); code(b, 110, 410, "object2", 32, "green"); code(b, 110, 500, "object3", 32, "orange")
    A = cell(b, 500, 340, 210, 100, "{value: 10}", "ink", "lblue", 34)
    b.arrow((290, 330), (495, 370), color="blue", w=5); b.arrow((290, 410), (495, 410), color="green", w=5)
    Bc = cell(b, 500, 470, 210, 100, "{value: 10}", "ink", "pink", 34); b.arrow((290, 500), (495, 520), color="orange", w=5); b.end()
    b = sc.beat("غيّر object1.value إلى 15 فيرى object2 القيمة 15 لأنه الكائن نفسه. أما object3 فيبقى 10.", 5.5)
    b.vanish(A[2]); code(b, 605, 390, "{value: 15}", 28, "red", anchor="c"); code(b, 760, 390, "object2.value = 15", 30, "green"); code(b, 760, 520, "object3.value = 10", 30, "orange"); b.end()
    b = sc.beat("المعامل == يقارن الهوية: object1 == object2 صحيح، و object1 == object3 خطأ.", 5)
    code(b, 740, 190, "object1 == object2  true", 28, "green"); code(b, 740, 240, "object1 == object3  false", 28, "red"); b.check(1195, 190, 16, w=5); b.cross(1215, 240, 14, w=5); b.end(); return sc

def S_const():
    sc = Scene("const"); b = sc.beat("الربط const لا يمكن توجيهه إلى مكان آخر، لكن الكائن الذي يشير إليه يمكن أن يتغير.", 5)
    title(b, "const والمحتوى", "teal"); code(b, 110, 200, "const score", 38, "blue"); b.arrow((385, 200), (560, 200), color="blue", w=6)
    cell(b, 570, 150, 330, 100, "{visitors: 0, home: 0}", "ink", "lblue", 30)
    b.text(120, 255, "سهم مقفل", 34, "hand", "blue"); b.end()
    b = sc.beat("تغيير خاصية مسموح: score.visitors = 1.", 4)
    code(b, 110, 360, "score.visitors = 1;", 36, "green"); b.check(570, 355, 20); b.end()
    b = sc.beat("إعطاء score كائنًا جديدًا غير مسموح، لأن هذا يحرّك السهم المقفل.", 5)
    code(b, 110, 450, "score = {visitors: 1, home: 1};", 36, "red"); b.cross(810, 445, 24); hand(b, 860, 445, "غير مسموح", 36, "red", mirror=False); b.end(); return sc

def S_corr():
    sc = Scene("corr"); b = sc.beat("هل تسبب البيتزا التحوّل؟ نعدّ كم مرة حدثت كل حالة ثم نحسب معامل فاي.", 5.5)
    title(b, "الارتباط ومعامل فاي", "green")
    x0, y0 = 380, 190
    b.rect(x0, y0, x0 + 400, y0 + 260, color="ink", w=5); b.line((x0 + 200, y0), (x0 + 200, y0 + 260), color="ink", w=4); b.line((x0, y0 + 130), (x0 + 400, y0 + 130), color="ink", w=4)
    hand(b, x0 + 100, y0 - 25, "بلا بيتزا", 30, "grey", anchor="c"); hand(b, x0 + 300, y0 - 25, "بيتزا", 30, "orange", anchor="c")
    hand(b, x0 - 20, y0 + 65, "بلا سنجاب", 30, "grey", anchor="r"); hand(b, x0 - 20, y0 + 195, "سنجاب", 30, "orange", anchor="r")
    for (cx, cy, v) in [(100, 65, "76"), (300, 65, "9"), (100, 195, "4"), (300, 195, "1")]: hand(b, x0 + cx, y0 + cy, v, 64, "ink", anchor="c")
    b.end()
    b = sc.beat("الصيغة: n11 ضرب n00 ناقص n10 ضرب n01، مقسومًا على الجذر التربيعي لحاصل ضرب مجاميع الصفوف والأعمدة الأربعة.", 6)
    hand(b, 90, 520, "phi = (n11 n00 - n10 n01)  /  sqrt( n1.  n0.  n.1  n.0 )", 36, "blue"); b.end()
    b = sc.beat("البسط: 1 ضرب 76 ناقص 4 ضرب 9 يساوي 40. المقام: جذر 5 ضرب 85 ضرب 10 ضرب 80. النتيجة: نحو 0.069، صغيرة جدًا.", 7)
    hand(b, 340, 230, "البسط: 1×76 − 4×9 = 40", 32, "ink", anchor="r", mirror=False); hand(b, 340, 285, "المقام: جذر 340,000", 32, "ink", anchor="r", mirror=False); hand(b, 60, 355, "phi = 0.069", 48, "red"); b.ellipse(200, 352, 150, 36, color="red", w=4, par=True)
    hand(b, 340, 420, "البيتزا: لا علاقة", 34, "green", anchor="r", mirror=False); b.end(); return sc

def S_tablefor():
    sc = Scene("tablefor"); b = sc.beat("في جافاسكربت الجدول مصفوفة مسطّحة من أربعة أرقام، وفهرسها عدد ثنائي من خانتين.", 5.5)
    title(b, "بناء الجدول", "orange")
    xs = [250 + i * 190 for i in range(4)]; vals = [76, 9, 4, 1]; bits = ["00", "01", "10", "11"]; lab = ["no squirrel\nno pizza", "no squirrel\npizza", "squirrel\nno pizza", "squirrel\npizza"]
    for i in range(4): cell(b, xs[i], 220, 170, 110, str(vals[i]), "orange", "yellow", 56)
    for i in range(4): hand(b, xs[i] + 85, 360, bits[i], 44, "red", anchor="c", par=True)
    b.end()
    b = sc.beat("الدالة tableFor تدور على اليوميات: نضيف 1 إلى الفهرس إذا حدث الحدث، و2 إذا تحوّل إلى سنجاب.", 6)
    code(b, 150, 450, "if (entry.events.includes(event)) index += 1;", 28, "ink"); code(b, 150, 500, "if (entry.squirrel) index += 2;", 28, "ink")
    b.fill(xs[1] - 5, 360, xs[1] + 175, 400, "lgreen", par=False, at=0.0); b.end()
    b = sc.beat("ثم تسجّل table[index] += 1 اليومية. وبعد كل اليوميات يعطي tableFor(«pizza») الأرقام 76 و9 و4 و1.", 6)
    code(b, 150, 550, "table[index] += 1;   // -> [76, 9, 4, 1]", 28, "green"); b.end(); return sc

def S_findings():
    sc = Scene("findings"); b = sc.beat("نحسب فاي لكل حدث في اليوميات. معظمها قريب من الصفر.", 4.5)
    title(b, "البحث عن المحفّز", "red")
    data = [("جزر", .014), ("رياضة", .069), ("خبز", -.076), ("بودينغ", -.065), ("عطلة الأسبوع", .137), ("سباغيتي", .243), ("تنظيف الأسنان", -.381), ("فول سوداني", .590)]
    base = 640; y = 150; rows = {}
    b.line((base, 135), (base, 565), color="ink", w=4)
    for i, (n, v) in enumerate(data):
        yy = y + i * 52; hand(b, base - 20 if v > 0 else base + 20, yy + 20, n, 30, "ink", anchor="r" if v > 0 else "l", mirror=False)
        w = abs(v) * 520; x0, x1 = (base, base + w) if v > 0 else (base - w, base)
        col = "lgreen" if v > 0 else "pink"
        rows[n] = (b.fill(x0, yy + 4, x1, yy + 38, col, par=True, dur=0.5), yy)
    b.end()
    b = sc.beat("الفول السوداني يبرز بقيمة 0.59، وتنظيف الأسنان بقيمة −0.38.", 4.5)
    yy = rows["فول سوداني"][1]; b.ellipse(base + 153, yy + 21, 185, 30, color="green", w=5); yy2 = rows["تنظيف الأسنان"][1]; b.ellipse(base - 99, yy2 + 21, 120, 30, color="red", w=5); b.end()
    b = sc.beat("نجمعهما: فول سوداني دون تنظيف الأسنان. قيمة فاي لهذا الحدث 1، تطابق تام.", 5.5)
    hand(b, 930, 200, "فول سوداني", 46, "green"); hand(b, 930, 255, "+ بلا تنظيف أسنان", 46, "red"); hand(b, 930, 330, "phi = 1", 64, "blue"); b.ellipse(1010, 322, 140, 44, color="blue", w=5, par=True); b.end(); return sc

def S_arrmeth():
    sc = Scene("arrmeth"); b = sc.beat("للمصفوفات دوال عند الطرفين: push و pop في النهاية، و unshift و shift في البداية.", 5)
    title(b, "المزيد من دوال المصفوفات", "blue"); xs = [330 + i * 130 for i in range(5)]
    for i in range(5): cell(b, xs[i], 190, 110, 90, str(i), "blue", "lblue", 44)
    b.arrow((200, 150), (300, 220), color="green", w=5); hand(b, 60, 135, "إضافة (unshift)", 28, "green", mirror=False); b.arrow((200, 300), (300, 250), color="red", w=5, par=True); hand(b, 60, 325, "حذف (shift)", 28, "red", mirror=False)
    b.arrow((1010, 150), (950, 220), color="green", w=5); hand(b, 960, 135, "إضافة (push)", 28, "green", mirror=False); hand(b, 960, 325, "حذف (pop)", 28, "red", mirror=False); b.arrow((1000, 300), (950, 250), color="red", w=5, par=True); b.end()
    b = sc.beat("slice تأخذ بداية ونهاية. البداية مشمولة والنهاية مستبعدة: slice(2, 4) تعطي 2 و3.", 6)
    code(b, 120, 440, "[0, 1, 2, 3, 4].slice(2, 4)  // [2, 3]", 32, "ink"); b.rect(xs[2] - 8, 182, xs[3] + 118, 288, color="orange", w=6); b.end()
    b = sc.beat("indexOf تعيد الموضع، أو −1 إذا لم توجد القيمة. و concat تدمج المصفوفات في مصفوفة جديدة.", 5.5)
    code(b, 120, 510, "[1, 2, 3, 2, 1].indexOf(2)  // 1", 28, "blue"); code(b, 120, 560, "[\"a\"].concat([\"b\"])  // [\"a\", \"b\"]", 28, "purple"); b.end(); return sc

def S_strings():
    sc = Scene("strings"); b = sc.beat("النصوص غير قابلة للتغيير، فإسناد خاصية لنص لا يفعل شيئًا. لكن لها دوال مفيدة.", 5)
    title(b, "أدوات النصوص", "teal"); code(b, 110, 160, "kim.age = 88;  kim.age  // undefined", 32, "red"); b.end()
    b = sc.beat("split تقطع النص عند كل مسافة إلى مصفوفة كلمات، و join تعيد لصقها بفاصل آخر.", 6)
    words = ["Secretarybirds", "specialize", "in", "stomping"]; x = 90; cells = []
    for w_ in words:
        wd = text_width(w_, "hand", 34) + 40; cell(b, x, 250, wd, 70, w_, "teal", "lgreen", 34, par=False); x += wd + 20
    code(b, 110, 210, "sentence.split(\" \")", 30, "blue"); code(b, 110, 400, "words.join(\". \")", 30, "purple")
    hand(b, 110, 460, "Secretarybirds. specialize. in. stomping", 38, "green"); b.end()
    b = sc.beat("trim تزيل المسافات من الطرفين، و repeat تكرّر النص، و padStart تحشوه حتى طول معيّن.", 5)
    code(b, 110, 540, "\"  okay \".trim()  // \"okay\"", 28); code(b, 110, 590 - 10, "\"LA\".repeat(3)   // LALALA", 28); b.end(); return sc

def S_rest():
    sc = Scene("rest"); b = sc.beat("معامل rest، أي ثلاث نقاط قبل آخر معامل، يجمع أي عدد من الوسائط في مصفوفة.", 6)
    title(b, "Rest و Spread", "purple"); code(b, 100, 180, "function max(...numbers) { ... }", 34, "ink"); code(b, 100, 240, "max(4, 1, 9, -2)  // 9", 34, "green"); b.end()
    b = sc.beat("النقاط الثلاث نفسها عند الاستدعاء تفرد المصفوفة إلى وسائط منفصلة.", 4.5)
    xs = [260, 400, 540]
    for i, v in enumerate([5, 1, 7]): cell(b, xs[i], 300, 110, 80, str(v), "purple", "lpurple", 46)
    code(b, 100, 340, "numbers", 28, "purple"); b.arrow((300, 395), (300, 450), color="purple", w=5); code(b, 160, 490, "max(...numbers)  =  max(5, 1, 7)  // 7", 32, "ink"); b.end()
    b = sc.beat("وتعمل كذلك داخل المصفوفات والكائنات، وفي الكائن تفوز آخر قيمة.", 5)
    code(b, 100, 555, "[\"will\", ...words, \"understand\"]", 28, "blue"); b.end(); return sc

def S_destr():
    sc = Scene("destr"); b = sc.beat("التفكيك يفتح المصفوفة إلى متغيرات مسمّاة مباشرة في قائمة المعاملات.", 5)
    title(b, "التفكيك و ?.", "orange"); code(b, 100, 170, "function phi([n00, n01, n10, n11]) {...}", 32, "ink")
    xs = [240, 380, 520, 660]; names = ["n00", "n01", "n10", "n11"]
    for i, v in enumerate([76, 9, 4, 1]): cell(b, xs[i], 250, 110, 70, str(v), "orange", "yellow", 40)
    for i in range(4): b.arrow((xs[i] + 55, 395), (xs[i] + 55, 330), color="orange", w=4); hand(b, xs[i] + 55, 425, names[i], 34, "orange", anchor="c", par=True)
    b.end()
    b = sc.beat("الأقواس المعقوفة تفعل الشيء نفسه مع الكائنات: let {name} تأخذ الخاصية name.", 4.5)
    code(b, 100, 500, "let {name} = {name: \"Faraji\", age: 23};", 30, "ink"); hand(b, 100, 555, "قيمة name هي Faraji", 36, "green"); b.end()
    b = sc.beat("و a?.b تعني a.b ما لم تكن a تساوي null أو undefined، فعندها نحصل ببساطة على undefined.", 5.5)
    code(b, 780, 250, "object.address?.city", 32, "blue"); hand(b, 1230, 310, "فيه عنوان -> Toronto", 30, "green", anchor="r", mirror=False); hand(b, 1230, 360, "بلا عنوان -> undefined", 30, "red", anchor="r", mirror=False); b.end(); return sc

def S_math():
    sc = Scene("math"); b = sc.beat("كائن Math حيّز أسماء لأدوات الأرقام، فلا تلوّث أسماء مثل max النطاق العام.", 5)
    title(b, "كائن Math", "green")
    hand(b, 100, 170, "Math.max   Math.min   Math.sqrt   Math.PI", 38, "ink"); b.end()
    b = sc.beat("Math.random تعطي رقمًا من 0 حتى 1 دون أن تصل إليه.", 4.5)
    b.arrow((140, 300), (1140, 300), color="ink", w=5); hand(b, 130, 350, "0", 38, "blue"); hand(b, 1080, 350, "1 (مستبعد)", 34, "blue", anchor="r", mirror=False)
    b.path([ellipse_pts(1140, 300, 8, 8)], color="red", w=4); dot(b, 520, 300, 8, "green"); hand(b, 520, 255, "0.37", 34, "green", anchor="c"); b.end()
    b = sc.beat("اضرب في 10 وقرّب للأسفل بـ Math.floor فيصبح كل عدد صحيح من 0 إلى 9 متساوي الاحتمال.", 5.5)
    code(b, 130, 410, "Math.floor(Math.random() * 10)", 34, "ink"); hand(b, 130, 465, "0.37 x 10 = 3.7  ->  3", 36, "orange")
    for i in range(10): cell(b, 130 + i * 68, 505, 60, 50, str(i), "green", "lgreen", 30, par=(i > 0))
    b.end(); return sc

def S_json():
    sc = Scene("json"); b = sc.beat("تعيش الكائنات في الذاكرة كشبكة من العناوين. لحفظها أو إرسالها نحوّلها إلى نص مسطّح: JSON.", 5.5)
    title(b, "JSON", "blue")
    cell(b, 90, 230, 350, 110, "{squirrel: false, ...}", "ink", "lblue", 30); hand(b, 440, 200, "كائن في الذاكرة", 28, "grey", anchor="r", mirror=False); b.end()
    b = sc.beat("JSON.stringify يحوّل القيمة إلى نص، و JSON.parse يعيد النص إلى القيمة.", 5.5)
    b.arrow((460, 260), (800, 260), color="blue", w=6); code(b, 500, 225, "JSON.stringify", 30, "blue", anchor="l")
    cell(b, 810, 220, 400, 100, "{\"squirrel\":false}", "ink", "yellow", 30); hand(b, 1210, 200, "نص مسطّح", 28, "grey", anchor="r", mirror=False)
    b.carrow((1000, 340), (900, 430), (500, 430), (300, 345), color="green", w=6); code(b, 540, 470, "JSON.parse", 30, "green", anchor="l"); b.end()
    b = sc.beat("القواعد: أسماء الخصائص بين علامتي اقتباس مزدوجتين، وبيانات بسيطة فقط، ولا تعليقات.", 5)
    hand(b, 640, 560, "علامات اقتباس مزدوجة - بيانات بسيطة فقط - بلا تعليقات", 40, "red", anchor="c"); b.end(); return sc

def S_recap():
    sc = Scene("recap"); b = sc.beat("في الخلاصة: المصفوفات تحمل تسلسلات بالأرقام، والكائنات تحمل قيمًا بالأسماء، وكلاهما قابل للتغيير.", 5.5)
    title(b, "الخلاصة", "blue")
    items = ["المصفوفات: تسلسلات بالفهرس، يبدأ من 0", "الكائنات: قيم بأسماء الخصائص", "النقطة تستخدم الاسم، والأقواس تحسب تعبيرًا",
             "== تقارن الهوية، و const تقفل الربط فقط", "Spread و rest والتفكيك و ?. و JSON"]
    for i, s in enumerate(items):
        y = 160 + i * 72; b.check(1170, y, 18, w=7); hand(b, 1125, y, s, 40, "ink", anchor="r", mirror=False)
    b.end()
    b = sc.beat("الدوال المساعدة الصغيرة تحوّل البيانات الخام إلى فهم. والآن تدرّب بالتمارين!", 4.5)
    t = b.text(640, 535, "واصل التجربة!", 90, "head", "orange", anchor="c"); b.end(); return sc

SCENES = [S_title, S_problem, S_arrays, S_props, S_methods, S_objects, S_mutable, S_const, S_corr, S_tablefor, S_findings, S_arrmeth, S_strings, S_rest, S_destr, S_math, S_json, S_recap]
