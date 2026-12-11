module.exports = {
  n: 1, file: "JS_Functions.pptx", short: "Functions",
  slides: [
    ["title", { title: "Functions", subtitle: "Defining, scoping, calling and designing your own functions in JavaScript", meta: "Beginner to intermediate  |  Based on the chapter \"Functions\" (Eloquent JavaScript)" }],
    ["objectives", { items: [
      "Define functions with function expressions, declarations and arrow functions",
      "Explain local, global and nested (lexical) scope, and what a closure is",
      "Trace how the call stack works and recognize recursion and its trade-offs",
      "Design small, well-named functions and distinguish pure functions from side-effect functions" ] }],
    ["table", { title: "Roadmap", cols: ["Part", "Topics", "Key idea"], colW: [2.5, 5.5, 4.13], rows: [
      ["1. Defining functions", "Parameters, body, return", "A function is a value in a binding"],
      ["2. Scope", "Global, local, nested, lexical", "Where a binding is visible"],
      ["3. Notations", "Expression, declaration, arrow", "Three ways to write one idea"],
      ["4. Call stack", "How control flows and returns", "Context is stored and restored"],
      ["5. Arguments", "Extra, missing and default values", "JavaScript is broad-minded"],
      ["6. Closure and recursion", "Remembered environments, self-calls", "Functions that carry or repeat work"],
      ["7. Design", "Growing functions, pure functions", "Small named concepts"] ], rowH: 0.6, fs: 16 }],

    ["section", { n: 1, title: "Defining a function", sub: "Wrapping a piece of program in a value" }],
    ["bullets", { title: "Why functions?", items: [
      ["Structure.", "Functions help organize larger programs into pieces."],
      ["Less repetition.", "Write a piece of code once and reuse it."],
      ["Names.", "They associate names with subprograms, which gives you new vocabulary."],
      ["Isolation.", "They separate subprograms from each other."] ],
      why: "Adult English speakers know about 20,000 words, but few languages ship with 20,000 built-in commands. We have to introduce new words to avoid excessive verbosity.", whyHead: "New vocabulary", whyH: 3.4 }],
    ["code", { title: "A function expression", code: "const square = function(x) {\n  return x * x;\n};\n\nconsole.log(square(12));\n// → 144", out: "144", note: { head: "Anatomy", text: "A function is created by an expression starting with the keyword function. It has parameters (here only x) and a body in braces. The body must always be in braces, even for one statement." } }],
    ["code", { title: "A function with no parameters", code: "const makeNoise = function() {\n  console.log(\"Pling!\");\n};\n\nmakeNoise();\n// → Pling!", out: "Pling!", note: { head: "Zero or more", text: "A function can have multiple parameters or none at all. makeNoise lists no parameter names, and its only result is a side effect." } }],
    ["code", { title: "A function with two parameters", code: "const roundTo = function(n, step) {\n  let remainder = n % step;\n  return n - remainder +\n    (remainder < step / 2 ? 0 : step);\n};\n\nconsole.log(roundTo(23, 10));\n// → 20", out: "20", note: { head: "What it does", text: "roundTo rounds n to the nearest multiple of step. Parameters behave like regular bindings, but their initial values come from the caller." } }],
    ["compare", { title: "Return values", h: 3.6, cols: [
      { head: "With return", items: ["return determines the returned value", "Control immediately jumps out of the function", "Gives the value back to the caller"] },
      { head: "Without a value", items: ["return with no expression returns undefined", "No return statement at all also returns undefined", "Typical for functions like makeNoise"] } ],
      note: "Some functions, like square and roundTo, produce a value. Others, like makeNoise, exist only for their side effect.", noteHead: "Remember" }],

    ["section", { n: 2, title: "Bindings and scopes", sub: "Where is a binding visible?" }],
    ["bullets", { title: "What is a scope?", items: [
      ["Scope.", "The part of the program in which a binding is visible."],
      ["Global.", "Bindings defined outside any function, block or module are visible everywhere."],
      ["Local.", "Parameters and bindings declared inside a function are visible only in that function."],
      ["Fresh each call.", "New instances of local bindings are created every time the function is called."] ],
      why: "Each call acts in its own little world (its local environment), so a function can often be understood without knowing much about the global environment.", whyHead: "Isolation", whyH: 3.4 }],
    ["code", { title: "Block scope: let, const and var", code: "let x = 10;   // global\nif (true) {\n  let y = 20; // local to block\n  var z = 30; // also global\n}", note: { head: "Who sees what?", text: "let and const are local to the block where they are declared, so code outside the block cannot see y. Old-style var bindings are visible throughout the whole function or the global scope." } }],
    ["table", { title: "let / const versus var", cols: ["", "let and const", "var"], colW: [3.0, 4.6, 4.53], rows: [
      ["Scope", "The block in which declared", "The whole function (or global scope)"],
      ["Created by", "Blocks and functions", "Only functions create new scopes"],
      ["Era", "Modern JavaScript (2015+)", "Pre-2015 style"],
      ["Inside a loop", "Invisible before and after the loop", "Visible outside the loop"] ], rowH: 0.7 }],
    ["code", { title: "Shadowing: the innermost binding wins", code: "const halve = function(n) {\n  return n / 2;\n};\n\nlet n = 10;\nconsole.log(halve(100));\n// → 50\nconsole.log(n);\n// → 10", note: { head: "Own n", text: "Each scope can look out into the scope around it. When several bindings share a name, code sees only the innermost one: inside halve, n is its own n, not the global n." } }],
    ["code", { title: "Nested scope: the hummus example", fs: 15, code: "const hummus = function(factor) {\n  const ingredient = function(amount, unit, name) {\n    let ingredientAmount = amount * factor;\n    if (ingredientAmount > 1) {\n      unit += \"s\";\n    }\n    console.log(`${ingredientAmount} ${unit} ${name}`);\n  };\n  ingredient(1, \"can\", \"chickpeas\");\n  ingredient(0.25, \"cup\", \"tahini\");\n};", note: { head: "What is visible?", text: "ingredient can see factor from the outer function. But hummus cannot see unit or ingredientAmount: they are local to ingredient." } }],
    ["bullets", { title: "Lexical scoping", items: [
      ["Rule.", "The set of bindings visible inside a block is determined by where that block sits in the program text."],
      ["Looking outward.", "Each local scope can see all the local scopes that contain it."],
      ["Global.", "All scopes can see the global scope."],
      ["Name.", "This approach to binding visibility is called lexical scoping."] ],
      why: "Where a function is written, not where it is called, decides which bindings it can see.", whyHead: "Key idea" }],

    ["section", { n: 3, title: "Three function notations", sub: "Expression, declaration and arrow" }],
    ["code", { title: "Functions as values", code: "let launchMissiles = function() {\n  missileSystem.launch(\"now\");\n};\nif (safeMode) {\n  launchMissiles = function() {/* do nothing */};\n}", note: { head: "Just a binding", text: "A function value can do everything other values can: be used in expressions, stored in a new binding, passed as an argument, and a non-constant binding can even be given a new function." }, note2: { head: "Coming next", text: "Passing functions to other functions is a big theme of the next chapter." } }],
    ["code", { title: "Declaration notation", code: "function square(x) {\n  return x * x;\n}", note: { head: "A function declaration", text: "When function starts a statement, it defines the binding square and points it at the function. It is slightly shorter and needs no semicolon after it." } }],
    ["code", { title: "Declarations are hoisted", code: "console.log(\"The future says:\", future());\n\nfunction future() {\n  return \"You'll never have flying cars\";\n}", note: { head: "Defined below, works above", text: "Function declarations are not part of the regular top-to-bottom flow. They are conceptually moved to the top of their scope, so you can order code in the clearest way." } }],
    ["code", { title: "Arrow functions", code: "const roundTo = (n, step) => {\n  let remainder = n % step;\n  return n - remainder +\n    (remainder < step / 2 ? 0 : step);\n};", note: { head: "Read it as", text: "The arrow comes after the parameter list and expresses: this input (the parameters) produces this result (the body). Do not confuse => with the >= operator." } }],
    ["code", { title: "Arrow shortcuts", code: "const square1 = (x) => { return x * x; };\nconst square2 = x => x * x;\n\nconst horn = () => {\n  console.log(\"Toot\");\n};", note: { head: "Shortening", text: "With one parameter, the parentheses can go. If the body is a single expression, it is returned automatically. With no parameters, use empty parentheses." } }],
    ["table", { title: "Comparing the three notations", cols: ["Notation", "Looks like", "Notes"], colW: [2.6, 4.7, 4.83], fs: 15, rows: [
      ["Function expression", "const f = function(a) { ... };", "A value assigned to a binding; ends with a semicolon"],
      ["Function declaration", "function f(a) { ... }", "Hoisted to the top of its scope; no semicolon"],
      ["Arrow function", "const f = a => a * 2;", "Added in 2015; compact; used often in the next chapter"] ], rowH: 0.8,
      note: "Apart from a minor detail about this (a later chapter), arrow functions and function expressions do the same thing.", noteHead: "Good to know", noteH: 1.1 }],

    ["section", { n: 4, title: "The call stack", sub: "How control flows through function calls" }],
    ["code", { title: "A simple run through function calls", code: "function greet(who) {\n  console.log(\"Hello \" + who);\n}\ngreet(\"Harry\");\nconsole.log(\"Bye\");", out: "Hello Harry\nBye", note: { head: "Control jumps", text: "The call to greet jumps to the start of the function. It calls console.log, which does its job and returns control. At the function's end, control returns to where greet was called, then Bye is logged." } }],
    ["code", { title: "Flow of control, schematically", code: "not in function\n  in greet\n    in console.log\n  in greet\nnot in function\n  in console.log\nnot in function", note: { head: "Indentation = depth", text: "Each indentation level means we are one call deeper. console.log returns to greet in one case and to the end of the program in the other." } }],
    ["bullets", { title: "The call stack", items: [
      ["Why remember?", "A function must jump back to the place that called it, so the computer remembers that context."],
      ["The stack.", "The place where this context is stored is the call stack."],
      ["Push.", "Every function call stores the current context on top of the stack."],
      ["Pop.", "When a function returns, the top context is removed and used to continue."],
      ["Limited.", "The stack needs memory. If it grows too big, you get an error like \"out of stack space\"."] ],
      why: "Think of a pile of notes: each call adds a note on top, and each return throws the top note away.", whyHead: "Analogy", whyH: 2.4 }],
    ["code", { title: "Blowing the stack", code: "function chicken() {\n  return egg();\n}\nfunction egg() {\n  return chicken();\n}\nconsole.log(chicken() + \" came first.\");\n// → ??", note: { head: "Infinite back-and-forth", text: "Each function calls the other forever. With an infinite stack it would never end; with a real one the computer runs out of space (too much recursion)." } }],

    ["section", { n: 5, title: "Arguments", sub: "Optional, missing and default values" }],
    ["code", { title: "JavaScript is broad-minded", code: "function square(x) { return x * x; }\nconsole.log(square(4, true, \"hedgehog\"));\n// → 16", out: "16", note: { head: "No complaints", text: "Extra arguments are ignored. Missing parameters are assigned undefined." }, note2: { head: "Downside", text: "You may pass the wrong number of arguments by accident and nobody will tell you." } }],
    ["code", { title: "Using the flexibility: minus", code: "function minus(a, b) {\n  if (b === undefined) return -a;\n  else return a - b;\n}\n\nconsole.log(minus(10));\n// → -10\nconsole.log(minus(10, 5));\n// → 5", note: { head: "One or two arguments", text: "minus imitates the - operator: with one argument it negates, with two it subtracts. When b was not given, it is undefined." } }],
    ["code", { title: "Default parameter values", code: "function roundTo(n, step = 1) {\n  let remainder = n % step;\n  return n - remainder +\n    (remainder < step / 2 ? 0 : step);\n}\n\nconsole.log(roundTo(4.5));\n// → 5\nconsole.log(roundTo(4.5, 2));\n// → 4", note: { head: "= after a parameter", text: "If you write = and an expression after a parameter, that expression replaces the argument when it is not given (or is undefined). Here step defaults to 1." } }],
    ["table", { title: "How many arguments? Quick rules", cols: ["Situation", "What JavaScript does", "Example"], colW: [3.4, 4.9, 3.83], rows: [
      ["More arguments than parameters", "Extra ones are ignored", "square(4, true, \"x\") → 16"],
      ["Fewer arguments than parameters", "Missing ones are undefined", "minus(10) → b is undefined"],
      ["Default given with =", "Default is used if missing or undefined", "roundTo(4.5) → step is 1"],
      ["Any number of arguments", "Possible; shown in the next chapter", "console.log(\"C\", \"O\", 2)"] ], rowH: 0.7 }],

    ["section", { n: 6, title: "Closure and recursion", sub: "Remembered environments and self-calls" }],
    ["code", { title: "Closure: local bindings that survive", code: "function wrapValue(n) {\n  let local = n;\n  return () => local;\n}\n\nlet wrap1 = wrapValue(1);\nlet wrap2 = wrapValue(2);\nconsole.log(wrap1());\n// → 1\nconsole.log(wrap2());\n// → 2", note: { head: "Works as hoped", text: "Local bindings are created anew for every call, so different calls do not affect each other. A function that references bindings from surrounding scopes is called a closure." } }],
    ["code", { title: "Closure in action: multiplier", code: "function multiplier(factor) {\n  return number => number * factor;\n}\n\nlet twice = multiplier(2);\nconsole.log(twice(5));\n// → 10", out: "10", note: { head: "Function factory", text: "multiplier creates an environment where factor is 2. The returned function remembers it. The explicit local binding was not needed: a parameter is already a local binding." } }],
    ["bullets", { title: "A mental model for closures", items: [
      ["Code plus environment.", "Think of a function value as containing both the code in its body and the environment where it was created."],
      ["Where it looks.", "When called, the body sees the environment in which it was created, not the one in which it is called."],
      ["twice.", "It remembers the environment where factor is 2, so it always multiplies its argument by 2."] ],
      why: "Closures free you from worrying about the lifetime of bindings and enable creative uses of function values.", whyHead: "Why it helps", whyH: 3.0 }],
    ["code", { title: "Recursion: a function that calls itself", code: "function power(base, exponent) {\n  if (exponent == 0) {\n    return 1;\n  } else {\n    return base * power(base, exponent - 1);\n  }\n}\n\nconsole.log(power(2, 3));\n// → 8", out: "8", note: { head: "Close to math", text: "This is close to how mathematicians define exponentiation: base to the power 0 is 1, otherwise base times base to the power one less. It stops when exponent reaches 0." } }],
    ["compare", { title: "Recursion versus loops", h: 3.7, cols: [
      { head: "Loop", items: ["Cheaper: about three times faster here", "Inelegant but simple for power", "Machine-friendly"] },
      { head: "Recursion", items: ["Often closer to the problem definition", "Costs function calls and stack space", "Human-friendly"] } ],
      note: "Start with something correct and easy to understand. If it is too slow, measure it and improve it afterwards.", noteHead: "Guideline" }],
    ["bullets", { title: "When recursion shines", items: [
      ["Branching problems.", "Problems that require exploring or processing several branches, each of which might branch again, are often easier with recursion."],
      ["Efficiency worries.", "Worrying about efficiency too early is a distraction when the problem is already difficult."],
      ["Balance.", "Speed versus elegance is a continuum between human-friendliness and machine-friendliness."] ],
      why: "Most code is not executed often enough for speed to matter. Correct and clear first.", whyHead: "Rule of thumb" }],
    ["bullets", { title: "A puzzle: reach a number", items: [
      ["Start.", "Begin with the number 1."],
      ["Operations.", "Repeatedly either add 5 or multiply by 3."],
      ["Goal.", "Given a target, find a sequence of operations that produces it."],
      ["Examples.", "13 is reached by multiplying 1 by 3 and then adding 5 twice. 15 cannot be reached at all."] ],
      why: "The infinite set of reachable numbers branches at every step, which is exactly where recursion helps. The solution need not be the shortest.", whyHead: "Why recursion?", whyH: 3.3 }],
    ["code", { title: "A recursive solution", fs: 15, code: "function findSolution(target) {\n  function find(current, history) {\n    if (current == target) {\n      return history;\n    } else if (current > target) {\n      return null;\n    } else {\n      return find(current + 5, `(${history} + 5)`) ??\n             find(current * 3, `(${history} * 3)`);\n    }\n  }\n  return find(1, \"1\");\n}\n\nconsole.log(findSolution(24));\n// → (((1 * 3) + 5) * 3)", note: { head: "Inner function", text: "find takes the current number and a string recording how we got there. It returns that string on success, or null." } }],
    ["steps", { title: "The three actions of find", items: [
      ["Hit the target", "If current equals target, history is a way to reach it: return it."],
      ["Overshoot", "If current is greater than target, adding or multiplying only grows it: return null."],
      ["Keep exploring", "Otherwise try + 5, and if that returns null, try * 3 (the ?? operator)."] ],
      footHead: "The ?? operator", foot: "If the first call returns something that is not null, that is returned. Otherwise the second call is returned, whether it produces a string or null." }],
    ["code", { title: "Tracing the search for 13", fs: 14, code: "find(1, \"1\")\n  find(6, \"(1 + 5)\")\n    find(11, \"((1 + 5) + 5)\")\n      find(16, \"(((1 + 5) + 5) + 5)\")\n        too big\n      find(33, \"(((1 + 5) + 5) * 3)\")\n        too big\n    find(18, \"((1 + 5) * 3)\")\n      too big\n  find(3, \"(1 * 3)\")\n    find(8, \"((1 * 3) + 5)\")\n      find(13, \"(((1 * 3) + 5) + 5)\")\n        found!", note: { head: "Indentation = stack depth", text: "The branch starting with + 5 explores every option up to 13 and fails. Then ?? tries * 3, whose recursive calls hit 13, and each ?? passes the string back up." } }],

    ["section", { n: 7, title: "Designing functions", sub: "Growing functions, purity and side effects" }],
    ["bullets", { title: "Two natural ways functions appear", items: [
      ["Repeated code.", "You write similar code multiple times. More code means more room for mistakes and more to read, so give the repeated part a good name and put it in a function."],
      ["Missing functionality.", "You need something you have not written yet. Name the function first, then write its body. You can even use it before you define it."],
      ["Naming test.", "If a good name is hard to find, the concept you are wrapping is probably unclear."] ],
      why: "A function's name is a promise about what it does.", whyHead: "Good names" }],
    ["code", { title: "Example: the farm inventory", fs: 15, code: "function printFarmInventory(cows, chickens) {\n  let cowString = String(cows);\n  while (cowString.length < 3) {\n    cowString = \"0\" + cowString;\n  }\n  console.log(`${cowString} Cows`);\n  let chickenString = String(chickens);\n  while (chickenString.length < 3) {\n    chickenString = \"0\" + chickenString;\n  }\n  console.log(`${chickenString} Chickens`);\n}\nprintFarmInventory(7, 11);", out: "007 Cows\n011 Chickens", note: { head: "The task", text: "Print cows and chickens with zeros padded to three digits. It works, but then the farmer adds pigs. Copy-and-paste again? There must be a better way." } }],
    ["code", { title: "First attempt: one big helper", fs: 15, code: "function printZeroPaddedWithLabel(number, label) {\n  let numberString = String(number);\n  while (numberString.length < 3) {\n    numberString = \"0\" + numberString;\n  }\n  console.log(`${numberString} ${label}`);\n}\n\nfunction printFarmInventory(cows, chickens, pigs) {\n  printZeroPaddedWithLabel(cows, \"Cows\");\n  printZeroPaddedWithLabel(chickens, \"Chickens\");\n  printZeroPaddedWithLabel(pigs, \"Pigs\");\n}", note: { head: "Works, but awkward", text: "The name conflates three things: printing, zero-padding and adding a label. Instead of lifting out repeated code wholesale, pick out a single concept." } }],
    ["code", { title: "Better: pick a single concept", fs: 15, code: "function zeroPad(number, width) {\n  let string = String(number);\n  while (string.length < width) {\n    string = \"0\" + string;\n  }\n  return string;\n}\n\nfunction printFarmInventory(cows, chickens, pigs) {\n  console.log(`${zeroPad(cows, 3)} Cows`);\n  console.log(`${zeroPad(chickens, 3)} Chickens`);\n  console.log(`${zeroPad(pigs, 3)} Pigs`);\n}\nprintFarmInventory(7, 16, 3);", note: { head: "Reusable", text: "A nicely named zeroPad is easier to read and useful in more situations, for example when printing aligned tables of numbers." } }],
    ["bullets", { title: "How smart should a function be?", items: [
      ["Range.", "From a function that only pads to three characters to a general number-formatting system with decimals, negatives and other padding characters."],
      ["Principle.", "Refrain from adding cleverness unless you are absolutely sure you will need it."],
      ["Temptation.", "It is tempting to write general frameworks for every bit of functionality. Resist: you will be too busy writing code you never use."] ],
      why: "Solve the problem in front of you. Generalize when a second real need appears.", whyHead: "YAGNI", whyH: 2.4 }],
    ["compare", { title: "Side effects versus return values", h: 3.7, cols: [
      { head: "Called for side effects", items: ["Example: printZeroPaddedWithLabel prints a line", "Harder to combine in new ways", "Useful, but less reusable"] },
      { head: "Called for return value", items: ["Example: zeroPad returns a string", "Easy to combine in new expressions", "Useful in more situations"] } ],
      note: "It is possible to have both a side effect and a return value. Functions that create values are generally easier to combine than functions that directly perform side effects.", noteHead: "Takeaway" }],
    ["bullets", { title: "Pure functions", items: [
      ["Definition.", "A value-producing function with no side effects that also does not rely on side effects from other code, such as reading global bindings that might change."],
      ["Same in, same out.", "Called with the same arguments, it always produces the same value and does nothing else."],
      ["Substitutable.", "A call can be replaced by its return value without changing the meaning of the code."],
      ["Easy to test.", "If it works in one context, it works in any. Impure functions need more scaffolding to test."] ],
      why: "No need to feel bad about impure functions: side effects are often useful, and console.log can never be pure.", whyHead: "Be pragmatic", whyH: 3.0 }],
    ["code", { title: "Chapter summary in code", fs: 16, code: "// Define f to hold a function value\nconst f = function(a) {\n  console.log(a + 2);\n};\n\n// Declare g to be a function\nfunction g(a, b) {\n  return a * b * 3.5;\n}\n\n// A less verbose function value\nlet h = a => a % 3;", note: { head: "Three notations", text: "The function keyword as an expression creates a function value; as a statement it declares a binding; arrow functions are another way." } }],
    ["takeaways", { items: [
      "A function is a value wrapped around code: parameters in, a return value (or undefined) out.",
      "Each call has its own local scope; lexical scoping decides which outer bindings are visible.",
      "Function expressions, declarations and arrow functions are three notations for the same idea.",
      "The call stack remembers where to return; recursion that never stops blows the stack. Closures keep their environment.",
      "Prefer small, well-named, pure functions; do not add cleverness you do not need." ],
      next: "Higher-order functions: passing functions to functions.", check: "Why can a function declared below a call still be used above it, and what does a closure remember?" }],

    ["section", { n: 8, title: "Exercises", sub: "Practice what you have learned" }],
    ["steps", { title: "Exercise 1: Minimum", items: [
      ["Recall", "Math.min returns the smallest of its arguments."],
      ["Write min", "Define a function min that takes two arguments and returns their minimum."],
      ["Test", "Try min(0, 10) and min(0, -10)."] ],
      footHead: "Hint", foot: "Use an if statement (or a conditional expression) that compares a and b, and return the smaller one." }],
    ["steps", { title: "Exercise 2: Recursion (isEven)", items: [
      ["Zero is even", "The base case: isEven(0) is true."],
      ["One is odd", "The second base case: isEven(1) is false."],
      ["Otherwise", "For any other N, its evenness is the same as N - 2."] ],
      footHead: "Tasks", foot: "Define a recursive isEven that takes a positive whole number and returns a Boolean. Test it on 50 and 75. See how it behaves on -1. Why? Can you fix it?" }],
    ["steps", { title: "Exercise 3: Bean counting", items: [
      ["Index a string", "string[N] gives the Nth character; the first has position 0, the last is string.length - 1."],
      ["countBs", "Write countBs(string): how many uppercase B characters it contains."],
      ["countChar", "Write countChar(string, ch) for any character, then rewrite countBs to use it."] ],
      footHead: "Hint", foot: "Loop over every position with a for loop, compare string[i] with the character, and keep a counter." }],
    ["code", { title: "Solution 1: Minimum", code: "function min(a, b) {\n  if (a < b) return a;\n  else return b;\n}\n\nconsole.log(min(0, 10));\n// → 0\nconsole.log(min(0, -10));\n// → -10", out: "0\n-10", note: { head: "Idea", text: "Compare the two values and return the smaller one." } }],
    ["code", { title: "Solution 2: isEven", code: "function isEven(n) {\n  if (n < 0) return isEven(-n);\n  else if (n == 0) return true;\n  else if (n == 1) return false;\n  else return isEven(n - 2);\n}\n\nconsole.log(isEven(50));  // → true\nconsole.log(isEven(75));  // → false\nconsole.log(isEven(-1));  // → false", note: { head: "Why -1 breaks", text: "Without the first check, -1 never reaches 0 or 1: it goes -3, -5 and so on forever, blowing the stack. Turning negative numbers positive fixes it." } }],
    ["code", { title: "Solution 3: Bean counting", fs: 16, code: "function countChar(string, ch) {\n  let counted = 0;\n  for (let i = 0; i < string.length; i++) {\n    if (string[i] == ch) {\n      counted += 1;\n    }\n  }\n  return counted;\n}\n\nfunction countBs(string) {\n  return countChar(string, \"B\");\n}\n\nconsole.log(countBs(\"BBC\"));  // → 2", note: { head: "Reuse", text: "countBs becomes a one-line wrapper around the more general countChar, so the counting logic lives in one place." } }]
  ]
};
