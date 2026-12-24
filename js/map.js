import { el, svg } from "./dom.js";
import { colour, swatch } from "./parties.js";

const JAVA = /^(jawa-|banten|dki-|daerah-istimewa)/;
const JAKARTA = /^dki-/;
export const BINS = [[0, "No seat"], [0.15, "Up to 15%"], [0.25, "Over 15% to 25%"], [0.35, "Over 25% to 35%"], [1, "Over 35%"]];
export const bin = (share) => (share === 0 ? 0 : BINS.findIndex(([limit], i) => i > 0 && share <= limit));

function union(boxes) {
  const left = Math.min(...boxes.map((b) => b[0]));
  const top = Math.min(...boxes.map((b) => b[1]));
  const right = Math.max(...boxes.map((b) => b[0] + b[2]));
  const bottom = Math.max(...boxes.map((b) => b[1] + b[3]));
  const pad = (right - left) * 0.02;
  return [left - pad, top - pad, right - left + 2 * pad, bottom - top + 2 * pad];
}

export function map(shapes, summary, names) {
  const readout = el("p", { id: "readout", class: "readout", role: "status" }, "Point at or focus a district.");
  const drawing = svg("svg", { class: "map", viewBox: union([shapes.viewBox]).join(" "), role: "group", "aria-label": "Map of the 84 DPR electoral districts" });
  const items = summary.districts.filter((d) => shapes.districts[d.id]).map((district) => {
    const path = svg("path", { d: shapes.districts[district.id].path, "fill-rule": "evenodd", "vector-effect": "non-scaling-stroke" });
    const title = svg("title", null);
    const link = svg("a", { href: `#/district/${district.id}` }, title, path);
    const show = () => { readout.textContent = link.getAttribute("aria-label"); };
    link.addEventListener("pointerenter", show);
    link.addEventListener("focus", show);
    drawing.append(link);
    return { district, path, title, link };
  });

  const legend = el("ul", { class: "legend" });
  const note = el("p", { class: "muted" });
  const seated = summary.parties.filter((p) => p.seats > 0).sort((a, b) => b.seats - a.seats);
  const select = el("select", { id: "mode" },
    el("option", { value: "" }, "Party with most votes"),
    seated.map((p) => el("option", { value: p.id }, `${p.shortName}: share of seats`)));

  function paint() {
    const party = select.value;
    for (const { district, path, title, link } of items) {
      const top = district.mostVotes;
      let fill, text;
      if (party) {
        const won = district.seats[party] ?? 0;
        fill = `var(--step-${bin(won / district.magnitude)})`;
        text = `${district.name}: ${names[party].shortName} ${won} of ${district.magnitude} seats`;
      } else {
        fill = top.length === 1 ? colour(top[0]) : "var(--none)";
        text = `${district.name}: most votes ${top.length ? top.map((id) => names[id].shortName).join(" and ") : "not available"}`;
      }
      path.style.fill = fill;
      link.setAttribute("aria-label", text);
      title.textContent = text;
    }
    if (party) {
      legend.replaceChildren(...BINS.map(([, label], i) => {
        const mark = el("span", { class: "swatch", "aria-hidden": "true" });
        mark.style.background = `var(--step-${i})`;
        return el("li", null, mark, label);
      }));
      note.textContent = "Share of each district's seats won by the party.";
    } else {
      const counts = seated.map((p) => [p, items.filter(({ district }) => district.mostVotes.length === 1 && district.mostVotes[0] === p.id).length]);
      legend.replaceChildren(...counts.filter(([, n]) => n > 0).map(([p, n]) => el("li", null, swatch(p.id), `${p.shortName}: ${n} ${n === 1 ? "district" : "districts"}`)));
      note.textContent = "Every district returns several members, so the party with most votes does not take all its seats.";
    }
    readout.textContent = "Point at or focus a district.";
  }
  select.addEventListener("change", paint);
  paint();

  const zoom = (label, pattern) => {
    const button = el("button", { type: "button" }, label);
    button.addEventListener("click", () => {
      const boxes = pattern
        ? Object.entries(shapes.districts).filter(([id]) => pattern.test(id)).map(([, s]) => s.box)
        : [shapes.viewBox];
      if (boxes.length) drawing.setAttribute("viewBox", union(boxes).join(" "));
    });
    return button;
  };

  return [
    el("h1", null, "District map"),
    el("div", { class: "controls" },
      el("label", { for: "mode" }, "Colour by"), select,
      zoom("All Indonesia"), zoom("Java", JAVA), zoom("Jakarta", JAKARTA)),
    note,
    el("div", { class: "panel" }, drawing, readout, legend),
    el("p", { class: "muted" },
      "Outlines are derived from 2020 regency and city boundaries and are not official. ",
      "Overseas votes are counted in DKI Jakarta II. ",
      el("a", { href: "#/districts" }, "See every district as a list"), ". ",
      el("a", { href: "#/about" }, "Boundary source and licence"), "."),
  ];
}
