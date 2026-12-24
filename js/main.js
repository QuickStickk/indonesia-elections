import { el } from "./dom.js";
import * as views from "./views.js";
import { map } from "./map.js";
import * as history from "./history.js";

const view = document.getElementById("view");
const cache = new Map();

function load(path) {
  if (!cache.has(path)) {
    cache.set(path, fetch(`data/${path}`).then((response) => {
      if (!response.ok) throw new Error(`${response.status} ${path}`);
      return response.json();
    }).catch((error) => { cache.delete(path); throw error; }));
  }
  return cache.get(path);
}

async function content(route) {
  const [page, id] = route;
  if (!page) return history.overview(await load("history/elections.json"), await load("dpr-2024/summary.json"));
  if (page === "president") return history.president(await load("history/elections.json"), await load("history/selections.json"));
  if (page === "regional") return history.regional(await load("history/regional.json"));
  if (page === "election") {
    const elections = await load("history/elections.json");
    const record = elections.find((e) => e.id === id);
    if (!record) throw new Error(`unknown election ${id}`);
    return history.election(record, record.provinces ? await load("dpr-2024/provinces.json") : null, elections);
  }
  const summary = await load("dpr-2024/summary.json");
  const names = Object.fromEntries(summary.parties.map((p) => [p.id, p]));
  if (page === "map") return map(await load("dpr-2024/map.json"), summary, names);
  if (page === "districts") return views.districtList(summary, names);
  if (page === "district" && /^[a-z0-9-]+$/.test(id ?? "")) return views.district(await load(`dpr-2024/district/${id}.json`), names);
  if (page === "search") return views.search(await load("dpr-2024/search.json"), summary, names);
  if (page === "about") return views.about(summary);
  return views.national(summary);
}

function mark([page, id]) {
  const section = page === "election" ? (id?.startsWith("pres") ? "president" : "")
    : page === "district" ? "districts" : page ?? "";
  for (const link of document.querySelectorAll("header nav a")) {
    if (link.getAttribute("href") !== `#/${section}`) { link.removeAttribute("aria-current"); continue; }
    link.setAttribute("aria-current", "page");
    // Keep the current link in view where the row scrolls sideways.
    const row = link.parentElement;
    row.scrollLeft = link.offsetLeft - row.offsetLeft - 16;
  }
}

let latest = 0;
async function render(moved) {
  const request = ++latest;
  const route = location.hash.replace(/^#\/?/, "").split("/");
  let nodes;
  try {
    nodes = await content(route);
  } catch (error) {
    console.error(error);
    nodes = [el("h1", null, "Not available"), el("p", null, "This page could not be loaded. The results may not have been built yet.")];
  }
  if (request !== latest) return;
  view.replaceChildren(...nodes.flat(Infinity).filter(Boolean));
  mark(route);
  document.title = `${view.querySelector("h1")?.textContent ?? "Results"} - Indonesia Election Atlas`;
  if (moved) { window.scrollTo(0, 0); view.focus({ preventScroll: true }); }
}

const root = document.documentElement;
const stored = () => { try { return localStorage.getItem("ie-theme"); } catch { return null; } };
if (stored()) root.dataset.theme = stored();
document.getElementById("theme").addEventListener("click", () => {
  const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  try { localStorage.setItem("ie-theme", root.dataset.theme); } catch { /* preference is not kept */ }
});
window.addEventListener("hashchange", () => render(true));
document.querySelector(".skip").addEventListener("click", (event) => { event.preventDefault(); view.focus(); });
render(false);
