"""e-KYC spoofing resilience, algorithmic transparency, and UU P2SK cyber-governance evaluator."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass(frozen=True)
class BiometricMetrics:
    """Liveness and presentation attack detection (PAD) metrics."""

    false_accept_rate: float  # FAR (0.0 - 1.0), target <= 0.01 (1%)
    false_reject_rate: float  # FRR (0.0 - 1.0), target <= 0.05 (5%)
    deepfake_attack_pass_rate: float  # APCER (0.0 - 1.0), target <= 0.02 (2%)


@dataclass(frozen=True)
class EkycSubmission:
    """Fintech e-KYC & AI governance self-assessment payload."""

    institution_name: str
    biometrics: BiometricMetrics
    has_explainability_artifacts: bool
    has_human_override_sla: bool
    human_override_sla_hours: float
    p2sk_controls: Dict[str, bool] = field(default_factory=dict)


REQUIRED_P2SK_CONTROLS: Dict[str, str] = {
    "biometric_template_encryption": "Biometric templates encrypted at rest & in transit (AES-256 / TLS 1.3).",
    "incident_reporting_24h": "Cyber incident reporting workflow ready within 24 hours to OJK/BI.",
    "data_residency_id": "Primary e-KYC PII and audit logs stored in Indonesian data centers.",
    "independent_penetration_test": "Annual independent penetration test & red-team PAD audit completed.",
    "consent_audit_trail": "Verifiable customer consent and purpose-limitation audit trail.",
}


@dataclass
class AuditFinding:
    domain: str  # "biometric_spoofing" | "algorithmic_transparency" | "cyber_governance"
    severity: str  # "medium" | "high" | "critical"
    control_id: str
    message: str
    remediation: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "domain": self.domain,
            "severity": self.severity,
            "control_id": self.control_id,
            "message": self.message,
            "remediation": self.remediation,
        }


@dataclass
class ComplianceAssessment:
    institution_name: str
    risk_score: int  # 0 (lowest risk) to 100 (highest risk)
    readiness_status: str  # "compliant" | "conditional" | "non_compliant"
    findings: List[AuditFinding] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "institution_name": self.institution_name,
            "risk_score": self.risk_score,
            "readiness_status": self.readiness_status,
            "finding_count": len(self.findings),
            "findings": [f.to_dict() for f in self.findings],
        }


def evaluate_p2sk_compliance(submission: EkycSubmission) -> ComplianceAssessment:
    """Evaluate e-KYC & fintech AI controls against UU P2SK compliance benchmarks."""
    findings: List[AuditFinding] = []
    risk = 0

    bio = submission.biometrics
    if bio.false_accept_rate > 0.01:
        risk += 20
        findings.append(
            AuditFinding(
                domain="biometric_spoofing",
                severity="critical",
                control_id="EKYC-FAR-01",
                message=f"FAR {bio.false_accept_rate:.2%} exceeds maximum 1.00% threshold.",
                remediation="Tighten biometric similarity threshold and re-calibrate matching model.",
            )
        )
    if bio.false_reject_rate > 0.05:
        risk += 10
        findings.append(
            AuditFinding(
                domain="biometric_spoofing",
                severity="medium",
                control_id="EKYC-FRR-02",
                message=f"FRR {bio.false_reject_rate:.2%} exceeds 5.00% usability threshold.",
                remediation="Improve low-light image capture guidance and fallback manual verification.",
            )
        )
    if bio.deepfake_attack_pass_rate > 0.02:
        risk += 25
        findings.append(
            AuditFinding(
                domain="biometric_spoofing",
                severity="critical",
                control_id="EKYC-PAD-03",
                message=f"Deepfake/PAD attack pass rate {bio.deepfake_attack_pass_rate:.2%} exceeds 2.00%.",
                remediation="Deploy active challenge-response liveness & ISO/IEC 30107-3 Level 2 PAD.",
            )
        )

    if not submission.has_explainability_artifacts:
        risk += 15
        findings.append(
            AuditFinding(
                domain="algorithmic_transparency",
                severity="high",
                control_id="AI-XAI-01",
                message="Missing algorithmic explainability documentation / reason codes for rejections.",
                remediation="Publish model card, decision reason codes, and bias testing logs.",
            )
        )

    if not submission.has_human_override_sla or submission.human_override_sla_hours > 24.0:
        risk += 15
        findings.append(
            AuditFinding(
                domain="algorithmic_transparency",
                severity="high",
                control_id="AI-HITL-02",
                message="Human-in-the-loop override SLA missing or exceeds 24 hours.",
                remediation="Establish <= 24h manual review escalation queue for contested e-KYC rejections.",
            )
        )

    for key, desc in REQUIRED_P2SK_CONTROLS.items():
        if not submission.p2sk_controls.get(key, False):
            risk += 8
            findings.append(
                AuditFinding(
                    domain="cyber_governance",
                    severity="high" if key in ("biometric_template_encryption", "incident_reporting_24h") else "medium",
                    control_id=f"P2SK-{key.upper()}",
                    message=f"Control not satisfied: {desc}",
                    remediation=f"Implement and document evidence for '{key}' before sandbox graduation.",
                )
            )

    risk = min(100, risk)
    if risk <= 15 and not any(f.severity == "critical" for f in findings):
        status = "compliant"
    elif risk <= 45 and not any(f.severity == "critical" for f in findings):
        status = "conditional"
    else:
        status = "non_compliant"

    return ComplianceAssessment(
        institution_name=submission.institution_name,
        risk_score=risk,
        readiness_status=status,
        findings=findings,
    )


def render_compliance_markdown(assessment: ComplianceAssessment) -> str:
    lines = [
        f"# UU P2SK e-KYC & Fintech AI Compliance Report",
        f"- **Institution**: {assessment.institution_name}",
        f"- **Risk Score**: `{assessment.risk_score}/100`",
        f"- **Readiness Status**: `{assessment.readiness_status.upper()}`",
        "",
    ]
    if not assessment.findings:
        lines.append("All e-KYC spoofing, algorithmic transparency, and UU P2SK governance checks passed.")
        return "\n".join(lines)

    lines.append("## Audit Findings")
    for idx, f in enumerate(assessment.findings, start=1):
        lines.append(f"{idx}. **[{f.severity.upper()}] {f.control_id}** ({f.domain}): {f.message}")
        lines.append(f"   - Remediation: {f.remediation}")
    return "\n".join(lines)
