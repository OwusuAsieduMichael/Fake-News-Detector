import test from "node:test";
import assert from "node:assert/strict";
import { VERDICT_LABELS } from "../lib/verdicts.mjs";

test("portal exposes five verdict labels", () => {
  assert.equal(VERDICT_LABELS.length, 5);
  assert.ok(VERDICT_LABELS.includes("unverified"));
});
