// Display colours chosen for this atlas; they are not official party colours.
// Only parties holding DPR seats have a hue. The order by seats is a colour-blind-checked sequence.
const SLOT = { pdip: 8, golkar: 7, gerindra: 6, nasdem: 5, pkb: 4, pks: 3, pan: 2, demokrat: 1 };

export const colour = (id) => (SLOT[id] ? `var(--series-${SLOT[id]})` : "var(--none)");
// Parties and candidates on the history maps, by their name in the national table.
const HISTORY = {
  "Golkar": 7, "Indonesian Democratic Party of Struggle": 8, "Gerindra Party": 6, "NasDem Party": 5,
  "National Awakening Party": 4, "Prosperous Justice Party": 3, "National Mandate Party": 2, "Democratic Party": 1,
  "Susilo Bambang Yudhoyono": 1, "Megawati Sukarnoputri": 8, "Joko Widodo": 8, "Prabowo Subianto": 6,
  "Indonesian National Party (PNI)": 8, "Indonesian National Party": 8, "Masyumi Party": 3, "Masyumi": 3, "Nahdlatul Ulama (NU)": 6, "Communist Party (PKI)": "pki",
  "PPP": "ppp", "Christian parties": 7, "Catholic Party": 1, "PSII": 2, "Perti": 4, "Dayak Unity Party": 5,
  "Wiranto": 7, "Jusuf Kalla": 7, "Amien Rais": 2, "Hamzah Haz": 3, "Anies Baswedan": 5, "Ganjar Pranowo": 8,
};
export const historyColour = (name) => (name === "United Development Party" ? "var(--series-ppp)"
  : HISTORY[name] ? `var(--series-${HISTORY[name]})` : "var(--none)");

export const swatch = (id) => {
  const node = document.createElement("span");
  node.className = "swatch";
  node.style.background = colour(id);
  node.setAttribute("aria-hidden", "true");
  return node;
};
