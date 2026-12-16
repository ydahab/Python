module.exports = {
  n: 1, file: "JS_Data_Structures.pptx", short: "Objects and Arrays",
  slides: [
    ["title", { title: "Data Structures: Objects and Arrays", subtitle: "Grouping values, searching data, and working with arrays, strings, JSON and Math", meta: "Beginner to intermediate  |  Based on the chapter \"Data Structures: Objects and Arrays\" (Eloquent JavaScript)" }],
    ["objectives", { items: [
      "Store sequences of values in arrays and collections of named values in objects",
      "Access properties with dot and bracket notation and call methods like push, pop and slice",
      "Explain mutability, identity and why == compares objects by identity",
      "Compute a correlation (phi coefficient) from journal data using loops and helper functions",
      "Use spread, rest, destructuring, optional access and JSON in everyday code" ] }],
    ["table", { title: "Roadmap", cols: ["Part", "Topics", "Key idea"], colW: [2.8, 5.4, 3.93], rows: [
      ["1. Datasets", "Arrays, indexes, properties, methods", "Values grouped in sequences"],
      ["2. Objects", "Braces, delete, in, Object.keys", "Named properties, like octopus tentacles"],
      ["3. Mutability", "Identity, const, ==", "Same value versus same contents"],
      ["4. The lycanthrope's log", "Journal, phi, tableFor", "Turn data into a correlation"],
      ["5. Array and string tools", "Loops, slice, concat, split", "A rich toolbox of methods"],
      ["6. Modern syntax", "Rest, spread, destructuring, ?.", "Compact ways to move data around"],
      ["7. Math and JSON", "Math object, serialization", "Utilities and storing data"] ], rowH: 0.62, fs: 16 }],

    ["section", { n: 1, title: "The weresquirrel", sub: "A story that needs a data structure" }],
    ["bullets", { title: "Jacques and the squirrel problem", items: [
      ["The condition.", "Every now and then, usually between 8 p.m. and 10 p.m., Jacques transforms into a small furry rodent with a bushy tail."],
      ["The suspicion.", "The irregular transformations suggest a trigger. Avoiding oak trees did not solve the problem."],
      ["The method.", "He keeps a daily log of everything he does and whether he changed form."],
      ["The first need.", "A data structure to store this information."] ],
      why: "The chapter introduces each concept as it applies to this more or less realistic problem.", whyHead: "Learning by example", whyH: 2.6 }],
    ["section", { n: 2, title: "Datasets and properties", sub: "Arrays, indexes and property access" }],
    ["bullets", { title: "Why not use a string?", items: [
      ["The idea.", "To represent the numbers 2, 3, 5, 7 and 11 we could store the string \"2 3 5 7 11\"."],
      ["The cost.", "We would then have to extract the digits and convert them back to numbers to access them."],
      ["The better way.", "JavaScript has a data type for sequences of values: the array, a list of values between square brackets separated by commas."] ],
      why: "Pick a representation that makes the data easy to use.", whyHead: "Design tip", whyH: 2.4 }],
    ["code", { title: "Arrays and indexes", code: "let listOfNumbers = [2, 3, 5, 7, 11];\nconsole.log(listOfNumbers[2]);\n// → 5\nconsole.log(listOfNumbers[0]);\n// → 2\nconsole.log(listOfNumbers[2 - 1]);\n// → 3", out: "5\n2\n3", note: { head: "Square brackets", text: "Brackets after an expression look up the element at the index given by the expression inside them." } }],
    ["bullets", { title: "Zero-based counting", items: [
      ["First index.", "The first index of an array is zero, not one."],
      ["Tradition.", "Zero-based counting has a long tradition in technology and in some ways makes a lot of sense."],
      ["Mental model.", "Think of the index as the number of items to skip, counting from the start of the array."] ],
      why: "listOfNumbers[0] is the first element because we skip zero items.", whyHead: "Remember", whyH: 2.2 }],
    ["bullets", { title: "Properties", items: [
      ["Examples seen.", "myString.length and Math.max access a property of some value."],
      ["Almost everything.", "Almost all JavaScript values have properties. The exceptions are null and undefined."],
      ["The error.", "Accessing a property on null or undefined throws a TypeError: null has no properties."] ],
      why: "Two nonvalues cannot be asked for properties.", whyHead: "Careful", whyH: 2.2 }],
    ["compare", { title: "Dot versus square brackets", h: 3.6, cols: [
      { head: "value.x", items: ["The word after the dot is the literal property name", "Only works with names that look like binding names", "Example: value.color"] },
      { head: "value[x]", items: ["The expression in brackets is evaluated", "Its result is converted to a string and used as the name", "Examples: value[i], value[\"John Doe\"]"] } ],
      note: "Property names are strings. Names such as 2 or John Doe need brackets. Array elements are stored as properties with numbers as names, so you use brackets.", noteHead: "Rule" }],
    ["bullets", { title: "Array length", items: [
      ["Count.", "Like strings, arrays have a length property that tells how many elements the array has."],
      ["Storage.", "Elements are stored as the array's properties, using numbers as property names."],
      ["Dot notation.", "You cannot use dot notation with numbers, so you use a binding that holds the index."] ],
      why: "list.length is the number of elements, not the last index.", whyHead: "Careful", whyH: 2.2 }],

    ["section", { n: 3, title: "Methods", sub: "Properties that hold functions" }],
    ["code", { title: "A string method", code: "let doh = \"Doh\";\nconsole.log(typeof doh.toUpperCase);\n// → function\nconsole.log(doh.toUpperCase());\n// → DOH", out: "function\nDOH", note: { head: "toUpperCase", text: "Every string has a toUpperCase property. When called, it returns a copy with all letters in uppercase. There is also toLowerCase." } }],
    ["bullets", { title: "What is a method?", items: [
      ["Definition.", "Properties that contain functions are generally called methods of the value they belong to."],
      ["Example.", "toUpperCase is a method of a string."],
      ["Access.", "Even without arguments, the function somehow has access to the string \"Doh\", the value whose property we called. Chapter 6 explains how."] ],
      why: "A method is a function that lives in a property and usually acts on the value that owns it.", whyHead: "Summary", whyH: 2.6 }],
    ["code", { title: "push and pop", code: "let sequence = [1, 2, 3];\nsequence.push(4);\nsequence.push(5);\nconsole.log(sequence);\n// → [1, 2, 3, 4, 5]\nconsole.log(sequence.pop());\n// → 5\nconsole.log(sequence);\n// → [1, 2, 3, 4]", note: { head: "End of the array", text: "push adds values to the end. pop removes the last value and returns it." } }],
    ["bullets", { title: "Stacks", items: [
      ["Definition.", "A stack is a data structure that lets you push values in and pop them out in the opposite order: last added, first removed."],
      ["Common.", "Stacks are common in programming."],
      ["Example.", "The function call stack from the previous chapter is an instance of the same idea."] ],
      why: "Push and pop are the traditional (somewhat silly) names for stack operations.", whyHead: "Names", whyH: 2.2 }],

    ["section", { n: 4, title: "Objects", sub: "Arbitrary collections of properties" }],
    ["bullets", { title: "Why objects?", items: [
      ["The need.", "Each journal entry needs a list of activities and a Boolean that tells whether Jacques turned into a squirrel."],
      ["The wish.", "Group these values into a single value, then put those grouped values into an array of log entries."],
      ["The type.", "Values of the type object are arbitrary collections of properties."] ],
      why: "An array stores a sequence; an object stores named values.", whyHead: "Two tools", whyH: 2.4 }],
    ["code", { title: "Creating an object with braces", code: "let day1 = {\n  squirrel: false,\n  events: [\"work\", \"touched tree\", \"pizza\", \"running\"]\n};\nconsole.log(day1.squirrel);\n// → false\nconsole.log(day1.wolf);\n// → undefined\nday1.wolf = false;\nconsole.log(day1.wolf);\n// → false", fs: 15, note: { head: "Braces", text: "Inside braces, write properties separated by commas, each with a name, a colon and a value. Reading a missing property gives undefined; assigning creates or replaces it." } }],
    ["code", { title: "Quoted property names", code: "let descriptions = {\n  work: \"Went to work\",\n  \"touched tree\": \"Touched a tree\"\n};", note: { head: "When to quote", text: "Properties whose names are not valid binding names or valid numbers must be quoted." } }],
    ["bullets", { title: "Two meanings of braces", items: [
      ["At the start of a statement.", "Braces begin a block of statements."],
      ["Anywhere else.", "Braces describe an object."],
      ["The one problem.", "You cannot write n => {prop: n}: the braces are read as a function body."],
      ["The fix.", "Put parentheses around the object to make it clear that it is an expression."] ],
      why: "It is rarely useful to start a statement with an object, so the ambiguity seldom bites.", whyHead: "Rare case", whyH: 2.6 }],
    ["bullets", { title: "The tentacle model", items: [
      ["Property bindings.", "Properties are similar to bindings: they grasp values, and other bindings and properties might hold the same values."],
      ["Octopus.", "Think of objects as octopuses with any number of tentacles, each with a name written on it."],
      ["Assignment.", "Using = on a property replaces its value or creates a new property."] ],
      why: "Arrays are long, flat octopuses with tentacles in a row, labeled with numbers.", whyHead: "Picture it", whyH: 2.4 }],
    ["code", { title: "delete and the in operator", code: "let anObject = {left: 1, right: 2};\nconsole.log(anObject.left);\n// → 1\ndelete anObject.left;\nconsole.log(anObject.left);\n// → undefined\nconsole.log(\"left\" in anObject);\n// → false\nconsole.log(\"right\" in anObject);\n// → true", fs: 15, note: { head: "Cutting a tentacle", text: "delete removes the property. in tells whether an object has a property with that name. Setting a property to undefined keeps it; delete removes it." } }],
    ["code", { title: "Object.keys and Object.assign", code: "console.log(Object.keys({x: 0, y: 0, z: 2}));\n// → [\"x\", \"y\", \"z\"]\n\nlet objectA = {a: 1, b: 2};\nObject.assign(objectA, {b: 3, c: 4});\nconsole.log(objectA);\n// → {a: 1, b: 3, c: 4}", note: { head: "Two helpers", text: "Object.keys returns an array of the property names. Object.assign copies all properties from one object into another." } }],
    ["code", { title: "A journal: an array of objects", code: "let journal = [\n  {events: [\"work\", \"touched tree\", \"pizza\",\n            \"running\", \"television\"],\n   squirrel: false},\n  {events: [\"work\", \"ice cream\", \"cauliflower\",\n            \"lasagna\", \"touched tree\", \"brushed teeth\"],\n   squirrel: false},\n  {events: [\"weekend\", \"cycling\", \"break\", \"peanuts\",\n            \"beer\"],\n   squirrel: true},\n  /* And so on... */\n];", fs: 14, note: { head: "Arrays are objects", text: "typeof [] produces \"object\". Arrays are a kind of object specialized for storing sequences of things." } }],

    ["section", { n: 5, title: "Mutability", sub: "Values that change and values that do not" }],
    ["compare", { title: "Immutable versus mutable values", h: 3.5, cols: [
      { head: "Numbers, strings, Booleans", items: ["Immutable: impossible to change", "You can derive new values from them", "A string that contains \"cat\" can never be changed to \"rat\""] },
      { head: "Objects", items: ["Mutable: properties can change", "One object can have different content at different times", "Two references can point to the same object"] } ],
      note: "Two numbers 120 and 120 are precisely the same number. With objects, having two references to one object differs from having two objects with the same properties.", noteHead: "Identity" }],
    ["code", { title: "Same object or equal contents?", code: "let object1 = {value: 10};\nlet object2 = object1;\nlet object3 = {value: 10};\n\nconsole.log(object1 == object2);\n// → true\nconsole.log(object1 == object3);\n// → false\n\nobject1.value = 15;\nconsole.log(object2.value);\n// → 15\nconsole.log(object3.value);\n// → 10", fs: 14, note: { head: "Identity", text: "object1 and object2 grasp the same object, so changing one changes the other. object3 is a separate object that merely started with the same properties." } }],
    ["code", { title: "const and mutable contents", code: "const score = {visitors: 0, home: 0};\n// This is okay\nscore.visitors = 1;\n// This isn't allowed\nscore = {visitors: 1, home: 1};", note: { head: "Binding versus value", text: "A const binding cannot be changed to point elsewhere, but the contents of the object it points at can change. Binding behavior is separate from value behavior." } }],
    ["bullets", { title: "Comparing objects with ==", items: [
      ["By identity.", "== compares objects by identity: true only if both are precisely the same value."],
      ["Different objects.", "Comparing different objects returns false, even with identical properties."],
      ["No deep comparison.", "JavaScript has no built-in comparison by contents, but you can write one yourself (an exercise at the end)."] ],
      why: "Use identity when you ask \"are these the same object?\", and write deepEqual when you ask \"do they hold the same data?\".", whyHead: "Two questions", whyH: 3.2 }],

    ["section", { n: 6, title: "The lycanthrope's log", sub: "Recording data and measuring correlation" }],
    ["code", { title: "Setting up the journal", code: "let journal = [];\n\nfunction addEntry(events, squirrel) {\n  journal.push({events, squirrel});\n}\n\naddEntry([\"work\", \"touched tree\", \"pizza\", \"running\",\n          \"television\"], false);\naddEntry([\"weekend\", \"cycling\", \"break\", \"peanuts\",\n          \"beer\"], true);", fs: 14, note: { head: "Property shorthand", text: "{events, squirrel} means {events: events, squirrel: squirrel}: when a name is not followed by a value, the value comes from the binding with that name." } }],
    ["bullets", { title: "What is correlation?", items: [
      ["Definition.", "A measure of dependence between statistical variables."],
      ["Range.", "Usually expressed from -1 to 1."],
      ["Zero.", "Zero correlation means the variables are not related."],
      ["One.", "1 means perfectly related: knowing one tells you the other."],
      ["Negative one.", "Perfectly related but opposite: when one is true, the other is false."] ],
      why: "A statistical variable is not the same as a programming variable: it is measured for every measurement.", whyHead: "Terminology", whyH: 2.8 }],
    ["table", { title: "A frequency table for pizza", cols: ["", "No pizza", "Pizza"], colW: [4.0, 4.0, 4.13], rows: [
      ["No squirrel", "76", "9"],
      ["Squirrel", "4", "1"] ], rowH: 0.9, fs: 20,
      note: "Each number counts how many times that combination occurred in the measurements. Call this table n.", noteHead: "Reading the table", noteH: 1.1 }],
    ["bullets", { title: "The phi coefficient (φ)", items: [
      ["Purpose.", "Measures the correlation between two Boolean variables."],
      ["Input.", "A frequency table of how often each combination was observed."],
      ["Output.", "A number between -1 and 1."],
      ["Formula.", "φ = (n11·n00 − n10·n01) / √(n1•·n0•·n•1·n•0)"] ],
      why: "n01 counts measurements where the first variable is false and the second true. n1• sums all where the first is true.", whyHead: "Notation", whyH: 3.0 }],
    ["steps", { title: "Computing φ for the pizza table", items: [
      ["Dividend", "n11·n00 − n10·n01 = 1×76 − 4×9 = 40."],
      ["Divisor", "n1•=5, n0•=85, n•1=10, n•0=80, so √(5×85×10×80) = √340,000."],
      ["Result", "φ ≈ 0.069, which is tiny."] ],
      footHead: "Conclusion", foot: "Eating pizza does not appear to influence the transformations." }],
    ["code", { title: "Representing the table in JavaScript", code: "// Flat four-element array:\n[76, 9, 4, 1]\n\n// Alternatives:\n[[76, 9], [4, 1]]\n{\"11\": 1, \"01\": 9}", note: { head: "Binary indices", text: "The flat array is simple and makes expressions pleasantly short. Interpret indices as two-bit binary numbers: the left bit is the squirrel variable, the right bit the event. Binary 10 is 2, so \"squirrel but no pizza\" (4 times) is stored at index 2." } }],
    ["code", { title: "The phi function", code: "function phi(table) {\n  return (table[3] * table[0] - table[2] * table[1]) /\n    Math.sqrt((table[2] + table[3]) *\n              (table[0] + table[1]) *\n              (table[1] + table[3]) *\n              (table[0] + table[2]));\n}\n\nconsole.log(phi([76, 9, 4, 1]));\n// → 0.068599434", fs: 14, note: { head: "Direct translation", text: "Math.sqrt is the square root function. Row and column sums are not stored, so we add the table fields ourselves." } }],
    ["code", { title: "Extracting a table: tableFor", code: "function tableFor(event, journal) {\n  let table = [0, 0, 0, 0];\n  for (let i = 0; i < journal.length; i++) {\n    let entry = journal[i], index = 0;\n    if (entry.events.includes(event)) index += 1;\n    if (entry.squirrel) index += 2;\n    table[index] += 1;\n  }\n  return table;\n}\n\nconsole.log(tableFor(\"pizza\", JOURNAL));\n// → [76, 9, 4, 1]", fs: 14, note: { head: "Which box?", text: "includes checks whether an array contains a value. Each entry adds 1 for the event and 2 for a squirrel night, giving the box index 0 to 3." } }],
    ["compare", { title: "Two ways to loop over an array", h: 3.5, cols: [
      { head: "Classic loop", items: ["for (let i = 0; i < JOURNAL.length; i++)", "Counter over the length, pick out each element", "let entry = JOURNAL[i];"] },
      { head: "for...of loop", items: ["for (let entry of JOURNAL)", "Loops over the elements directly", "Works for arrays, strings and some other structures"] } ],
      note: "When a for loop uses the word of after its variable definition, it loops over the elements of the value after of. Chapter 6 explains how it works.", noteHead: "Modern JavaScript" }],
    ["code", { title: "Finding every type of event", code: "function journalEvents(journal) {\n  let events = [];\n  for (let entry of journal) {\n    for (let event of entry.events) {\n      if (!events.includes(event)) {\n        events.push(event);\n      }\n    }\n  }\n  return events;\n}\n\nconsole.log(journalEvents(JOURNAL));\n// → [\"carrot\", \"exercise\", \"weekend\", \"bread\", …]", fs: 14, note: { head: "Collect without duplicates", text: "Add any event name that is not already in the events array. The result lists each type of event once." } }],
    ["table", { title: "Correlations for every event", cols: ["Event", "Correlation", "Reading"], colW: [3.6, 3.4, 5.13], rows: [
      ["carrot", "0.0141", "Close to zero"],
      ["exercise", "0.0686", "Close to zero"],
      ["weekend", "0.1372", "Slightly more often on weekends"],
      ["bread", "-0.0758", "Close to zero"],
      ["pudding", "-0.0648", "Close to zero"] ], rowH: 0.62, fs: 16,
      note: "Most correlations lie close to zero. Carrots, bread and pudding apparently do not trigger squirrelification.", noteHead: "First pass", noteH: 0.95 }],
    ["code", { title: "Filter the strong correlations", code: "for (let event of journalEvents(JOURNAL)) {\n  let correlation = phi(tableFor(event, JOURNAL));\n  if (correlation > 0.1 || correlation < -0.1) {\n    console.log(event + \":\", correlation);\n  }\n}\n// → weekend:        0.1371988681\n// → brushed teeth: -0.3805211953\n// → candy:          0.1296407447\n// → work:          -0.1371988681\n// → spaghetti:      0.2425356250\n// → reading:        0.1106828054\n// → peanuts:        0.5902679812", fs: 14, note: { head: "Two stand out", text: "Peanuts (0.59) has a strong positive effect on the chance of turning into a squirrel. Brushing teeth (-0.38) has a significant negative effect." } }],
    ["code", { title: "A combined event: peanut teeth", code: "for (let entry of JOURNAL) {\n  if (entry.events.includes(\"peanuts\") &&\n     !entry.events.includes(\"brushed teeth\")) {\n    entry.events.push(\"peanut teeth\");\n  }\n}\nconsole.log(phi(tableFor(\"peanut teeth\", JOURNAL)));\n// → 1", out: "1", note: { head: "A perfect result", text: "The transformation occurs precisely when Jacques eats peanuts and fails to brush his teeth. A correlation of 1 means the two are perfectly related." } }],
    ["bullets", { title: "The story's ending", items: [
      ["Cure.", "Knowing this, Jacques stops eating peanuts and his transformations stop."],
      ["Regret.", "Without his feral adventures he hardly feels alive."],
      ["Decision.", "He builds a tree house with a ten-year supply of peanut butter and lives one last time as a squirrel."] ],
      why: "The point for programmers: a few small functions (phi, tableFor, journalEvents) turned raw logs into insight.", whyHead: "The moral", whyH: 2.6 }],

    ["section", { n: 7, title: "Further arrayology", sub: "More array and string methods" }],
    ["code", { title: "Queues: unshift and shift", code: "let todoList = [];\nfunction remember(task) {\n  todoList.push(task);\n}\nfunction getTask() {\n  return todoList.shift();\n}\nfunction rememberUrgently(task) {\n  todoList.unshift(task);\n}", fs: 15, note: { head: "The start of an array", text: "unshift and shift add and remove at the start. remember adds to the back of the queue, getTask removes the front item, rememberUrgently adds to the front." } }],
    ["table", { title: "Array methods at both ends", cols: ["Method", "Where", "What it does"], colW: [2.6, 3.4, 6.13], rows: [
      ["push", "End", "Adds values to the end"],
      ["pop", "End", "Removes and returns the last value"],
      ["unshift", "Start", "Adds values to the start"],
      ["shift", "Start", "Removes and returns the first value"] ], rowH: 0.7 }],
    ["code", { title: "indexOf and lastIndexOf", code: "console.log([1, 2, 3, 2, 1].indexOf(2));\n// → 1\nconsole.log([1, 2, 3, 2, 1].lastIndexOf(2));\n// → 3", out: "1\n3", note: { head: "Search", text: "indexOf searches from the start and returns the index, or -1 if not found. lastIndexOf searches from the end. Both take an optional second argument for where to start searching." } }],
    ["code", { title: "slice", code: "console.log([0, 1, 2, 3, 4].slice(2, 4));\n// → [2, 3]\nconsole.log([0, 1, 2, 3, 4].slice(2));\n// → [2, 3, 4]", out: "[2, 3]\n[2, 3, 4]", note: { head: "Start inclusive, end exclusive", text: "slice returns the elements between two indices. Without an end it takes all elements after the start; with no start it copies the whole array." } }],
    ["code", { title: "concat and a remove function", code: "function remove(array, index) {\n  return array.slice(0, index)\n    .concat(array.slice(index + 1));\n}\nconsole.log(remove([\"a\", \"b\", \"c\", \"d\", \"e\"], 2));\n// → [\"a\", \"b\", \"d\", \"e\"]", out: "[\"a\", \"b\", \"d\", \"e\"]", note: { head: "New array", text: "concat appends arrays to create a new array, like + for strings. Passing a non-array adds it as a one-element array." } }],
    ["section", { n: 8, title: "Strings and their properties", sub: "Immutable values with useful methods" }],
    ["code", { title: "Strings are not objects", code: "let kim = \"Kim\";\nkim.age = 88;\nconsole.log(kim.age);\n// → undefined", out: "undefined", note: { head: "It doesn't stick", text: "Strings, numbers and Booleans are not objects. JavaScript does not complain if you set a property on them but does not store it, because such values are immutable." } }],
    ["code", { title: "slice, indexOf and trim", code: "console.log(\"coconuts\".slice(4, 7));\n// → nut\nconsole.log(\"coconut\".indexOf(\"u\"));\n// → 5\nconsole.log(\"one two three\".indexOf(\"ee\"));\n// → 11\nconsole.log(\"  okay \\n \".trim());\n// → okay", fs: 15, out: "nut\n5\n11\nokay", note: { head: "More than one character", text: "A string's indexOf can search for a string of several characters, unlike the array version. trim removes whitespace from both ends." } }],
    ["code", { title: "padStart, split, join and repeat", code: "console.log(String(6).padStart(3, \"0\"));\n// → 006\nlet words = \"Secretarybirds specialize in stomping\".split(\" \");\nconsole.log(words.join(\". \"));\n// → Secretarybirds. specialize. in. stomping\nconsole.log(\"LA\".repeat(3));\n// → LALALA", fs: 14, out: "006\nSecretarybirds. specialize. in. stomping\nLALALA", note: { head: "Handy tools", text: "padStart pads to a length (the method version of zeroPad). split cuts on every occurrence of a string, join glues pieces back, repeat makes copies." } }],
    ["code", { title: "Indexing a string", code: "let string = \"abc\";\nconsole.log(string.length);\n// → 3\nconsole.log(string[1]);\n// → b", out: "3\nb", note: { head: "Like an array", text: "Accessing individual characters looks like accessing array elements, with a complication discussed in Chapter 5." } }],

    ["section", { n: 9, title: "Rest and spread", sub: "Any number of arguments, and arrays as arguments" }],
    ["code", { title: "Rest parameters", code: "function max(...numbers) {\n  let result = -Infinity;\n  for (let number of numbers) {\n    if (number > result) result = number;\n  }\n  return result;\n}\nconsole.log(max(4, 1, 9, -2));\n// → 9", out: "9", note: { head: "Three dots", text: "Put three dots before the function's last parameter. It is bound to an array of all further arguments. Parameters before it are not part of that array." } }],
    ["code", { title: "Spread in calls and arrays", code: "let numbers = [5, 1, 7];\nconsole.log(max(...numbers));\n// → 7\nlet words = [\"never\", \"fully\"];\nconsole.log([\"will\", ...words, \"understand\"]);\n// → [\"will\", \"never\", \"fully\", \"understand\"]", fs: 15, note: { head: "Spreading out", text: "The same notation in a call spreads an array into separate arguments; in an array literal it spreads another array into the new one. You can mix: max(9, ...numbers, 2)." } }],
    ["code", { title: "Spread in objects", code: "let coordinates = {x: 10, y: 0};\nconsole.log({...coordinates, y: 5, z: 1});\n// → {x: 10, y: 5, z: 1}", out: "{x: 10, y: 5, z: 1}", note: { head: "Last value wins", text: "Spreading an object adds all its properties. If a property is added multiple times, the last value added wins." } }],

    ["section", { n: 10, title: "The Math object", sub: "A namespace of number utilities" }],
    ["bullets", { title: "Why a Math object?", items: [
      ["Grab bag.", "Math holds number-related functions such as Math.max, Math.min and Math.sqrt."],
      ["Namespace.", "There is only one Math object, almost never used as a value. It groups related functionality so these do not become global bindings."],
      ["Pollution.", "Too many global bindings make it more likely you accidentally overwrite one. You might name something max; the built-in one is safe inside Math."],
      ["JavaScript's quirk.", "It warns for names declared with let or const, but not for standard bindings or those declared with var or function."] ],
      why: "Namespaces prevent accidental name clashes.", whyHead: "Benefit", whyH: 2.0 }],
    ["code", { title: "Trigonometry and Math.PI", code: "function randomPointOnCircle(radius) {\n  let angle = Math.random() * 2 * Math.PI;\n  return {x: radius * Math.cos(angle),\n          y: radius * Math.sin(angle)};\n}\nconsole.log(randomPointOnCircle(2));\n// → {x: 0.3667, y: 1.966}", fs: 15, note: { head: "cos, sin, tan", text: "Math has cos, sin, tan and the inverse acos, asin, atan. Math.PI is the closest approximation of π that fits a number. Constants are traditionally written in capitals." } }],
    ["code", { title: "Math.random and Math.floor", code: "console.log(Math.random());\n// → 0.36993729369714856\n\nconsole.log(Math.floor(Math.random() * 10));\n// → 2", out: "0.3699...\n2", note: { head: "Pseudorandom", text: "Math.random returns a number from 0 (inclusive) to 1 (exclusive). Computers are deterministic, so they derive each new value from a hidden one. Multiplying by 10 and flooring gives 0 to 9, each equally likely." } }],
    ["table", { title: "Rounding and absolute value", cols: ["Function", "What it does"], colW: [3.6, 8.53], rows: [
      ["Math.floor", "Rounds down to the nearest whole number"],
      ["Math.ceil", "Rounds up to a whole number"],
      ["Math.round", "Rounds to the nearest whole number"],
      ["Math.abs", "Absolute value: negates negative values, leaves positive ones"] ], rowH: 0.7 }],

    ["section", { n: 11, title: "Destructuring and optional access", sub: "Compact ways to pull values out" }],
    ["code", { title: "Array destructuring", code: "function phi([n00, n01, n10, n11]) {\n  return (n11 * n00 - n10 * n01) /\n    Math.sqrt((n10 + n11) * (n00 + n01) *\n              (n01 + n11) * (n00 + n10));\n}", fs: 15, note: { head: "Bind the elements", text: "Instead of table[0], bind n00 = table[0] and so on. Using square brackets to \"look inside\" the value works with let, var or const, including in parameters." } }],
    ["code", { title: "Object destructuring", code: "let {name} = {name: \"Faraji\", age: 23};\nconsole.log(name);\n// → Faraji", out: "Faraji", note: { head: "Braces for objects", text: "A similar trick works for objects using braces. If you try to destructure null or undefined you get an error, just as with direct property access." } }],
    ["code", { title: "Optional property access", code: "function city(object) {\n  return object.address?.city;\n}\nconsole.log(city({address: {city: \"Toronto\"}}));\n// → Toronto\nconsole.log(city({name: \"Vera\"}));\n// → undefined", fs: 15, out: "Toronto\nundefined", note: { head: "?.", text: "a?.b means the same as a.b unless a is null or undefined, in which case it evaluates to undefined." } }],
    ["code", { title: "Optional access with brackets and calls", code: "console.log(\"string\".notAMethod?.());\n// → undefined\nconsole.log({}.arrayProp?.[0]);\n// → undefined", out: "undefined\nundefined", note: { head: "Same notation", text: "Put ?. in front of the parentheses or brackets to use the same safe access with function calls and square bracket access." } }],

    ["section", { n: 12, title: "JSON", sub: "Serializing data for files and networks" }],
    ["bullets", { title: "Why serialize?", items: [
      ["Memory.", "Objects and arrays are stored as sequences of bits holding the addresses of their contents."],
      ["The problem.", "To save data in a file or send it over a network you must convert those tangled addresses into a description that can be stored or sent."],
      ["Serialization.", "Converting data into a flat description is called serializing."],
      ["JSON.", "JavaScript Object Notation, a popular format used on the web, even with other languages."] ],
      why: "Sending your whole memory along with an address would not be a good approach.", whyHead: "Not memory dumps", whyH: 2.6 }],
    ["bullets", { title: "What JSON looks like", items: [
      ["Similar.", "JSON looks like JavaScript's way of writing arrays and objects."],
      ["Restrictions.", "All property names are surrounded by double quotes."],
      ["Simple data only.", "No function calls, bindings or anything involving actual computation."],
      ["No comments.", "Comments are not allowed in JSON."] ],
      why: "A journal entry as JSON: {\"squirrel\": false, \"events\": [\"work\", \"touched tree\", \"pizza\", \"running\"]}", whyHead: "Example", whyH: 2.4 }],
    ["code", { title: "JSON.stringify and JSON.parse", code: "let string = JSON.stringify({squirrel: false,\n                             events: [\"weekend\"]});\nconsole.log(string);\n// → {\"squirrel\":false,\"events\":[\"weekend\"]}\nconsole.log(JSON.parse(string).events);\n// → [\"weekend\"]", fs: 15, out: "{\"squirrel\":false,\"events\":[\"weekend\"]}\n[\"weekend\"]", note: { head: "Round trip", text: "stringify takes a JavaScript value and returns a JSON string; parse takes such a string and converts it back to the value it encodes." } }],

    ["section", { n: 13, title: "Summary", sub: "What to remember" }],
    ["bullets", { title: "Chapter summary", items: [
      ["Grouping.", "Objects and arrays group several values into a single value: a bag you carry instead of holding each item."],
      ["Properties.", "Most values have properties (not null or undefined), accessed with value.prop or value[\"prop\"]."],
      ["Objects versus arrays.", "Objects use names and tend to hold a fixed set; arrays hold varying numbers of conceptually identical values, named 0, 1, 2…"],
      ["Methods.", "Arrays have length and methods, which are functions living in properties."],
      ["Iteration.", "for (let element of array) iterates over arrays."] ],
      why: "Pick an array for a sequence of similar things and an object for a record of different named things.", whyHead: "Rule of thumb", whyH: 2.8 }],
    ["takeaways", { items: [
      "Arrays store sequences by number; objects store values by name. Both are mutable.",
      "Dot notation uses the literal name; brackets evaluate an expression.",
      "== on objects compares identity, and a const binding can still point to changing contents.",
      "Small helper functions (tableFor, phi, journalEvents) turn raw data into insight.",
      "Spread, rest, destructuring, ?. and JSON make moving data around concise." ],
      next: "Higher-order functions: passing functions to functions.", check: "Why does changing object1.value also change object2.value, but not object3.value?" }],

    ["section", { n: 14, title: "Exercises", sub: "Practice what you have learned" }],
    ["steps", { title: "Exercise 1: The sum of a range", items: [
      ["range", "Write range(start, end) returning an array of all the numbers from start up to and including end."],
      ["sum", "Write sum(array) returning the sum. Check that sum(range(1, 10)) gives 55."],
      ["Bonus", "Add an optional step: range(1, 10, 2) returns [1, 3, 5, 7, 9] and range(5, 2, -1) returns [5, 4, 3, 2]."] ],
      footHead: "Hint", foot: "Build the array with a loop and push. For negative steps, the loop must count down." }],
    ["steps", { title: "Exercise 2: Reversing an array", items: [
      ["reverseArray", "Takes an array and produces a new array with the same elements in inverse order."],
      ["reverseArrayInPlace", "Modifies the given array by reversing its elements, as reverse does."],
      ["Rule", "Neither may use the standard reverse method."] ],
      footHead: "Think", foot: "Which variant is useful in more situations (side effects and pure functions)? Which runs faster?" }],
    ["steps", { title: "Exercise 3: A list", items: [
      ["Structure", "A list is a nested set of objects, each with a value and a rest pointing to the next, ending in null."],
      ["Functions", "Write arrayToList, listToArray, prepend(element, list) and nth(list, n)."],
      ["Recursion", "Also write a recursive version of nth."] ],
      footHead: "Sharing", foot: "Lists can share structure: {value: 0, rest: list} and {value: -1, rest: list} are independent lists sharing their last three elements." }],
    ["steps", { title: "Exercise 4: Deep comparison", items: [
      ["deepEqual", "Return true only if two values are the same value or are objects with the same properties, compared with deepEqual recursively."],
      ["typeof", "Use typeof: if both values are \"object\", compare their properties; otherwise compare with ===."],
      ["The quirk", "typeof null also produces \"object\", so handle null separately."] ],
      footHead: "Hint", foot: "Object.keys helps you go over the properties of the objects." }],
    ["code", { title: "Solution 1: range and sum", fs: 15, code: "function range(start, end, step = start < end ? 1 : -1) {\n  let array = [];\n  if (step > 0) {\n    for (let i = start; i <= end; i += step) array.push(i);\n  } else {\n    for (let i = start; i >= end; i += step) array.push(i);\n  }\n  return array;\n}\nfunction sum(array) {\n  let total = 0;\n  for (let value of array) total += value;\n  return total;\n}\nconsole.log(sum(range(1, 10)));\n// → 55", out: "55", note: { head: "Default step", text: "The default step depends on the direction: +1 when counting up, -1 when counting down. Loops use <= or >= to include the end." } }],
    ["code", { title: "Solution 2: reversing", fs: 15, code: "function reverseArray(array) {\n  let output = [];\n  for (let i = array.length - 1; i >= 0; i--) {\n    output.push(array[i]);\n  }\n  return output;\n}\nfunction reverseArrayInPlace(array) {\n  for (let i = 0; i < Math.floor(array.length / 2); i++) {\n    let old = array[i];\n    array[i] = array[array.length - 1 - i];\n    array[array.length - 1 - i] = old;\n  }\n  return array;\n}", note: { head: "Two variants", text: "The first creates a new array (pure, more broadly useful). The second swaps pairs of elements from the ends, working only to half the length." } }],
    ["code", { title: "Solution 3: a list", fs: 12, code: "function arrayToList(array) {\n  let list = null;\n  for (let i = array.length - 1; i >= 0; i--) {\n    list = {value: array[i], rest: list};\n  }\n  return list;\n}\nfunction listToArray(list) {\n  let array = [];\n  for (let node = list; node; node = node.rest) {\n    array.push(node.value);\n  }\n  return array;\n}\nconst prepend = (value, list) => ({value, rest: list});\nfunction nth(list, n) {\n  if (!list) return undefined;\n  else if (n == 0) return list.value;\n  else return nth(list.rest, n - 1);\n}", note: { head: "Walking the chain", text: "Build from the back so each node can point to the rest. The recursive nth moves one node along and counts n down to zero." } }],
    ["code", { title: "Solution 4: deepEqual", fs: 15, code: "function deepEqual(a, b) {\n  if (a === b) return true;\n  if (a == null || typeof a != \"object\" ||\n      b == null || typeof b != \"object\") return false;\n  let keysA = Object.keys(a), keysB = Object.keys(b);\n  if (keysA.length != keysB.length) return false;\n  for (let key of keysA) {\n    if (!keysB.includes(key) ||\n        !deepEqual(a[key], b[key])) return false;\n  }\n  return true;\n}", note: { head: "Recursion on properties", text: "Identical values are equal. Non-objects or nulls that are not identical are not. Otherwise, the same keys must hold deeply equal values." } }]
  ]
};
