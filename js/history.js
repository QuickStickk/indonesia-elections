import { el, svg, count, percent } from "./dom.js";

const FIRST = ["var(--series-1)", "var(--series-2)", "var(--series-3)"];
const table = (name, headings, rows) =>
  el("div", { class: "table-wrap" }, el("table", { class: name },
    el("thead", null, el("tr", null, headings.map((h) => el("th", { scope: "col" }, h)))),
    el("tbody", null, rows)));
const cells = (values) => el("tr", null, values.map((v) => el("td", null, v)));
const top = (record, key) => [...record.rows].sort((a, b) => (b[key] ?? 0) - (a[key] ?? 0))[0];
const title = (e) => (e.kind === "presidential" ? `President ${e.label}` : `${e.body} ${e.year}`);
const link = (e) => el("a", { href: `#/election/${e.id}` }, title(e));
const pair = (r) => (r.runningMate ? `${r.name} and ${r.runningMate}` : r.name);
const CHECKS = { matches: "Matches", differs: "Differs", "not checked": "Not checked" };

function checkPanel(check) {
  if (!check || check.status === "not checked") {
    return el("p", { class: "panel" }, "Not checked against an official document. The figures are Wikipedia's.");
  }
  return el("div", { class: check.status === "differs" ? "panel warning" : "panel" },
    el("strong", null, "Compared with KPU documents"),
    el("p", null, `${count(check.matched)} figures match; ${count(check.differs.length)} do not.`,
      check.differs.length > 0 && " The tables on this page show Wikipedia's figures."),
    check.differs.length > 0 && table("differences", ["Figure", "Wikipedia", "KPU document"],
      check.differs.map((d) => cells([d.item, count(d.shown), count(d.official)]))),
    check.note && el("p", null, check.note),
    check.unchecked.length > 0 && el("details", null,
      el("summary", null, `Not compared: ${check.unchecked.length} of the figures above`),
      el("p", null, `Not compared: ${check.unchecked.join(", ")}.`)),
    el("p", { class: "muted" }, "Province figures, appointed seats and seat grids were not compared."),
    el("ul", null, check.documents.map((d) =>
      el("li", null, el("a", { href: d.url }, d.title), `, page(s) ${d.pages}`))));
}

const sourceLine = (source) =>
  el("p", { class: "muted" }, "Source: Wikipedia, ", el("a", { href: source.url }, source.title),
    " (revision as linked), CC BY-SA 4.0. A secondary source: check official records before relying on a figure.");
const NEW_ORDER = () =>
  el("p", { class: "panel warning" },
    "New Order election: not freely competitive, and part of the legislature was appointed. ",
    "These returns are not comparable with those of 1955 or of 1999 onwards. See the assessments by ",
    el("a", { href: "https://www.ndi.org/sites/default/files/1081_id_bckgrd_5.pdf" }, "the National Democratic Institute (1997)"),
    " and ", el("a", { href: "https://www.hrw.org/reports/1996/Indonesi1.htm" }, "Human Rights Watch (1996)"), ".");

export function overview(elections, latest) {
  const lead = [...latest.parties].sort((a, b) => b.votes - a.votes)[0];
  const legislative = elections.filter((e) => e.kind === "legislative");
  const presidential = elections.filter((e) => e.kind === "presidential");
  return [
    el("h1", null, "Indonesia's national elections, 1955 to 2024"),
    el("p", { class: "muted" },
      "DPR 2024 is shown in full from official decisions: ",
      el("a", { href: "#/dpr-2024" }, "results"), ", ", el("a", { href: "#/map" }, "district map"), " and ",
      el("a", { href: "#/search" }, "candidates"), ". Earlier elections are national figures from Wikipedia, compared with KPU documents where possible."),
    el("h2", null, "Legislature"),
    table("overview", ["Election", "Largest by votes", "Share", "Seats", "Turnout", "KPU check"], [
      ...legislative.map((e) => {
        const first = top(e, "votes");
        return el("tr", null,
          el("td", null, link(e), e.context && el("span", { class: "badge" }, "New Order")),
          el("td", null, first.name), el("td", null, percent(first.share)),
          el("td", null, `${count(first.seats)} of ${count(e.elected)}`), el("td", null, percent(e.turnout)), el("td", null, CHECKS[e.check?.status ?? "not checked"]));
      }),
      el("tr", null, el("td", null, el("a", { href: "#/dpr-2024" }, "DPR 2024")), el("td", null, lead.shortName),
        el("td", null, percent(lead.share)), el("td", null, `${count(lead.seats)} of ${count(latest.seats)}`),
        el("td", null, percent(null)), el("td", null, "Official source")),
    ]),
    el("p", { class: "muted" }, "Turnout is not available where ballots cast or registered voters are not recorded here."),
    el("h2", null, "President, by popular vote"),
    table("overview", ["Election", "Most votes", "Share", "Turnout", "KPU check"], presidential.map((e) => {
      const first = top(e, "votes");
      return el("tr", null, el("td", null, link(e)), el("td", null, pair(first)),
        el("td", null, percent(first.share)), el("td", null, percent(e.turnout)),
        el("td", null, CHECKS[e.check?.status ?? "not checked"]));
    })),
    el("h2", null, "Not yet covered"),
    el("p", null, "DPD (regional senators), provincial and city councils beyond 2019 provincial seat counts, ",
      "regional head elections before 2024, and district or candidate detail before DPR 2024."),
  ];
}

export function president(elections, selections) {
  return [
    el("h1", null, "Presidential elections"),
    el("p", null, "Indonesians have elected the President directly since 2004."),
    el("ul", null, elections.filter((e) => e.kind === "presidential").map((e) =>
      el("li", null, link(e), `: ${pair(top(e, "votes"))}, ${percent(top(e, "votes").share)}`))),
    el("h2", null, "Chosen by the assembly"),
    el("p", null,
      "Before 2004 the People's Consultative Assembly (MPR) chose the President. These are selections, not popular votes. ",
      "Soekarno was chosen in 1945, and Soeharto at assembly sessions from 1968 to 1998. ",
      "Vote figures are shown only for 1999."),
    selections.map((s) => [
      el("h2", null, `${s.office}, ${s.date}`),
      table("selection", ["Candidate", "Assembly votes"], s.rows.map((r) => cells([r.name, count(r.votes)]))),
      sourceLine(s.source),
    ]),
  ];
}

function provinceMap(record, shapes) {
  const names = record.provinces.candidates;
  const readout = el("p", { class: "readout", role: "status" }, "Point at or focus a province.");
  const drawing = svg("svg", { class: "map", viewBox: shapes.viewBox.join(" "), role: "group", "aria-label": "Map of provinces by leading candidate" });
  for (const row of record.provinces.rows) {
    const shape = shapes.districts[row.id];
    if (!shape) continue;
    const best = row.votes.indexOf(Math.max(...row.votes));
    const total = row.votes.reduce((a, b) => a + (b ?? 0), 0);
    const text = `${row.name}: ${names[best]} ${percent(total ? row.votes[best] / total : null)}`;
    const path = svg("path", { d: shape.path, "fill-rule": "evenodd", "vector-effect": "non-scaling-stroke" });
    path.style.fill = FIRST[best];
    const item = svg("a", { href: `#/election/${record.id}`, "aria-label": text }, svg("title", null, text), path);
    for (const event of ["pointerenter", "focus"]) item.addEventListener(event, () => { readout.textContent = text; });
    item.addEventListener("click", (e) => { e.preventDefault(); readout.textContent = text; });
    drawing.append(item);
  }
  return el("div", { class: "panel" }, drawing, readout,
    el("ul", { class: "legend" }, names.map((name, i) => {
      const mark = el("span", { class: "swatch", "aria-hidden": "true" });
      mark.style.background = FIRST[i];
      return el("li", null, mark, name);
    })),
    el("p", { class: "muted" }, "Province outlines are derived from geoBoundaries (CC BY 3.0 IGO) and are not official."));
}

export function election(record, shapes) {
  const presidential = record.kind === "presidential";
  const rows = [...record.rows].sort((a, b) => (b.votes ?? 0) - (a.votes ?? 0));
  const largest = Math.max(...rows.map((r) => r.share ?? 0));
  const bar = (r) => {
    const node = el("span", { class: "bar accent" });
    node.style.width = `${largest ? (100 * (r.share ?? 0)) / largest : 0}%`;
    return el("div", { class: "track", "aria-hidden": "true" }, node);
  };
  const appointed = record.appointed !== null && record.appointed !== undefined;
  const headings = presidential
    ? ["Candidates", "Party of candidate", "Votes", "Share", ""]
    : ["Party or list", "Votes", "Share", "", "Elected seats"];
  const stat = (label, value) => el("div", null, el("strong", null, value), el("span", { class: "muted" }, label));
  const provinces = record.provinces;
  return [
    el("h1", null, `${title(record)}, ${record.date}`),
    record.body === "Konstituante" && el("p", null, "Election of the Constituent Assembly, which was to draft a constitution."),
    record.context === "new-order" && NEW_ORDER(),
    checkPanel(record.check),
    el("div", { class: "stats" },
      stat("valid votes", count(record.valid)),
      !presidential && stat("elected seats", count(record.elected)),
      appointed && stat("appointed seats", count(record.appointed)),
      stat("registered voters", count(record.registered)),
      stat("invalid ballots", count(record.invalid)),
      stat("turnout", percent(record.turnout))),
    table("result", headings, rows.map((r) => (presidential
      ? el("tr", null, el("td", null, pair(r)), el("td", null, r.party), el("td", null, count(r.votes)),
        el("td", null, percent(r.share)), el("td", { class: "hide-narrow" }, bar(r)))
      : el("tr", null, el("td", null, r.name), el("td", null, count(r.votes)), el("td", null, percent(r.share)),
        el("td", { class: "hide-narrow" }, bar(r)), el("td", null, count(r.seats ?? null)))))),
    record.findings.length > 0 && el("div", { class: "panel warning" },
      el("strong", null, "Figures in the source that do not agree (shown as published):"),
      el("ul", null, record.findings.map((f) => el("li", null, f)))),
    provinces && shapes && provinceMap(record, shapes),
    provinces && [
      el("h2", null, "By province"),
      el("p", { class: "muted" }, "Provinces as they were at the time of the election."),
      table("provinces", ["Province", ...provinces.candidates], provinces.rows.map((r) => cells([r.name, ...r.votes.map(count)]))),
    ],
    ["provinceSeats", "councilSeats"].filter((k) => record[k]).map((k) => {
      const grid = record[k];
      const head = k === "provinceSeats" ? grid[1] : grid[0];
      const body = grid.slice(k === "provinceSeats" ? 2 : 1);
      return el("details", null,
        el("summary", null, k === "provinceSeats" ? "DPR seats by province and party" : "Provincial council (DPRD Provinsi) seats by party"),
        table(k, ["Province", ...head.slice(1)], body.map(cells)));
    }),
    sourceLine(record.source),
  ];
}

export function regional(data) {
  const input = el("input", { type: "search", id: "region", autocomplete: "off" });
  const sections = [["governors", "Governors"], ["mayors", "Mayors"], ["regents", "Regents"]].map(([key, name]) => {
    const rows = data[key].map((r) => {
      const node = cells([r.region, r.province ?? "", r.elected, r.note]);
      node.dataset.text = `${r.region} ${r.province ?? ""} ${r.elected}`.toLowerCase();
      return node;
    });
    return el("details", { open: key === "governors" ? "" : null },
      el("summary", null, `${name}: ${data[key].length}`),
      table(key, ["Region", "Province", "Elected", "Note"], rows));
  });
  input.addEventListener("input", () => {
    const query = input.value.trim().toLowerCase();
    for (const section of sections) {
      for (const row of section.querySelectorAll("tbody tr")) row.hidden = !row.dataset.text.includes(query);
      if (query) section.open = true;
    }
  });
  return [
    el("h1", null, "Regional head elections, 2024"),
    el("p", null, "Governors, mayors and regents reported as elected on 27 November 2024 (Pilkada). Vote figures are not included, and later court cases or repeat polls may change an entry."),
    el("label", { for: "region" }, "Find a region or name"), el("br"), input,
    sections,
    sourceLine(data.source),
  ];
}
