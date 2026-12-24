import { el } from "./dom.js";
import * as views from "./views.js";
import { map } from "./map.js";

const view = document.getElementById("view");
const cache = new Map();

function load(path) {
  if (!cache.has(path)) {
    cache.set(path, fetch(`data/dpr-2024/${path}`).then((response) => {
      if (!response.ok) throw new Error(`${response.status} ${path}`);
      return response.json();
    }).catch((error) => { cache.delete(path); throw error; }));
  }
  return cache.get(path);
}

async function content(route) {
  const summary = await load("summary.json");
  const names = Object.fromEntries(summary.parties.map((p) => [p.id, p]));
  const [page, id] = route;
  if (page === "map") return map(await load("map.json"), summary, names);
  if (page === "districts") return views.districtList(summary, names);
  if (page === "district" && /^[a-z0-9-]+$/.test(id ?? "")) return views.district(await load(`district/${id}.json`), names);
  if (page === "search") return views.search(await load("search.json"), summary, names);
  if (page === "about") return views.about(summary);
  return views.national(summary);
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
