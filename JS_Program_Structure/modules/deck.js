module.exports = {
  n: 1, file: "JS_Program_Structure.pptx", short: "Program Structure",
  slides: [
    ["title", { title: "Program Structure", subtitle: "Expressions, statements, bindings, functions and control flow in JavaScript", meta: "Beginner  |  Based on the chapter \"Program Structure\" (Eloquent JavaScript)" }],
    ["objectives", { items: [
      "Distinguish expressions from statements and explain side effects",
      "Create and update bindings with let, const and var, and follow the naming rules",
      "Call functions, and tell side effects apart from return values",
      "Control the flow of a program with if/else, switch, while, do and for loops" ] }],
    ["table", { title: "Roadmap", cols: ["Part", "Topics", "Key idea"], colW: [2.2, 5.6, 4.33], rows: [
      ["1. Building blocks", "Expressions, statements, semicolons", "A program is a list of statements"],
      ["2. Bindings", "let, const, var, names, the environment", "Names that hold on to values"],
      ["3. Functions", "prompt, console.log, return values", "Wrapped programs you can run"],
      ["4. Control flow", "if, else, switch, while, do, for, break", "Branches and repetition"],
      ["5. Style", "Indentation, capitalization, comments", "Code that humans can read"],
      ["6. Practice", "Triangle, FizzBuzz, chessboard", "Apply everything"] ], rowH: 0.62 }],

    ["section", { n: 1, title: "Expressions and statements", sub: "The nouns and sentences of a program" }],
    ["bullets", { title: "Expressions: fragments that produce a value", items: [
      ["Expression.", "A fragment of code that produces a value."],
      ["Literals.", "Every value written directly, such as 22 or \"psychoanalysis\", is an expression."],
      ["Parentheses.", "An expression between parentheses is also an expression."],
      ["Operators.", "A binary operator applied to two expressions, or a unary operator applied to one, is an expression."],
      ["Nesting.", "Expressions can contain other expressions, so we can describe arbitrarily complex computations."] ],
      why: "This works like nested subsentences in human languages: a subsentence can contain its own subsentences, and so on." }],
    ["compare", { title: "Expression versus statement", h: 3.6, cols: [
      { head: "Expression", items: ["Corresponds to a sentence fragment", "Produces a value", "Example: 5 * 5", "Can be nested inside other expressions"] },
      { head: "Statement", items: ["Corresponds to a full sentence", "Stands on its own", "Simplest form: an expression followed by a semicolon", "A program is a list of statements"] } ],
      note: "A statement that does not affect the world is useless. To matter, it must have a side effect." , noteHead: "Rule of thumb" }],
    ["code", { title: "A useless program", code: "1;\n!false;", out: "(nothing is displayed)", note: { head: "Side effects", text: "Showing something on screen (console.log) or changing the machine's state are called side effects. These two statements only produce 1 and true, then throw them away. Nothing observable happens." } }],
    ["bullets", { title: "Semicolons", items: [
      ["Sometimes optional.", "JavaScript lets you omit the semicolon at the end of a statement in some cases."],
      ["Sometimes required.", "In other cases it must be there, or the next line is treated as part of the same statement."],
      ["Complex rules.", "The rules for safely omitting it are somewhat complex and error prone."],
      ["Our convention.", "Every statement that needs a semicolon always gets one, at least until you learn the subtleties."] ],
      why: "A consistent habit beats remembering exceptions. Always end statements with a semicolon." , whyHead: "Best practice" }],

    ["section", { n: 2, title: "Bindings", sub: "How a program keeps an internal state" }],
    ["bullets", { title: "Why do we need bindings?", items: [
      ["The problem.", "Operators produce new values but do not change the old ones, and a new value must be used immediately or it dissipates."],
      ["The solution.", "A binding (also called a variable) catches and holds a value."],
      ["Memory.", "Bindings are how a program remembers things and tracks its state."] ],
      why: "Without bindings, every computed value would vanish as soon as it was produced." }],
    ["code", { title: "Defining a binding", code: "let caught = 5 * 5;", note: { head: "Anatomy", text: "let is a keyword that starts a binding definition. It is followed by the name, then = and an expression. Here the binding caught grabs the value 25." } }],
    ["steps", { title: "Anatomy of a let statement", items: [
      ["let", "The keyword that says: define a binding."],
      ["caught", "The name of the binding."],
      ["=", "Attach the binding to a value."],
      ["5 * 5;", "The expression that produces the value."] ],
      footHead: "Reading it aloud", foot: "Let caught be 5 times 5. Afterwards the name caught can be used as an expression whose value is what the binding currently holds." }],
    ["code", { title: "Using a binding", code: "let ten = 10;\nconsole.log(ten * ten);\n// → 100", out: "100", note: { head: "Binding as expression", text: "After a binding is defined, its name can be used as an expression. Its value is the value the binding currently holds." } }],
    ["code", { title: "Bindings can be reattached", code: "let mood = \"light\";\nconsole.log(mood);\n// → light\nmood = \"dark\";\nconsole.log(mood);\n// → dark", note: { head: "No let the second time", text: "The = operator can be used at any time on an existing binding to point it at a new value. Use let only when creating the binding." } }],
    ["compare", { title: "Tentacles, not boxes", h: 3.4, cols: [
      { head: "Box (misleading)", items: ["A binding contains a value", "Two bindings hold two separate copies", "Changing it replaces the contents"] },
      { head: "Tentacle (accurate)", items: ["A binding grasps a value", "Two bindings can refer to the same value", "A program can only reach values it still has a reference to"] } ],
      note: "To remember something, grow a tentacle to hold it or reattach one of your existing tentacles to it.", noteHead: "Mental model" }],
    ["code", { title: "Example: Luigi's debt", code: "let luigisDebt = 140;\nluigisDebt = luigisDebt - 35;\nconsole.log(luigisDebt);\n// → 105", out: "105", note: { head: "Updating from itself", text: "The right side is evaluated first using the old value (140 - 35 = 105). Then the binding is reattached to the result." }, note2: { head: "Empty binding", text: "A binding defined without a value grasps nothing. Asking for it gives undefined." } }],
    ["code", { title: "Several bindings in one statement", code: "let one = 1, two = 2;\nconsole.log(one + two);\n// → 3", out: "3", note: { head: "Commas", text: "A single let statement may define multiple bindings. The definitions must be separated by commas." } }],
    ["table", { title: "let, var and const", cols: ["Keyword", "Meaning", "When to use it"], colW: [1.8, 5.6, 4.73], rows: [
      ["let", "Defines a binding that can be reassigned", "Values that change, such as counters"],
      ["const", "A constant binding: points at the same value for as long as it lives", "Names that just label a value"],
      ["var", "The pre-2015 way to declare bindings; behaves oddly in some situations", "Rarely; you will meet it in older code"] ],
      note: "var name = \"Ayda\";  const greeting = \"Hello \";  console.log(greeting + name);  // → Hello Ayda", noteHead: "Example", noteH: 1.15 }],
    ["bullets", { title: "Rules for binding names", items: [
      ["Allowed characters.", "Letters, digits, dollar signs ($) and underscores (_)."],
      ["No leading digit.", "catch22 is valid; 22catch is not."],
      ["No other punctuation.", "No spaces, dots, dashes or other special characters."],
      ["No keywords.", "Words with a special meaning, like let, cannot be names."],
      ["No reserved words.", "Words reserved for future versions of JavaScript are also forbidden."] ],
      why: "If a new binding causes an unexpected syntax error, check whether you are trying to use a reserved word.", whyHead: "Debugging tip" }],
    ["code", { title: "Keywords and reserved words", fs: 16, code: "break case catch class const continue debugger default\ndelete do else enum export extends false finally for\nfunction if implements import interface in instanceof let\nnew package private protected public return static super\nswitch this throw true try typeof var void while with yield", note: { head: "Do not memorize", text: "The list is long. You will pick the words up naturally; just remember to check it when a name unexpectedly fails." } }],
    ["bullets", { title: "The environment", items: [
      ["Definition.", "The collection of bindings and their values that exist at a given time."],
      ["Never empty.", "When a program starts, the environment already contains bindings from the language standard."],
      ["Surroundings.", "It usually also has bindings for interacting with the system, such as the loaded page, mouse and keyboard input in a browser."] ],
      why: "Everything you call without defining it, such as prompt or console, comes from the environment." }],

    ["section", { n: 3, title: "Functions", sub: "Pieces of program wrapped in a value" }],
    ["bullets", { title: "What is a function?", items: [
      ["Function.", "A piece of program wrapped in a value. Many default environment values have the type function."],
      ["Invoking.", "Running it is called invoking, calling or applying the function."],
      ["How to call.", "Put parentheses after an expression that produces a function value."],
      ["Arguments.", "The values between the parentheses are given to the program inside the function."],
      ["Example.", "prompt(\"Enter passcode\"); shows a dialog asking for user input."] ],
      why: "Different functions need different numbers and types of arguments. prompt is rarely used in modern web programming but helps in toy programs and experiments." }],
    ["code", { title: "The console.log function", code: "console.log(\"Hello\");\nconsole.log(5 * 5);", out: "Hello\n25", note: { head: "Where is the output?", text: "In a browser the output appears in the JavaScript console. Open it with F12 (Mac: Command-Option-I), or look for Developer Tools in the menus." }, note2: { head: "Why the dot?", text: "console.log is not a simple binding: it retrieves the log property of the value held by console. Objects come in a later chapter." } }],
    ["compare", { title: "Side effects versus return values", h: 3.5, cols: [
      { head: "Side effect", items: ["Changes the world", "Showing a dialog or writing text to the screen", "Useful even if no value is produced"] },
      { head: "Return value", items: ["The function gives a value back", "A call is an expression, so it fits inside larger ones", "Useful even without a side effect"] } ],
      note: "Many functions are useful for their side effects, others for the values they return, and some for both.", noteHead: "Remember" }],
    ["code", { title: "Return values: Math.max and Math.min", code: "console.log(Math.max(2, 4));\n// → 4\nconsole.log(Math.min(2, 4) + 100);\n// → 102", out: "4\n102", note: { head: "Calls are expressions", text: "Math.max takes any number of arguments and returns the greatest. Math.min(2, 4) produces 2, which is then used in a larger plus expression." } }],

    ["section", { n: 4, title: "Control flow", sub: "Branches and repetition" }],
    ["code", { title: "Straight-line control flow", fs: 16, code: "let theNumber = Number(prompt(\"Pick a number\"));\nconsole.log(\"Your number is the square root of \" +\n            theNumber * theNumber);", note: { head: "Top to bottom", text: "Statements run in order, like a story. The first asks for a number, the second shows its square." }, note2: { head: "Conversion", text: "prompt returns a string, so Number converts it to a number. String and Boolean do the same for their types." } }],
    ["compare", { title: "Three shapes of control flow", h: 3.6, cols: [
      { head: "Straight line", items: ["Statements run top to bottom", "No choices, no repetition"] },
      { head: "Branch", items: ["Conditional execution", "The program takes one road depending on the situation", "if, else, switch"] },
      { head: "Loop", items: ["Go back to an earlier point and repeat with the current state", "while, do, for"] } ],
      note: "Every program, however large, is built by combining these three shapes.", noteHead: "Big picture" }],
    ["code", { title: "Conditional execution with if", fs: 16, code: "let theNumber = Number(prompt(\"Pick a number\"));\nif (!Number.isNaN(theNumber)) {\n  console.log(\"Your number is the square root of \" +\n              theNumber * theNumber);\n}", note: { head: "How it reads", text: "The condition goes in parentheses after if. Number.isNaN is true only for NaN, so the code means: unless theNumber is not-a-number, do this." }, note2: { head: "Blocks", text: "Braces group statements into a single statement called a block." } }],
    ["code", { title: "A one-liner and else", fs: 16, code: "if (1 + 1 == 2) console.log(\"It's true\");\n// → It's true\n\nif (!Number.isNaN(theNumber)) {\n  console.log(\"Square: \" + theNumber * theNumber);\n} else {\n  console.log(\"Hey. Why didn't you give me a number?\");\n}", note: { head: "else", text: "else adds the alternative road: it runs when the condition does not hold. Braces are optional for one statement, but most programmers use them anyway." } }],
    ["code", { title: "Chaining if / else", code: "let num = Number(prompt(\"Pick a number\"));\n\nif (num < 10) {\n  console.log(\"Small\");\n} else if (num < 100) {\n  console.log(\"Medium\");\n} else {\n  console.log(\"Large\");\n}", note: { head: "How it runs", text: "First num < 10 is checked. If false, the else branch contains a second if testing num < 100. That means 10 or more but under 100: Medium. Otherwise: Large." } }],
    ["code", { title: "The problem: repeating by hand", code: "console.log(0);\nconsole.log(2);\nconsole.log(4);\nconsole.log(6);\nconsole.log(8);\nconsole.log(10);\nconsole.log(12);", fs: 16, note: { head: "Unworkable", text: "Programming should make work less, not more. For all even numbers below 1,000 this approach would be impossible. We need a loop." } }],
    ["code", { title: "The while loop", code: "let number = 0;\nwhile (number <= 12) {\n  console.log(number);\n  number = number + 2;\n}\n// → 0\n// → 2\n// … etcetera", note: { head: "How it works", text: "while is followed by an expression in parentheses and a statement. The loop re-enters the statement as long as the expression converts to true." }, note2: { head: "Tracking progress", text: "number tracks progress: each repetition it is 2 more than before." } }],
    ["code", { title: "Computing 2 to the power 10", code: "let result = 1;\nlet counter = 0;\nwhile (counter < 10) {\n  result = result * 2;\n  counter = counter + 1;\n}\nconsole.log(result);\n// → 1024", out: "1024", note: { head: "Two bindings", text: "One keeps the result, the other counts the multiplications. The loop stops once counter reaches 10." }, note2: { head: "Count from 0", text: "Counting from 0 is a good habit; the reason becomes clear in a later chapter. (Real code would use 2 ** 10.)" } }],
    ["code", { title: "The do loop", code: "let yourName;\ndo {\n  yourName = prompt(\"Who are you?\");\n} while (!yourName);\nconsole.log(\"Hello \" + yourName);", note: { head: "Body runs first", text: "A do loop always executes its body at least once and tests afterwards. This forces the user to enter a name." }, note2: { head: "Why it works", text: "The ! operator converts to Boolean before negating, and every string except \"\" converts to true." } }],
    ["table", { title: "while versus do", cols: ["", "while", "do ... while"], colW: [3.0, 4.5, 4.63], rows: [
      ["Test happens", "Before the body", "After the body"],
      ["Minimum runs", "Zero times", "At least once"],
      ["Good for", "Repeating while a condition holds", "Asking again until input is valid"],
      ["Syntax ending", "Closing brace", "while (condition); after the body"] ], rowH: 0.7 }],
    ["code", { title: "Indenting code", code: "if (false != true) {\n  console.log(\"That makes sense.\");\n  if (1 < 2) {\n    console.log(\"No surprise there.\");\n  }\n}", note: { head: "For humans", text: "Spaces and line breaks are optional for the computer. Indentation makes the structure of blocks stand out to readers: each new block adds the same amount of space." }, note2: { head: "Convention", text: "Two spaces per open block here; some people use four or tabs. Editors usually indent automatically." } }],
    ["code", { title: "The for loop", code: "for (let number = 0; number <= 12; number = number + 2) {\n  console.log(number);\n}\n// → 0\n// → 2\n// … etcetera", fs: 16, note: { head: "Same program, shorter", text: "This is exactly equivalent to the earlier while loop. All the statements that relate to the loop's state are grouped after for." } }],
    ["steps", { title: "Anatomy of a for loop", items: [
      ["Initialize", "Before the first semicolon: usually defines a binding such as let counter = 0."],
      ["Check", "Between the semicolons: the expression that decides whether the loop continues."],
      ["Update", "After the second semicolon: updates the loop state after every iteration."] ],
      footHead: "2 to the 10 with for", foot: "let result = 1; for (let counter = 0; counter < 10; counter = counter + 1) { result = result * 2; }  →  1024. Shorter and clearer than the while version." }],
    ["code", { title: "Breaking out of a loop", code: "for (let current = 20; ; current = current + 1) {\n  if (current % 7 == 0) {\n    console.log(current);\n    break;\n  }\n}\n// → 21", fs: 16, out: "21", note: { head: "break", text: "break jumps out of the enclosing loop. This finds the first number that is at least 20 and divisible by 7." }, note2: { head: "Remainder %", text: "A number is divisible by another if the remainder is zero." } }],
    ["bullets", { title: "break, continue and infinite loops", items: [
      ["break.", "Immediately leaves the enclosing loop."],
      ["continue.", "Jumps out of the loop body and continues with the loop's next iteration."],
      ["Missing check.", "A for loop with no end check never stops unless break runs."],
      ["Infinite loop.", "A condition that always produces true (or a removed break) makes the program run forever, which is usually a bad thing."] ],
      why: "When a program hangs, first suspect a loop whose condition never becomes false or a break that is never reached.", whyHead: "Debugging tip" }],
    ["code", { title: "Updating bindings succinctly", code: "counter = counter + 1;\ncounter += 1;\n\nresult *= 2;   // double result\ncounter -= 1;  // count downward\ncounter++;     // same as counter += 1\ncounter--;     // same as counter -= 1", fs: 16, note: { head: "Shortcuts", text: "Similar shortcuts work for many operators. For +=1 and -=1 there are even shorter forms: ++ and --." } }],
    ["code", { title: "Why switch exists", code: "if (x == \"value1\") action1();\nelse if (x == \"value2\") action2();\nelse if (x == \"value3\") action3();\nelse defaultAction();", note: { head: "A common pattern", text: "Code often dispatches on one value. switch expresses this more directly, although its syntax, inherited from C and Java, is a bit awkward." } }],
    ["code", { title: "Dispatching with switch", fs: 15, code: "switch (prompt(\"What is the weather like?\")) {\n  case \"rainy\":\n    console.log(\"Remember to bring an umbrella.\");\n    break;\n  case \"sunny\":\n    console.log(\"Dress lightly.\");\n  case \"cloudy\":\n    console.log(\"Go outside.\");\n    break;\n  default:\n    console.log(\"Unknown weather type!\");\n    break;\n}", note: { head: "Fall through", text: "Execution starts at the matching case (or default) and continues across labels until a break." } }],
    ["bullets", { title: "switch: pitfalls and uses", items: [
      ["Labels.", "Put any number of case labels inside the switch block."],
      ["Start point.", "Execution begins at the label matching the value, or at default if none matches."],
      ["Sharing code.", "Without break, the \"sunny\" case falls through to \"cloudy\": both recommend going outside."],
      ["Danger.", "It is easy to forget a break, which makes the program run code you did not want."] ],
      why: "Always double-check that every case that should stop ends with break.", whyHead: "Common mistake" }],

    ["section", { n: 5, title: "Writing readable code", sub: "Names, capitalization and comments" }],
    ["code", { title: "Capitalization of multi-word names", code: "fuzzylittleturtle\nfuzzy_little_turtle\nFuzzyLittleTurtle\nfuzzyLittleTurtle", note: { head: "Which style?", text: "Names cannot contain spaces. The standard JavaScript style, followed here, is the last one: capitalize every word except the first (camelCase)." }, note2: { head: "Capital first letter", text: "A few bindings such as Number start with a capital: they mark constructors, explained in a later chapter." } }],
    ["code", { title: "Comments", fs: 16, code: "// A single-line comment goes to the end of the line\nlet accountBalance = calculateBalance(account);\n\n/*\n  A multi-line comment is ignored entirely,\n  even across line breaks.\n*/\nconst myNumber = 11213;", note: { head: "Why comment?", text: "Raw code does not convey everything, or conveys it cryptically. Comments are text that the computer completely ignores." }, note2: { head: "Two forms", text: "// to the end of the line; /* ... */ for blocks of information about a file or chunk of program." } }],
    ["table", { title: "Which control structure do I need?", cols: ["Situation", "Use", "Example"], colW: [4.2, 2.6, 5.33], rows: [
      ["Do something only if a condition holds", "if", "if (!Number.isNaN(n)) { ... }"],
      ["Choose between two paths", "if / else", "if (x < 10) {...} else {...}"],
      ["Choose among many exact values", "switch", "switch (weather) { case \"rainy\": ... }"],
      ["Repeat while a condition holds", "while", "while (number <= 12) { ... }"],
      ["Repeat, but run at least once", "do / while", "do { ... } while (!yourName);"],
      ["Counter-based repetition", "for", "for (let i = 0; i < 10; i++) { ... }"] ], rowH: 0.62, fs: 15 }],

    ["takeaways", { items: [
      "A program is a list of statements; statements contain expressions, which contain smaller expressions.",
      "Bindings (let, const, var) file values under a name and track the state of a program.",
      "The environment is the set of defined bindings, including standard ones the language supplies.",
      "Functions are values you invoke with name(arg1, arg2); a call is an expression and may return a value.",
      "if/else and switch create branches; while, do and for create loops; break and continue adjust them." ],
      next: "Writing your own functions.", check: "What is the difference between a side effect and a return value? Give one example of each." }],

    ["section", { n: 6, title: "Exercises", sub: "Practice what you have learned" }],
    ["code", { title: "Exercise 1: Looping a triangle", code: "#\n##\n###\n####\n#####\n######\n#######", fs: 16, note: { head: "Task", text: "Write a loop that makes seven calls to console.log to output this triangle." }, note2: { head: "Hint", text: "The length of a string is found with .length: \"abc\".length is 3." } }],
    ["steps", { title: "Exercise 2: FizzBuzz", items: [
      ["Count 1 to 100", "Use console.log to print every number from 1 to 100."],
      ["Fizz and Buzz", "Print \"Fizz\" for multiples of 3, and \"Buzz\" for multiples of 5 (and not 3)."],
      ["FizzBuzz", "Print \"FizzBuzz\" for numbers divisible by both 3 and 5; keep the others as is."] ],
      footHead: "Hint", foot: "Use the remainder operator (%) to test divisibility. This is a well-known interview question: if you can solve it, your market value just went up." }],
    ["code", { title: "Exercise 3: Chessboard", code: " # # # #\n# # # # \n # # # #\n# # # # \n # # # #\n# # # # \n # # # #\n# # # # ", fs: 16, note: { head: "Task", text: "Build one string for an 8×8 grid with newline characters between lines. Each position is a space or #, forming a chessboard. Print it with console.log." }, note2: { head: "Then generalize", text: "Define a binding size = 8 and change the program to work for any size." } }],
    ["code", { title: "Solution 1: Triangle", code: "for (let line = \"#\"; line.length < 8; line += \"#\") {\n  console.log(line);\n}", out: "#\n##\n###\n…\n#######", note: { head: "Idea", text: "The line string itself is the counter: it starts as one # and grows by one # each iteration, stopping at length 8." } }],
    ["code", { title: "Solution 2: FizzBuzz", code: "for (let n = 1; n <= 100; n++) {\n  let output = \"\";\n  if (n % 3 == 0) output += \"Fizz\";\n  if (n % 5 == 0) output += \"Buzz\";\n  console.log(output || n);\n}", out: "1  2  Fizz  4  Buzz  …  FizzBuzz (at 15)", note: { head: "Idea", text: "Build the word from both checks, so multiples of 15 get both. If output is still empty, print the number instead." } }],
    ["code", { title: "Solution 3: Chessboard", fs: 16, code: "let size = 8, board = \"\";\nfor (let y = 0; y < size; y++) {\n  for (let x = 0; x < size; x++) {\n    board += (x + y) % 2 == 0 ? \" \" : \"#\";\n  }\n  board += \"\\n\";\n}\nconsole.log(board);", note: { head: "Idea", text: "A loop inside a loop: y picks the row, x the column. A square is a space when x + y is even, otherwise #. Changing size resizes the board." } }]
  ]
};
