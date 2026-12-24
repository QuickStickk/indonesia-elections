// Display colours chosen for this atlas; they are not official party colours.
// Only parties holding DPR seats have a hue. The order by seats is a colour-blind-checked sequence.
const SLOT = { pdip: 8, golkar: 7, gerindra: 6, nasdem: 5, pkb: 4, pks: 3, pan: 2, demokrat: 1 };

export const colour = (id) => (SLOT[id] ? `var(--series-${SLOT[id]})` : "var(--none)");
export const swatch = (id) => {
  const node = document.createElement("span");
  node.className = "swatch";
  node.style.background = colour(id);
  node.setAttribute("aria-hidden", "true");
  return node;
};
