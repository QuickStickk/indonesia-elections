import { el, count, percent } from "./dom.js";
import { colour, swatch } from "./parties.js";
import { hemicycle } from "./hemicycle.js";

const stat = (label, value) => el("div", null, el("strong", null, value), el("span", { class: "muted" }, label));
const bySeats = (a, b) => b.seats - a.seats || (b.votes ?? 0) - (a.votes ?? 0);
const table = (name, headings, rows) =>
  el("div", { class: "table-wrap" }, el("table", { class: name },
    el("thead", null, el("tr", null, headings.map((h) => el("th", { scope: "col" }, h)))),
    el("tbody", null, rows)));

function shareBar(party, largest, limit) {
  const bar = el("span", { class: "bar" });
  bar.style.width = `${(100 * party.share) / largest}%`;
  bar.style.background = colour(party.id);
  const line = el("span", { class: "limit" });
  line.style.left = `${(100 * limit) / largest}%`;
  return el("div", { class: "track", "aria-hidden": "true" }, bar, line);
}

export function national(summary) {
  const parties = [...summary.parties].sort(bySeats);
  const seated = parties.filter((p) => p.seats > 0);
  const limit = summary.thresholdBasisPoints / 10000;
  const largest = Math.max(limit, ...parties.map((p) => p.share ?? 0));
  const districts = summary.districts.length;
  return [
    el("h1", null, "DPR election, 14 February 2024"),
    el("p", { class: "muted" },
      "People's Representative Council (Dewan Perwakilan Rakyat). Open-list proportional representation. ",
      "Figures include the changes ordered by the Constitutional Court."),
    el("div", { class: "stats" },
      stat("in the DPR", `${count(summary.seats)} seats`),
      stat("electoral districts", count(districts)),
      stat("valid party and candidate votes", count(summary.validVotes)),
      stat("parties with seats", count(seated.length))),
    el("section", { class: "panel" },
      el("h2", null, "Seats by party"),
      hemicycle(seated, seated.map((p) => `${p.shortName} ${p.seats}`).join(", ")),
      el("ul", { class: "legend" }, seated.map((p) => el("li", null, swatch(p.id), `${p.shortName} ${p.seats}`)))),
    el("h2", null, "Votes and seats"),
    el("p", { class: "muted" },
      `The line on each bar marks the ${limit * 100}% national threshold. Parties below it take no DPR seat.`),
    table("parties", ["Party", "Votes", "Share", "", "Seats"], parties.map((p) =>
      el("tr", null,
        el("td", null, swatch(p.id), p.shortName, !p.meetsThreshold && el("span", { class: "badge" }, "below threshold")),
        el("td", null, count(p.votes)),
        el("td", null, percent(p.share)),
        el("td", { class: "hide-narrow" }, p.share !== null && shareBar(p, largest, limit)),
        el("td", null, count(p.seats))))),
  ];
}

export function districtList(summary, names) {
  return [
    el("h1", null, "Electoral districts"),
    el("p", { class: "muted" }, "Each square is one seat (daerah pemilihan, electoral district). This is a list, not a map."),
    el("ul", { class: "grid" }, summary.districts.map((d) => {
      const squares = Object.entries(d.seats).sort((a, b) => b[1] - a[1])
        .flatMap(([id, n]) => Array.from({ length: n }, () => swatch(id)));
      const text = Object.entries(d.seats).sort((a, b) => b[1] - a[1])
        .map(([id, n]) => `${names[id].shortName} ${n}`).join(", ");
      return el("li", null, el("a", { class: "district-card panel", href: `#/district/${d.id}`, "aria-label": `${d.name}: ${d.magnitude} seats, ${text}` },
        el("strong", null, d.name), el("div", { class: "muted" }, `${d.magnitude} seats`), el("div", { class: "seats" }, squares),
        el("div", { class: "breakdown muted" }, text)));
    })),
  ];
}

export function district(record, names) {
  const rows = [...record.parties].sort((a, b) => (b.partyTotalVotes ?? 0) - (a.partyTotalVotes ?? 0));
  return [
    el("p", null, el("a", { href: "#/districts" }, "All districts")),
    el("h1", null, `${record.name}: ${record.magnitude} seats`),
    table("results", ["Party", "Total votes", "Seats"], rows.map((r) =>
      el("tr", null,
        el("td", null, swatch(r.party), names[r.party].shortName),
        el("td", null, count(r.partyTotalVotes)),
        el("td", null, count(r.seatsOfficial))))),
    el("h2", null, "How the seats were shared"),
    el("p", { class: "muted" },
      "Sainte-Laguë method: each eligible party's votes are divided by 1, 3, 5 and so on. ",
      "The largest results take the seats. This calculation checks the official result; it does not replace it."),
    record.allocation
      ? table("allocation", ["Seat and party", "Divisor", "Quotient"], record.allocation.map((s, i) =>
        el("tr", null,
          el("td", null, `${i + 1}. `, swatch(s.party), names[s.party].shortName),
          el("td", null, count(s.divisor)),
          el("td", null, count(Math.round(s.quotient))))))
      : el("p", null, "Not calculated: some votes are missing."),
    el("h2", null, "Candidates"),
    el("p", { class: "muted" },
      "Seats go to parties first, then to each party's candidates with the most personal votes. Elected candidates are marked."),
    rows.map((r) => el("details", { open: r.seatsOfficial > 0 ? "" : null },
      el("summary", null, swatch(r.party), `${names[r.party].shortName}: ${count(r.seatsOfficial)} seats, ${count(r.partyOnlyVotes)} votes for the party only`),
      el("ul", { class: "candidates" }, (r.candidates ?? []).map((c) =>
        el("li", { class: c.electedOfficial ? "candidate elected" : "candidate" },
          el("span", null, `${c.listPosition}. ${c.name}`, c.electedOfficial && el("span", { class: "badge" }, "elected")),
          el("span", null, count(c.personalVotes))))))),
  ];
}

export function search(index, summary, names) {
  const districts = Object.fromEntries(summary.districts.map((d) => [d.id, d.name]));
  const results = el("ul", { id: "results" });
  const status = el("p", { class: "muted", role: "status" }, `${count(index.length)} candidates.`);
  const input = el("input", { type: "search", id: "q", autocomplete: "off" });
  input.addEventListener("input", () => {
    const query = input.value.trim().toLowerCase();
    const found = query ? index.filter(([name]) => name.toLowerCase().includes(query)) : [];
    status.textContent = query ? `${count(found.length)} matches${found.length > 100 ? ", first 100 shown" : ""}.` : `${count(index.length)} candidates.`;
    results.replaceChildren(...found.slice(0, 100).map(([name, where, party, elected]) =>
      el("li", null,
        el("a", { href: `#/district/${where}` }, name), " ",
        el("span", { class: "muted" }, `${names[party].shortName}, ${districts[where]}`),
        elected && el("span", { class: "badge" }, "elected"))));
  });
  return [el("h1", null, "Find a candidate"), el("label", { for: "q" }, "Candidate name"), el("br"), input, status, results];
}

export function about(summary) {
  const link = (href, text) => el("a", { href }, text);
  return [
    el("h1", null, "About these results"),
    el("p", null, "This atlas is independent and is not affiliated with the General Elections Commission (KPU), any government body, party or candidate."),
    el("h2", null, "Elections before DPR 2024, presidential and regional results"),
    el("p", null,
      "National and province figures for 1955 to 2024, assembly selections and 2024 regional heads are taken from ",
      "English Wikipedia articles at fixed revisions, linked on each page, and are licensed ",
      link("https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 4.0"),
      ". This atlas extracted the tables and added shares and turnout. They are a secondary source and have not ",
      "been checked against official records. Where the source's own totals disagree, the page says so."),
    el("h2", null, "Sources for DPR 2024"),
    el("ul", null,
      el("li", null, link("https://jdih.kpu.go.id/data/data_kepkpu/2024kpt360_L3.pdf", "KPU Decision 360/2024, Annex III"), ": votes by party and candidate."),
      el("li", null, link("https://jdih.kpu.go.id/data/data_kepkpu/2024kpt1060.pdf", "KPU Decision 1060/2024"), ": replacement tables for Banten II, Jawa Timur IV and Kalimantan Timur."),
      el("li", null, link("https://jdih.kpu.go.id/data/data_kepkpu/2024kpt1206.pdf", "KPU Decision 1206/2024"), ": elected members and seats per district.")),
    el("h2", null, "Reuse and corrections"),
    el("p", null,
      "The figures and candidate names come from the KPU decisions above, rearranged and checked by this atlas. ",
      "The KPU has not approved or endorsed this use, and the site's MIT licence does not cover these figures. ",
      "If in doubt, the KPU documents are authoritative. Report errors or ask for removal through ",
      link("https://github.com/QuickStickk/indonesia-elections/issues", "the project's issue tracker"), "."),
    el("h2", null, "Checks"),
    el("p", null, summary.findings === 0
      ? "The build reported no discrepancies between these documents and its recalculation."
      : `The build reported ${count(summary.findings)} findings; some figures may be incomplete.`),
    el("h2", null, "Not included"),
    el("p", null, "Registered voters, turnout and invalid ballots by district, and interim replacements of members after they took office."),
    el("h2", null, "Map boundaries"),
    el("p", null,
      "District outlines are derived, not official: regency and city boundaries (2020) from ",
      link("https://www.geoboundaries.org/", "geoBoundaries"),
      " (Badan Pusat Statistik, World Food Programme and OCHA), licensed ",
      link("https://creativecommons.org/licenses/by/3.0/igo/", "CC BY 3.0 IGO"),
      ", merged into districts using KPU Regulation 6/2023 and simplified by this atlas. Small islets are omitted."),
    el("p", null, "Party colours are chosen for this atlas and are not official. Votes are the total of party-only and candidate votes."),
  ];
}
