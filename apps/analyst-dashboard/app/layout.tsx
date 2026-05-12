import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "GDTP Analyst Dashboard",
  description: "Human review queue for misinformation cases",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "Segoe UI, system-ui, sans-serif", margin: 0 }}>{children}</body>
    </html>
  );
}
