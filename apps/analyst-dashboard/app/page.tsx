export default function QueuePage() {
  return (
    <main style={{ maxWidth: 1100, margin: "0 auto", padding: "2rem 1rem" }}>
      <h1>Review queue</h1>
      <p>High-risk and low-confidence cases awaiting analyst decision.</p>
      <table style={{ width: "100%", borderCollapse: "collapse", marginTop: "1rem" }}>
        <thead>
          <tr>
            <th align="left">Case</th>
            <th align="left">Priority</th>
            <th align="left">Suggested label</th>
            <th align="left">Action</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Sample election claim</td>
            <td>1</td>
            <td>unverified</td>
            <td>Review</td>
          </tr>
        </tbody>
      </table>
    </main>
  );
}
