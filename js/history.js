import { el, svg, count, percent } from "./dom.js";
import { historyColour, colour } from "./parties.js";
import { BINS, bin } from "./map.js";

const table = (name, headings, rows) =>
  el("div", { class: "table-wrap" }, el("table", { class: name },
    el("thead", null, el("tr", null, headings.map((h) => el("th", { scope: "col" }, h)))),
    el("tbody", null, rows)));
const cells = (values) => el("tr", null, values.map((v) => el("td", null, v)));
const top = (record, key) => [...record.rows].sort((a, b) => (b[key] ?? 0) - (a[key] ?? 0))[0];
const title = (e) => (e.kind === "presidential" ? `President ${e.label}` : `${e.body} ${e.year}`);
const link = (e) => el("a", { href: `#/election/${e.id}` }, title(e));
const pair = (r) => (r.runningMate ? `${r.name} and ${r.runningMate}` : r.name);
const CHECKS = { matches: "Matches", "partly checked": "Partly checked", differs: "Differs", "not checked": "Not checked" };

function checkPanel(check) {
  if (!check || check.status === "not checked") {
    return el("p", { class: "panel" }, "Not checked against an official document. The figures are Wikipedia's.");
  }
  return el("div", { class: check.status === "differs" ? "panel warning" : "panel" },
    el("strong", null, "Compared with KPU documents"),
    el("p", null, `${count(check.matched)} figures match; ${count(check.differs.length)} do not.`,
      check.unchecked.length > 0 && ` ${count(check.unchecked.length)} could not be compared.`,
      check.differs.length > 0 && " The tables on this page show Wikipedia's figures."),
    check.differs.length > 0 && table("differences", ["Figure", "Wikipedia", "KPU document"],
      check.differs.map((d) => cells([d.item, count(d.shown), count(d.official)]))),
    check.differs.length > 0 && check.sums?.shown === true && check.sums.official === false && el("p", null,
      "The party or candidate figures shown here add up to their total. Those in the official publication do not add up to its own total, so it contains at least one error."),
    check.note && el("p", null, check.note),
    check.reports?.length > 0 && el("ul", null, check.reports.map((r) => el("li", null, el("a", { href: r.url }, r.title)))),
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

const dot = (fill) => {
  const node = el("span", { class: "swatch", "aria-hidden": "true" });
  node.style.background = fill;
  return node;
};
// A leader's share of the vote, with a thin bar in its colour, out of the whole vote.
const lead = (share, fill) => {
  const bar = el("span", { class: "bar" });
  bar.style.width = `${100 * (share ?? 0)}%`;
  bar.style.background = fill;
  return el("div", { class: "share" }, percent(share), el("div", { class: "track", "aria-hidden": "true" }, bar));
};
const headed = (headings, rows) => table("overview", headings, rows);

export function overview(elections, latest) {
  const front = [...latest.parties].sort((a, b) => b.votes - a.votes)[0];
  const legislative = elections.filter((e) => e.kind === "legislative");
  const presidential = elections.filter((e) => e.kind === "presidential");
  return [
    el("h1", null, "Indonesia's national elections, 1955 to 2024"),
    el("p", { class: "muted" },
      "DPR 2024 is shown in full from official decisions: ",
      el("a", { href: "#/dpr-2024" }, "results"), ", ", el("a", { href: "#/map" }, "district map"), " and ",
      el("a", { href: "#/search" }, "candidates"), ". Earlier elections are national figures from Wikipedia, compared with KPU documents where possible."),
    el("h2", null, "Legislature"),
    headed(["Election", "Largest by votes", "Share", "Seats", "Turnout", "KPU check"], [
      ...legislative.map((e) => {
        const first = top(e, "votes");
        return el("tr", null,
          el("td", null, link(e), e.context && el("span", { class: "badge" }, "New Order")),
          el("td", null, dot(historyColour(first.name)), first.name), el("td", null, lead(first.share, historyColour(first.name))),
          el("td", null, `${count(first.seats)} of ${count(e.elected)}`), el("td", null, percent(e.turnout)), el("td", null, CHECKS[e.check?.status ?? "not checked"]));
      }),
      el("tr", null, el("td", null, el("a", { href: "#/dpr-2024" }, "DPR 2024")), el("td", null, dot(colour(front.id)), front.shortName),
        el("td", null, lead(front.share, colour(front.id))), el("td", null, `${count(front.seats)} of ${count(latest.seats)}`),
        el("td", null, percent(null)), el("td", null, "Official source")),
    ]),
    el("p", { class: "muted" }, "Turnout is not available where ballots cast or registered voters are not recorded here."),
    el("h2", null, "President, by popular vote"),
    headed(["Election", "Most votes", "Share", "Turnout", "KPU check"], presidential.map((e) => {
      const first = top(e, "votes");
      const fill = historyColour(first.name);
      return el("tr", null, el("td", null, link(e)), el("td", null, dot(fill), pair(first)),
        el("td", null, lead(first.share, fill)), el("td", null, percent(e.turnout)),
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

// Everything recorded for one province in one election, and who led it in the others.
function provinceCard(record, row, elections, close) {
  const { parties, candidates, measure } = record.provinces;
  const names = record.kind === "presidential" ? parties : candidates;
  const printed = measure === "percent";
  const value = (i) => (printed ? `${row.votes[i]}%`
    : measure === "seats" ? count(row.votes[i]) : `${count(row.votes[i])} · ${percent(row.share[i])}`);
  const order = names.map((name, i) => i).filter((i) => row.votes[i]).sort((a, b) => row.votes[b] - row.votes[a]);
  const best = Math.max(...order.map((i) => row.votes[i]));
  const total = row.votes.reduce((sum, v) => sum + (v ?? 0), 0);
  const tied = row.lead.length > 1;
  const banner = el("div", { class: "winner" },
    el("small", null, tied ? "Tied" : measure === "seats" ? "Most seats" : "Most votes"),
    el("strong", null, row.lead.map((i) => names[i]).join(" and ")),
    el("small", null, measure === "seats" ? `${count(best)} of ${count(total)} seats each`.replace(tied ? "" : " each", "")
      : `${printed ? value(row.lead[0]) : percent(row.share[row.lead[0]])} of votes`));
  banner.style.borderColor = tied ? "var(--muted)" : historyColour(parties[row.lead[0]]);
  const bars = el("ul", { class: "contenders" }, order.map((i) => {
    const bar = el("span", { class: "bar" });
    bar.style.width = `${(100 * row.votes[i]) / best}%`;
    bar.style.background = historyColour(parties[i]);
    return el("li", null, el("div", { class: "line" }, el("span", null, names[i]), el("span", null, value(i))),
      el("div", { class: "track", "aria-hidden": "true" }, bar));
  }));
  const others = elections.filter((e) => e.id !== record.id && e.provinces).map((e) => {
    const match = e.provinces.rows.find((r) => r.ids.includes(row.id));
    if (!match || !match.lead.length) return null;
    const shown = e.kind === "presidential" ? e.provinces.parties : e.provinces.candidates;
    const who = match.lead.map((i) => shown[i]).join(" and ");
    return el("li", null, link(e), `: ${match.lead.length > 1 ? "Tied: " : ""}${who}`,
      match.id !== row.id && el("span", { class: "muted" }, ` (as part of ${match.name})`));
  }).filter(Boolean);
  const button = el("button", { type: "button", class: "card-close" }, "Close");
  button.addEventListener("click", close);
  return [
    button,
    el("p", { class: "muted" }, title(record)),
    el("h2", { tabindex: "-1" }, row.name),
    banner,
    el("p", { class: "muted" }, printed ? "Vote shares as printed by the source, mostly rounded. Figures it shows illegibly or not at all are left out."
      : measure === "seats" ? `${count(total)} DPR seats` : `${count(total)} votes for those listed`),
    row.includes && el("p", { class: "muted" }, `The source says these figures still include ${row.includes}.`),
    bars,
    others.length > 0 && [el("h3", null, "This province in other elections"), el("ul", { class: "others" }, others)],
    el("p", { class: "muted" }, "From ", printed
      ? el("a", { href: record.provinces.source.url }, record.provinces.source.title)
      : "Wikipedia's figures by province", "; not compared with official returns."),
  ];
}

function provinceMap(record, shapes, elections) {
  const { rows, parties, candidates, measure } = record.provinces;
  const names = record.kind === "presidential" ? parties : candidates;
  const prompt = "Select a province for its figures";
  const card = el("aside", { class: "card", role: "dialog", "aria-label": "Province figures", hidden: "" });
  let opener = null;
  const close = () => {
    card.hidden = true;
    opener?.focus();
  };
  const open = (row, link) => {
    opener = link;
    card.replaceChildren(...provinceCard(record, row, elections, close).flat(2).filter(Boolean));
    card.hidden = false;
    card.scrollTop = 0;
    card.querySelector("h2").focus();
  };
  card.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
  const readout = el("p", { class: "readout", role: "status" }, prompt);
  const drawing = svg("svg", { class: "map areas", viewBox: shapes.viewBox.join(" "), role: "group",
    "aria-label": "Map of provinces by leading " + (record.kind === "presidential" ? "candidate" : "party") });
  const defs = svg("defs", null);
  drawing.append(defs);
  const patterns = new Map();
  const stripe = shapes.viewBox[2] / 180;
  const fill = (lead) => {
    if (lead.length === 1) return historyColour(parties[lead[0]]);
    const colours = lead.map((i) => historyColour(parties[i]));
    const key = colours.join();
    if (!patterns.has(key)) {
      const id = `tie-${record.id}-${patterns.size}`;
      const pattern = svg("pattern", { id, patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)",
        width: stripe * colours.length, height: stripe });
      colours.forEach((colour, i) => {
        const band = svg("rect", { x: i * stripe, y: 0, width: stripe, height: stripe });
        band.style.fill = colour;
        pattern.append(band);
      });
      defs.append(pattern);
      patterns.set(key, `url(#${id})`);
    }
    return patterns.get(key);
  };
  const describe = (row) => {
    const order = row.votes.map((v, i) => i).filter((i) => row.votes[i]).sort((a, b) => row.votes[b] - row.votes[a]);
    const shown = order.slice(0, Math.max(3, row.lead.length))
      .map((i) => `${names[i]} ${measure === "seats" ? count(row.votes[i])
        : measure === "percent" ? `${row.votes[i]}%` : percent(row.share[i])}`);
    return `${row.name}: ${row.lead.length > 1 ? "tied, " : ""}${shown.join(", ")}`;
  };
  const items = [];
  for (const row of rows) {
    const outlines = row.ids.map((id) => shapes.districts[id]).filter(Boolean);
    if (!outlines.length || !row.lead.length) continue;
    const layer = (name) => outlines.map((shape) =>
      svg("path", { class: name, d: shape.path, "fill-rule": "evenodd", "vector-effect": "non-scaling-stroke" }));
    const fills = layer("fill");
    const title = svg("title", null);
    const link = svg("a", { href: `#/election/${record.id}` }, title, layer("edge"), fills);
    const show = () => { readout.textContent = link.getAttribute("aria-label"); };
    for (const event of ["pointerenter", "focus"]) link.addEventListener(event, show);
    link.addEventListener("click", (e) => { e.preventDefault(); show(); open(row, link); });
    drawing.append(link);
    items.push({ row, fills, link, title });
  }
  const drawn = rows.filter((r) => r.ids.length);
  const leading = [...new Set(drawn.flatMap((r) => r.lead))];
  const legend = el("ul", { class: "legend" });
  const entry = (label, colour) => {
    const mark = el("span", { class: colour ? "swatch" : "swatch tied", "aria-hidden": "true" });
    if (colour) mark.style.background = colour;
    return el("li", null, mark, label);
  };
  // Seat maps can also shade one party, since shared leads are common.
  const winners = names.map((name, i) => i).filter((i) => drawn.some((r) => r.votes[i]));
  const select = measure === "seats" && el("select", { id: "shade" },
    el("option", { value: "" }, "Party with most seats"),
    winners.map((i) => el("option", { value: String(i) }, `${names[i]}: share of seats`)));
  function paint() {
    const party = select && select.value !== "" ? Number(select.value) : null;
    for (const { row, fills, link, title } of items) {
      const colour = party === null ? fill(row.lead) : `var(--step-${bin(row.share[party] ?? 0)})`;
      const text = party === null ? describe(row)
        : `${row.name}: ${names[party]} ${count(row.votes[party] ?? 0)}, ${percent(row.share[party] ?? 0)} of seats`;
      for (const path of fills) path.style.fill = colour;
      link.setAttribute("aria-label", text);
      title.textContent = text;
    }
    legend.replaceChildren(...(party === null
      ? [...leading.map((i) => entry(names[i], historyColour(parties[i]))),
        drawn.some((r) => r.lead.length > 1) && entry("Tied: striped in the colours of the tied", null)].filter(Boolean)
      : BINS.map(([, label], i) => entry(label, `var(--step-${i})`))));
    readout.textContent = prompt;
  }
  if (select) select.addEventListener("change", paint);
  paint();
  const missing = rows.filter((r) => !r.ids.length).map((r) => r.name);
  return el("div", { class: "panel" },
    el("h2", null, measure === "seats" ? "DPR seats by province" : "Most votes by province"),
    select && el("div", { class: "controls" }, el("label", { for: "shade" }, "Colour by"), select),
    drawing, readout, legend,
    missing.length > 0 && el("p", { class: "muted" }, `Not drawn: ${missing.join(", ")}. The figures are in the table below.`),
    measure === "percent" && el("p", { class: "muted" }, "Vote shares typed from ",
      el("a", { href: record.provinces.source.url }, record.provinces.source.title),
      ", recalculated by that site onto today's provinces and not checked against official returns. ",
      "A blank province has no figure there."),
    el("p", { class: "muted" },
      "Outlines are today's provinces (geoBoundaries, CC BY 3.0 IGO)",
      measure === "percent" ? ". " : ", joined where one has since been split. ",
      "They are not the official boundaries of the time. Colours are chosen for this atlas."),
    card);
}

const noMap = (record) => el("p", { class: "panel" },
  "No map: no figures by province are recorded for this election.");

export function election(record, shapes, elections) {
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
    provinces ? shapes && provinceMap(record, shapes, elections) : noMap(record),
    table("result", headings, rows.map((r) => (presidential
      ? el("tr", null, el("td", null, pair(r)), el("td", null, r.party), el("td", null, count(r.votes)),
        el("td", null, percent(r.share)), el("td", { class: "hide-narrow" }, bar(r)))
      : el("tr", null, el("td", null, r.name), el("td", null, count(r.votes)), el("td", null, percent(r.share)),
        el("td", { class: "hide-narrow" }, bar(r)), el("td", null, count(r.seats ?? null)))))),
    record.findings.length > 0 && el("div", { class: "panel warning" },
      el("strong", null, "Figures in the source that do not agree (shown as published):"),
      el("ul", null, record.findings.map((f) => el("li", null, f)))),
    provinces && [
      el("h2", null, provinces.measure === "seats" ? "Seat figures"
        : provinces.measure === "percent" ? "Vote shares (%)" : "Vote figures"),
      el("p", { class: "muted" }, "Provinces as they were at the time of the election."),
      table("provinces", ["Province", ...(presidential ? provinces.parties : provinces.candidates)],
        provinces.rows.map((r) => cells([r.name,
          ...r.votes.map((v) => (provinces.measure === "percent" ? v ?? "" : count(v)))]))),
    ],
    record.councilSeats && el("details", null,
      el("summary", null, "Provincial council (DPRD Provinsi) seats by party"),
      table("councilSeats", ["Province", ...record.councilSeats[0].slice(1)], record.councilSeats.slice(1).map(cells))),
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
