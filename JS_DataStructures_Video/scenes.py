from wb import *

TOP = 62
def title(b, s, color="blue"):
    t = b.text(60, TOP, s, 74, "head", color); b.under(60, 60 + t.w + 10, TOP + 44, color=color, w=5, par=True)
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
    sc = Scene("title"); b = sc.beat("JavaScript data structures: how to group values with arrays and objects.", 4.0)
    t = b.text(640, 230, "Objects & Arrays", 150, "head", "blue", anchor="c"); b.under(640 - t.w / 2, 640 + t.w / 2, 325, color="orange", w=7)
    hand(b, 640, 370, "JavaScript data structures", 46, "ink", anchor="c")
    squirrel(b, 1020, 500, 1.2); octopus(b, 250, 480, 1.4)
    for i in range(6): tentacle(b, 250 - 55 + i * 22, 540, 250 - 100 + i * 40, 600, bend=14 * (1 if i % 2 else -1), w=5, par=(i > 0))
    b.end(); return sc

def S_problem():
    sc = Scene("problem"); b = sc.beat("Meet Jacques. Some evenings he turns into a squirrel. He wants to find out why.", 5)
    title(b, "The weresquirrel", "orange"); squirrel(b, 960, 330, 1.7)
    hand(b, 120, 190, "Every evening, 8 - 10 pm ...", 44); hand(b, 120, 255, "he changes form!", 44, "red")
    b.end()
    b = sc.beat("So he keeps a daily log: what he did, and whether he changed form.", 4)
    b.rect(110, 340, 640, 560, color="ink", w=4); hand(b, 140, 380, "Day 1", 36, "blue"); hand(b, 140, 430, "work, touched tree, pizza, running", 32)
    hand(b, 140, 485, "turned into a squirrel?  no", 32, "green"); b.line((110, 405), (640, 405), color="grey", w=3, amp=1)
    b.end()
    b = sc.beat("He needs a data structure to hold all of that. Arrays and objects are the tools.", 4)
    t = b.text(840, 540, "?", 150, "head", "purple", anchor="c"); b.ellipse(840, 530, 90, 85, color="purple", w=5, par=True)
    b.end(); return sc

def S_arrays():
    sc = Scene("arrays"); b = sc.beat("An array is a list of values in square brackets, separated by commas.", 4)
    title(b, "Arrays", "blue"); code(b, 90, 150, "let listOfNumbers = [2, 3, 5, 7, 11];", 34, "ink")
    vals = [2, 3, 5, 7, 11]; xs = [220 + i * 150 for i in range(5)]; boxes = []
    for i, v in enumerate(vals): boxes.append(cell(b, xs[i], 240, 130, 100, str(v), "blue", "lblue" if i != 2 else None, 56))
    for i in range(5): hand(b, xs[i] + 65, 380, str(i), 40, "red", anchor="c", par=True)
    hand(b, 90, 290, "value", 36, "grey"); hand(b, 90, 385, "index", 36, "red"); b.end()
    b = sc.beat("Square brackets after an expression look up the element at that index. listOfNumbers[2] is 5.", 4)
    code(b, 300, 470, "listOfNumbers[2]", 36, "blue"); b.arrow((470, 438), (xs[2] + 65, 350), color="blue", w=5)
    b.fill(xs[2], 240, xs[2] + 130, 340, "yellow", par=True); code(b, 720, 470, "// 5", 36, "green"); b.end()
    b = sc.beat("Counting starts at zero. Think of the index as the number of items to skip from the start.", 4.5)
    b.arrow((xs[0] + 65, 215), (xs[0] + 65, 238), color="orange", w=5); hand(b, xs[0] + 65, 195, "skip 0", 32, "orange", anchor="c")
    b.arrow((xs[3] + 65, 215), (xs[3] + 65, 238), color="orange", w=5); hand(b, xs[3] + 65, 195, "skip 3", 32, "orange", anchor="c")
    code(b, 260, 540, "listOfNumbers.length  // 5", 32, "purple"); b.end(); return sc

def S_props():
    sc = Scene("props"); b = sc.beat("Almost every value has properties. You read them with a dot or with square brackets.", 4.5)
    title(b, "Properties", "teal")
    b.rect(90, 150, 600, 420, color="blue", w=4); b.rect(680, 150, 1190, 420, color="green", w=4)
    code(b, 345, 200, "value.x", 44, "blue", anchor="c"); code(b, 935, 200, "value[x]", 44, "green", anchor="c"); b.end()
    b = sc.beat("With a dot, the word after it is the literal property name: x.", 4)
    hand(b, 120, 290, "looks for a property", 34); hand(b, 120, 340, "literally named \"x\"", 34, "blue"); b.fill(120, 322, 400, 368, "lblue", par=True); b.end()
    b = sc.beat("With brackets, the expression is evaluated first. If x holds \"color\", you get value.color.", 5)
    code(b, 710, 270, "let x = \"color\";", 30); hand(b, 710, 330, "x is evaluated ->", 34); code(b, 710, 385, "value[\"color\"]", 34, "green"); b.end()
    b = sc.beat("The exceptions are null and undefined: asking them for a property is an error.", 4.5)
    code(b, 90, 500, "null.length;", 38, "ink"); b.arrow((390, 500), (500, 500), color="red", w=5)
    hand(b, 520, 500, "TypeError: null has no properties", 36, "red"); b.cross(1130, 500, 22); b.end(); return sc

def S_methods():
    sc = Scene("methods"); b = sc.beat("Properties that hold functions are called methods. A string has toUpperCase.", 4.5)
    title(b, "Methods and stacks", "purple"); code(b, 90, 160, "\"Doh\".toUpperCase()", 40, "ink"); b.arrow((600, 160), (720, 160), color="purple", w=5); code(b, 750, 160, "\"DOH\"", 40, "green"); b.end()
    b = sc.beat("An array has push and pop. Push adds to the end; pop removes the last value and returns it.", 5)
    base = [(1, "lblue"), (2, "lblue"), (3, "lblue")]; stack = []
    for i, (v, fc) in enumerate(base):
        stack.append(cell(b, 560, 500 - i * 80, 150, 70, str(v), "blue", fc, 44))
    code(b, 90, 300, "sequence.push(4)", 34, "orange"); stack.append(cell(b, 560, 500 - 3 * 80, 150, 70, "4", "orange", "yellow", 44))
    code(b, 90, 360, "sequence.push(5)", 34, "orange"); five = cell(b, 560, 500 - 4 * 80, 150, 70, "5", "orange", "yellow", 44)
    b.end()
    b = sc.beat("Pop takes the last one back out: 5. Last in, first out. That is a stack.", 4.5)
    code(b, 90, 420, "sequence.pop()  // 5", 34, "red")
    for e in five:
        if e: b.move(e, 360, -30, 0.7, at=b.cur - b.start);
    b.arrow((740, 150), (900, 120), color="red", w=5, at=0.2);
    for e in five:
        if e: b.vanish(e)
    hand(b, 930, 120, "returns 5", 36, "red"); b.end(); return sc

def S_objects():
    sc = Scene("objects"); b = sc.beat("An object groups named values. Picture an octopus: every tentacle has a name written on it.", 5)
    title(b, "Objects", "purple"); octopus(b, 330, 300, 2.3)
    b.end()
    b = sc.beat("Write properties inside braces: squirrel is false, events is an array of strings.", 5)
    code(b, 90, 150, "let day1 = { squirrel: false, events: [\"work\", \"pizza\"] };", 30, "ink", at=0)
    t1 = tentacle(b, 380, 340, 700, 250, bend=60, par=True); l1 = code(b, 710, 250, "squirrel: false", 34, "ink")
    t2 = tentacle(b, 360, 390, 700, 390, bend=60); l2 = code(b, 710, 390, "events: [\"work\", \"pizza\"]", 34, "ink"); b.end()
    b = sc.beat("Assigning a new property grows another tentacle. Reading one that does not exist gives undefined.", 5)
    t3 = tentacle(b, 330, 395, 700, 480, bend=40, color="green"); l3 = code(b, 710, 480, "wolf: false", 34, "green"); b.end()
    b = sc.beat("The delete operator cuts a tentacle off. After that, the in operator says the property is gone.", 5)
    b.cross(680, 480, 20); b.vanish(t3); b.vanish(l3); code(b, 90, 560, "delete day1.wolf;  \"wolf\" in day1  // false", 28, "red"); b.end(); return sc

def S_mutable():
    sc = Scene("mutable"); b = sc.beat("Numbers, strings and Booleans are immutable. A string \"cat\" can never be changed into \"rat\".", 5)
    title(b, "Mutability", "red"); code(b, 110, 190, "\"cat\"", 54, "ink"); b.arrow((330, 190), (520, 190), color="red", w=5); code(b, 540, 190, "\"rat\"", 54, "grey"); b.cross(425, 190, 26); b.end()
    b = sc.beat("Objects are different. Two bindings can grasp the same object, or two separate objects can look identical.", 5.5)
    code(b, 110, 330, "object1", 32, "blue"); code(b, 110, 410, "object2", 32, "green"); code(b, 110, 500, "object3", 32, "orange")
    A = cell(b, 500, 340, 210, 100, "{value: 10}", "ink", "lblue", 34)
    b.arrow((290, 330), (495, 370), color="blue", w=5); b.arrow((290, 410), (495, 410), color="green", w=5)
    Bc = cell(b, 500, 470, 210, 100, "{value: 10}", "ink", "pink", 34); b.arrow((290, 500), (495, 520), color="orange", w=5); b.end()
    b = sc.beat("Change object1.value to 15 and object2 sees 15, because it is the same object. object3 stays 10.", 5.5)
    b.vanish(A[2]); code(b, 605, 390, "{value: 15}", 28, "red", anchor="c"); code(b, 760, 390, "object2.value = 15", 30, "green"); code(b, 760, 520, "object3.value = 10", 30, "orange"); b.end()
    b = sc.beat("The == operator compares identity: object1 == object2 is true, object1 == object3 is false.", 5)
    code(b, 740, 190, "object1 == object2  true", 28, "green"); code(b, 740, 240, "object1 == object3  false", 28, "red"); b.check(1195, 190, 16, w=5); b.cross(1215, 240, 14, w=5); b.end(); return sc

def S_const():
    sc = Scene("const"); b = sc.beat("A const binding cannot be pointed somewhere else, but the object it points at can still change.", 5)
    title(b, "const and contents", "teal"); code(b, 110, 200, "const score", 38, "blue"); b.arrow((385, 200), (560, 200), color="blue", w=6)
    cell(b, 570, 150, 330, 100, "{visitors: 0, home: 0}", "ink", "lblue", 30)
    b.text(120, 255, "locked arrow", 34, "hand", "blue"); b.end()
    b = sc.beat("Changing a property is fine: score.visitors = 1.", 4)
    code(b, 110, 360, "score.visitors = 1;", 36, "green"); b.check(570, 355, 20); b.end()
    b = sc.beat("Giving score a brand-new object is not allowed. That would move the locked arrow.", 5)
    code(b, 110, 450, "score = {visitors: 1, home: 1};", 36, "red"); b.cross(810, 445, 24); hand(b, 860, 445, "not allowed", 36, "red"); b.end(); return sc

def S_corr():
    sc = Scene("corr"); b = sc.beat("Does eating pizza trigger the change? Count how often each combination happened and compute the phi coefficient.", 5.5)
    title(b, "Correlation with phi", "green")
    x0, y0 = 380, 190
    b.rect(x0, y0, x0 + 400, y0 + 260, color="ink", w=5); b.line((x0 + 200, y0), (x0 + 200, y0 + 260), color="ink", w=4); b.line((x0, y0 + 130), (x0 + 400, y0 + 130), color="ink", w=4)
    hand(b, x0 + 100, y0 - 25, "no pizza", 30, "grey", anchor="c"); hand(b, x0 + 300, y0 - 25, "pizza", 30, "orange", anchor="c")
    hand(b, x0 - 20, y0 + 65, "no squirrel", 30, "grey", anchor="r"); hand(b, x0 - 20, y0 + 195, "squirrel", 30, "orange", anchor="r")
    for (cx, cy, v) in [(100, 65, "76"), (300, 65, "9"), (100, 195, "4"), (300, 195, "1")]: hand(b, x0 + cx, y0 + cy, v, 64, "ink", anchor="c")
    b.end()
    b = sc.beat("The formula: n11 times n00 minus n10 times n01, divided by the square root of the four row and column sums.", 6)
    hand(b, 90, 520, "phi = (n11 n00 - n10 n01)  /  sqrt( n1.  n0.  n.1  n.0 )", 36, "blue"); b.end()
    b = sc.beat("Top: 1 times 76 minus 4 times 9 is 40. Bottom: square root of 5 times 85 times 10 times 80. Result: about 0.069, tiny.", 7)
    hand(b, 860, 230, "top: 1x76 - 4x9 = 40", 32, "ink"); hand(b, 860, 285, "bottom: sqrt(340,000)", 32, "ink"); hand(b, 860, 355, "phi = 0.069", 48, "red"); b.ellipse(1010, 352, 150, 36, color="red", w=4, par=True)
    hand(b, 860, 420, "pizza: no link", 34, "green"); b.end(); return sc

def S_tablefor():
    sc = Scene("tablefor"); b = sc.beat("In JavaScript the table is a flat array of four numbers, and its index is a two-bit binary number.", 5.5)
    title(b, "Building the table", "orange")
    xs = [250 + i * 190 for i in range(4)]; vals = [76, 9, 4, 1]; bits = ["00", "01", "10", "11"]; lab = ["no squirrel\nno pizza", "no squirrel\npizza", "squirrel\nno pizza", "squirrel\npizza"]
    for i in range(4): cell(b, xs[i], 220, 170, 110, str(vals[i]), "orange", "yellow", 56)
    for i in range(4): hand(b, xs[i] + 85, 360, bits[i], 44, "red", anchor="c", par=True)
    b.end()
    b = sc.beat("tableFor loops over the journal. Add 1 to the index if the event happened, and 2 if he turned into a squirrel.", 6)
    code(b, 150, 450, "if (entry.events.includes(event)) index += 1;", 28, "ink"); code(b, 150, 500, "if (entry.squirrel) index += 2;", 28, "ink")
    b.fill(xs[1] - 5, 360, xs[1] + 175, 400, "lgreen", par=False, at=0.0); b.end()
    b = sc.beat("Then table[index] += 1 tallies the entry. After the whole journal, tableFor(\"pizza\") gives 76, 9, 4, 1.", 6)
    code(b, 150, 550, "table[index] += 1;   // -> [76, 9, 4, 1]", 28, "green"); b.end(); return sc

def S_findings():
    sc = Scene("findings"); b = sc.beat("Now compute phi for every event in the journal. Most are close to zero.", 4.5)
    title(b, "Finding the trigger", "red")
    data = [("carrot", .014), ("exercise", .069), ("bread", -.076), ("pudding", -.065), ("weekend", .137), ("spaghetti", .243), ("brushed teeth", -.381), ("peanuts", .590)]
    base = 640; y = 150; rows = {}
    b.line((base, 135), (base, 565), color="ink", w=4)
    for i, (n, v) in enumerate(data):
        yy = y + i * 52; hand(b, base - 20 if v > 0 else base + 20, yy + 20, n, 30, "ink", anchor="r" if v > 0 else "l")
        w = abs(v) * 520; x0, x1 = (base, base + w) if v > 0 else (base - w, base)
        col = "lgreen" if v > 0 else "pink"
        rows[n] = (b.fill(x0, yy + 4, x1, yy + 38, col, par=True, dur=0.5), yy)
    b.end()
    b = sc.beat("Peanuts stand out with 0.59, and brushing teeth with minus 0.38.", 4.5)
    yy = rows["peanuts"][1]; b.ellipse(base + 153, yy + 21, 185, 30, color="green", w=5); yy2 = rows["brushed teeth"][1]; b.ellipse(base - 99, yy2 + 21, 120, 30, color="red", w=5); b.end()
    b = sc.beat("Combine them: peanuts and no tooth brushing. For that event phi is 1, a perfect match.", 5.5)
    hand(b, 930, 200, "peanuts", 46, "green"); hand(b, 930, 255, "+ no brushing", 46, "red"); hand(b, 930, 330, "phi = 1", 64, "blue"); b.ellipse(1010, 322, 140, 44, color="blue", w=5, par=True); b.end(); return sc

def S_arrmeth():
    sc = Scene("arrmeth"); b = sc.beat("Arrays have methods at both ends: push and pop at the end, unshift and shift at the start.", 5)
    title(b, "More array methods", "blue"); xs = [330 + i * 130 for i in range(5)]
    for i in range(5): cell(b, xs[i], 190, 110, 90, str(i), "blue", "lblue", 44)
    b.arrow((200, 150), (300, 220), color="green", w=5); hand(b, 60, 135, "unshift (add)", 28, "green"); b.arrow((200, 300), (300, 250), color="red", w=5, par=True); hand(b, 60, 325, "shift (remove)", 28, "red")
    b.arrow((1010, 150), (950, 220), color="green", w=5); hand(b, 960, 135, "push (add)", 28, "green"); hand(b, 960, 325, "pop (remove)", 28, "red"); b.arrow((1000, 300), (950, 250), color="red", w=5, par=True); b.end()
    b = sc.beat("slice takes a start and an end. The start is included and the end is left out: slice(2, 4) gives 2 and 3.", 6)
    code(b, 120, 440, "[0, 1, 2, 3, 4].slice(2, 4)  // [2, 3]", 32, "ink"); b.rect(xs[2] - 8, 182, xs[3] + 118, 288, color="orange", w=6); b.end()
    b = sc.beat("indexOf returns the position, or minus 1 if the value is missing. concat joins arrays into a new one.", 5.5)
    code(b, 120, 510, "[1, 2, 3, 2, 1].indexOf(2)  // 1", 28, "blue"); code(b, 120, 560, "[\"a\"].concat([\"b\"])  // [\"a\", \"b\"]", 28, "purple"); b.end(); return sc

def S_strings():
    sc = Scene("strings"); b = sc.beat("Strings are immutable, so setting a property on one does nothing. But they have useful methods.", 5)
    title(b, "String tools", "teal"); code(b, 110, 160, "kim.age = 88;  kim.age  // undefined", 32, "red"); b.end()
    b = sc.beat("split cuts a string at every space into an array of words, and join glues them back with another separator.", 6)
    words = ["Secretarybirds", "specialize", "in", "stomping"]; x = 90; cells = []
    for w_ in words:
        wd = text_width(w_, "hand", 34) + 40; cell(b, x, 250, wd, 70, w_, "teal", "lgreen", 34, par=False); x += wd + 20
    code(b, 110, 210, "sentence.split(\" \")", 30, "blue"); code(b, 110, 400, "words.join(\". \")", 30, "purple")
    hand(b, 110, 460, "Secretarybirds. specialize. in. stomping", 38, "green"); b.end()
    b = sc.beat("trim removes spaces at both ends, repeat copies a string, and padStart pads it to a length.", 5)
    code(b, 110, 540, "\"  okay \".trim()  // \"okay\"", 28); code(b, 110, 590 - 10, "\"LA\".repeat(3)   // LALALA", 28); b.end(); return sc

def S_rest():
    sc = Scene("rest"); b = sc.beat("A rest parameter, three dots before the last parameter, collects any number of arguments into an array.", 6)
    title(b, "Rest and spread", "purple"); code(b, 100, 180, "function max(...numbers) { ... }", 34, "ink"); code(b, 100, 240, "max(4, 1, 9, -2)  // 9", 34, "green"); b.end()
    b = sc.beat("The same dots in a call spread an array out into separate arguments.", 4.5)
    xs = [260, 400, 540]
    for i, v in enumerate([5, 1, 7]): cell(b, xs[i], 300, 110, 80, str(v), "purple", "lpurple", 46)
    code(b, 100, 340, "numbers", 28, "purple"); b.arrow((300, 395), (300, 450), color="purple", w=5); code(b, 160, 490, "max(...numbers)  =  max(5, 1, 7)  // 7", 32, "ink"); b.end()
    b = sc.beat("It also works inside arrays and objects, and in an object the last value wins.", 5)
    code(b, 100, 555, "[\"will\", ...words, \"understand\"]", 28, "blue"); b.end(); return sc

def S_destr():
    sc = Scene("destr"); b = sc.beat("Destructuring unpacks an array into named bindings right in the parameter list.", 5)
    title(b, "Destructuring and ?.", "orange"); code(b, 100, 170, "function phi([n00, n01, n10, n11]) {...}", 32, "ink")
    xs = [240, 380, 520, 660]; names = ["n00", "n01", "n10", "n11"]
    for i, v in enumerate([76, 9, 4, 1]): cell(b, xs[i], 250, 110, 70, str(v), "orange", "yellow", 40)
    for i in range(4): b.arrow((xs[i] + 55, 395), (xs[i] + 55, 330), color="orange", w=4); hand(b, xs[i] + 55, 425, names[i], 34, "orange", anchor="c", par=True)
    b.end()
    b = sc.beat("Braces do the same for objects: let name equals the name property.", 4.5)
    code(b, 100, 500, "let {name} = {name: \"Faraji\", age: 23};", 30, "ink"); hand(b, 100, 555, "name is \"Faraji\"", 36, "green"); b.end()
    b = sc.beat("And a?.b means a.b, unless a is null or undefined, in which case you simply get undefined.", 5.5)
    code(b, 780, 250, "object.address?.city", 32, "blue"); hand(b, 780, 310, "has address -> \"Toronto\"", 30, "green"); hand(b, 780, 360, "no address  -> undefined", 30, "red"); b.end(); return sc

def S_math():
    sc = Scene("math"); b = sc.beat("The Math object is a namespace of number tools, so names like max do not pollute the global scope.", 5)
    title(b, "The Math object", "green")
    hand(b, 100, 170, "Math.max   Math.min   Math.sqrt   Math.PI", 38, "ink"); b.end()
    b = sc.beat("Math.random gives a number from 0 up to, but not including, 1.", 4.5)
    b.arrow((140, 300), (1140, 300), color="ink", w=5); hand(b, 130, 350, "0", 38, "blue"); hand(b, 1080, 350, "1 (excluded)", 34, "blue", anchor="r")
    b.path([ellipse_pts(1140, 300, 8, 8)], color="red", w=4); dot(b, 520, 300, 8, "green"); hand(b, 520, 255, "0.37", 34, "green", anchor="c"); b.end()
    b = sc.beat("Multiply by 10 and round down with Math.floor, and every whole number from 0 to 9 is equally likely.", 5.5)
    code(b, 130, 410, "Math.floor(Math.random() * 10)", 34, "ink"); hand(b, 130, 465, "0.37 x 10 = 3.7  ->  3", 36, "orange")
    for i in range(10): cell(b, 130 + i * 68, 505, 60, 50, str(i), "green", "lgreen", 30, par=(i > 0))
    b.end(); return sc

def S_json():
    sc = Scene("json"); b = sc.beat("Objects live in memory as tangles of addresses. To save or send them, serialize them into a flat string: JSON.", 5.5)
    title(b, "JSON", "blue")
    cell(b, 90, 230, 350, 110, "{squirrel: false, ...}", "ink", "lblue", 30); hand(b, 90, 200, "object in memory", 28, "grey"); b.end()
    b = sc.beat("JSON.stringify turns a value into a string, and JSON.parse turns that string back into the value.", 5.5)
    b.arrow((460, 260), (800, 260), color="blue", w=6); code(b, 500, 225, "JSON.stringify", 30, "blue", anchor="l")
    cell(b, 810, 220, 400, 100, "{\"squirrel\":false}", "ink", "yellow", 30); hand(b, 810, 200, "flat string", 28, "grey")
    b.carrow((1000, 340), (900, 430), (500, 430), (300, 345), color="green", w=6); code(b, 540, 470, "JSON.parse", 30, "green", anchor="l"); b.end()
    b = sc.beat("The rules: property names in double quotes, only simple data, and no comments.", 5)
    hand(b, 100, 560, "double quotes  -  simple data only  -  no comments", 40, "red"); b.end(); return sc

def S_recap():
    sc = Scene("recap"); b = sc.beat("To recap: arrays hold sequences by number, objects hold values by name, and both can change.", 5.5)
    title(b, "Recap", "blue")
    items = ["Arrays: sequences by index, starting at 0", "Objects: values by property name", "Dot uses the name; brackets evaluate an expression",
             "== compares identity, const locks the binding only", "Spread, rest, destructuring, ?. and JSON"]
    for i, s in enumerate(items):
        y = 160 + i * 72; b.check(110, y, 18, w=7); hand(b, 150, y, s, 42, "ink")
    b.end()
    b = sc.beat("Small helper functions turn raw data into insight. Now go practice with the exercises!", 4.5)
    t = b.text(640, 535, "Keep experimenting!", 90, "head", "orange", anchor="c"); b.end(); return sc

SCENES = [S_title, S_problem, S_arrays, S_props, S_methods, S_objects, S_mutable, S_const, S_corr, S_tablefor, S_findings, S_arrmeth, S_strings, S_rest, S_destr, S_math, S_json, S_recap]
