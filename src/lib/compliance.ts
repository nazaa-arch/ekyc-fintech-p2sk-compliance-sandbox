export interface AuditFinding {
  domain: "biometric_spoofing" | "algorithmic_transparency" | "cyber_governance";
  severity: "medium" | "high" | "critical";
  control_id: string;
  message: string;
  remediation: string;
}

export interface ComplianceAssessment {
  institution_name: string;
  risk_score: number;
  readiness_status: "compliant" | "conditional" | "non_compliant";
  finding_count: number;
  findings: AuditFinding[];
}

export function getSampleAssessment(): ComplianceAssessment {
  const findings: AuditFinding[] = [
    {
      domain: "biometric_spoofing",
      severity: "critical",
      control_id: "EKYC-PAD-03",
      message: "Deepfake/PAD attack pass rate 3.50% exceeds 2.00%.",
      remediation: "Deploy active challenge-response liveness & ISO/IEC 30107-3 Level 2 PAD.",
    },
    {
      domain: "cyber_governance",
      severity: "medium",
      control_id: "P2SK-INDEPENDENT_PENETRATION_TEST",
      message: "Control not satisfied: Annual independent penetration test & red-team PAD audit completed.",
      remediation: "Implement and document evidence for 'independent_penetration_test' before sandbox graduation.",
    },
  ];

  return {
    institution_name: "PT Fintech Nusantara Demo",
    risk_score: 33,
    readiness_status: "non_compliant",
    finding_count: findings.length,
    findings,
  };
}
