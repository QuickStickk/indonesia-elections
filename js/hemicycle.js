import { svg } from "./dom.js";
import { colour } from "./parties.js";

// Seat positions in concentric half rings, ordered left to right.
function positions(total) {
  const rows = Math.max(1, Math.round(Math.sqrt(total / 4)));
  const radii = Array.from({ length: rows }, (_, i) => 100 * (0.45 + (0.55 * i) / Math.max(1, rows - 1)));
  const sum = radii.reduce((a, b) => a + b, 0);
  const sizes = radii.map((r) => Math.floor((total * r) / sum));
  for (let i = rows - 1, left = total - sizes.reduce((a, b) => a + b, 0); left > 0; left--, i = (i + rows - 1) % rows) sizes[i]++;
  const seats = [];
  radii.forEach((radius, row) => {
    for (let i = 0; i < sizes[row]; i++) {
      const angle = sizes[row] === 1 ? Math.PI / 2 : Math.PI * (1 - i / (sizes[row] - 1));
      seats.push({ x: radius * Math.cos(angle), y: -radius * Math.sin(angle), angle });
    }
  });
  const gap = rows > 1 ? radii[1] - radii[0] : 20;
  return { seats: seats.sort((a, b) => b.angle - a.angle), dot: Math.min(5, gap * 0.4) };
}

export function hemicycle(parties, label) {
  const owners = parties.flatMap((p) => Array(p.seats).fill(p));
  const { seats, dot } = positions(owners.length);
  return svg("svg", { class: "hemicycle", viewBox: "-108 -108 216 116", role: "img", "aria-label": label },
    seats.map((seat, i) => {
      const circle = svg("circle", { cx: seat.x.toFixed(2), cy: seat.y.toFixed(2), r: dot.toFixed(2) },
        svg("title", null, `${owners[i].shortName}: ${owners[i].seats} seats`));
      circle.style.fill = colour(owners[i].id);
      return circle;
    }));
}
