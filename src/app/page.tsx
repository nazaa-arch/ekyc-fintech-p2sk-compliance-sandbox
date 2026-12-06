import { getSampleAssessment } from "@/lib/compliance";

export default function HomePage() {
  const report = getSampleAssessment();

  return (
    <main style={{ maxWidth: 960, margin: "0 auto", padding: "2rem" }}>
      <h1 style={{ marginBottom: "0.25rem" }}>e-KYC &amp; Fintech AI Compliance Sandbox (UU P2SK)</h1>
      <p style={{ color: "#8b949e", marginTop: 0 }}>
        Institution: <strong>{report.institution_name}</strong> | Risk Score:{" "}
        <strong>{report.risk_score}/100</strong> | Status: <strong>{report.readiness_status.toUpperCase()}</strong>
      </p>

      <section style={{ display: "grid", gap: "1rem", marginTop: "1.5rem" }}>
        {report.findings.map((item) => (
          <article
            key={item.control_id}
            style={{ background: "#111d29", padding: "1rem", borderRadius: 8, border: "1px solid #233647" }}
          >
            <div style={{ fontSize: 12, color: "#f97316", textTransform: "uppercase", fontWeight: 700 }}>
              {item.severity} · {item.control_id} · {item.domain}
            </div>
            <p style={{ margin: "0.5rem 0" }}>{item.message}</p>
            <p style={{ margin: 0, color: "#34d399", fontSize: 14 }}>
              <strong>Remediation:</strong> {item.remediation}
            </p>
          </article>
        ))}
      </section>
    </main>
  );
}
