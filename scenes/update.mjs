import { copyFile } from "node:fs/promises";
import { join } from "node:path";

const out = process.argv[2];
const now = new Date();
const hour = Number(new Intl.DateTimeFormat("en-GB", {
  timeZone: "Asia/Singapore", hour: "2-digit", hourCycle: "h23"
}).format(now));
const phase = hour < 6 || hour >= 20 ? "night" : hour < 9 ? "dawn" : hour < 17 ? "day" : "dusk";
await copyFile(new URL(phase + ".gif", import.meta.url), join(out, "valley.gif"));
console.log("Valley:", phase);

const { grow } = await import("./garden.mjs");
const response = await fetch("https://github.com/users/jity16/contributions", {
  headers: { "User-Agent": "PersianCat-Valley", "Accept-Language": "en" },
  signal: AbortSignal.timeout(25000)
});
if (!response.ok) throw Error("GitHub calendar HTTP " + response.status);
await grow(out, await response.text(), now.toISOString().slice(0, 10));
