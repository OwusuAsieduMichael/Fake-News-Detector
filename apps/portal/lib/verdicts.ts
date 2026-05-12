export const VERDICT_LABELS = [
  "verified_false",
  "likely_false",
  "unverified",
  "likely_true",
  "verified_true",
] as const;

export type VerdictLabel = (typeof VERDICT_LABELS)[number];
