// GitValley renders 4 rows of 7 days, oldest first. Use personal contributions
// instead of the default single-repository commit feed.
import { writeFile, rename } from "node:fs/promises";
import { join } from "node:path";
import { scene } from "../gitvalley/art.js";

export function calendar(html, today) {
  const counts = new Map();
  for (const [, attrs, text] of html.matchAll(/<tool-tip\b([^>]*)>([^<]*)<\/tool-tip>/gi)) {
    const id = attrs.match(/\bfor="([^"]+)"/)?.[1];
    const n = text.trim().match(/^(No|[\d,]+) contributions? on /i)?.[1];
    if (id && n) counts.set(id, /^no$/i.test(n) ? 0 : Number(n.replaceAll(",", "")));
  }
  const dated = new Map();
  for (const [tag] of html.matchAll(/<td\b[^>]*data-date="[^"]+"[^>]*>/gi)) {
    const id = tag.match(/\bid="([^"]+)"/)?.[1];
    const date = tag.match(/data-date="(\d{4}-\d\d-\d\d)"/)?.[1];
    const n = counts.get(id);
    if (date && Number.isSafeInteger(n)) dated.set(date, n);
  }
  const days = Array.from({ length: 28 }, (_, i) => {
    const date = new Date(Date.parse(today) - (27 - i) * 86400000).toISOString().slice(0, 10);
    if (!dated.has(date)) throw Error("Incomplete contribution calendar for " + date);
    return dated.get(date);
  });
  return { days, date: today };
}

export async function grow(out, html, today) {
  const data = calendar(html, today);
  const farm = {
    name: "PersianCat Valley",
    repo: "jity16 · 28 days of GitHub contributions through " + today,
    season: "auto", pet: "cat", crop: "berry",
    game: { placed: ["flowers", "duck", "flags"], farm: { built: ["mill", "pier", "hive"] } }
  };
  const svg = scene(farm, data);
  if (!svg.startsWith("<svg ") || !svg.endsWith("</svg>")) throw Error("Invalid GitValley output");
  await writeFile(join(out, "garden.svg.tmp"), svg);
  await rename(join(out, "garden.svg.tmp"), join(out, "garden.svg"));
  console.log(today, data.days.length, "plots,", data.days.filter(Boolean).length, "active days");
}
