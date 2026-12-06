import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "e-KYC & Fintech AI Compliance Sandbox (UU P2SK)",
  description: "Audit e-KYC spoofing resilience, algorithmic transparency, and cyber governance under UU P2SK.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui, sans-serif", margin: 0, background: "#09121a", color: "#e6edf3" }}>
        {children}
      </body>
    </html>
  );
}
