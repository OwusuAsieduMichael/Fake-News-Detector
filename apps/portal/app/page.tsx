import { VERDICT_LABELS } from "@/lib/verdicts";

export default function HomePage() {
  return (
    <main>
      <h1>Ghana Digital Trust Platform</h1>
      <p>
        Submit a link, message, screenshot, or video reference for verification. Breaking stories
        remain unverified until trusted sources confirm them.
      </p>

      <section className="card">
        <h2>Check a claim</h2>
        <label htmlFor="claim-text">Paste text or a link</label>
        <textarea id="claim-text" rows={5} placeholder="Paste viral WhatsApp text or URL" />
        <p>
          <button type="button">Submit for verification</button>
        </p>
      </section>

      <section className="card">
        <h2>Verdict labels</h2>
        <ul>
          {VERDICT_LABELS.map((label) => (
            <li key={label}>{label.replaceAll("_", " ")}</li>
          ))}
        </ul>
      </section>
    </main>
  );
}
