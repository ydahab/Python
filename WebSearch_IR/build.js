const path = require("path"), fs = require("fs");
const { createDeck } = require("./engine");
const M = require("./modules/deck.js");
(async () => {
  fs.mkdirSync(path.join(__dirname, "decks"), { recursive: true });
  const D = createDeck(M);
  for (const [type, data] of M.slides) D.T[type](data);
  await D.save(path.join(__dirname, "decks", M.file));
  console.log("built", M.file, D.metas.length, "slides");
})().catch((e) => { console.error(e); process.exit(1); });
