import { test } from "node:test";
import assert from "node:assert/strict";
import { calendar } from "./garden.mjs";

const today = "2027-01-07";
const cells = Array.from({ length: 28 }, (_, i) => {
  const date = new Date(Date.parse(today) - (27 - i) * 86400000).toISOString().slice(0, 10);
  const count = i === 0 ? "No" : i === 27 ? "1,234" : i;
  return `<td id="d${i}" data-date="${date}" data-level="1"></td>
    <tool-tip for="d${i}">${count} contribution${i === 1 ? "" : "s"} on a date.</tool-tip>`;
});

test("28 exact counts in date order across New Year, regardless of grid order", () => {
  const { days } = calendar([...cells].reverse().join(""), today);
  assert.deepEqual(days, [...Array.from({length: 27}, (_, i) => i), 1234]);
});

test("missing or stale data cannot replace a good farm", () => {
  assert.throws(() => calendar(cells.slice(1).join(""), today), /Incomplete/);
  assert.throws(() => calendar(cells.join(""), "2027-01-08"), /Incomplete/);
});
