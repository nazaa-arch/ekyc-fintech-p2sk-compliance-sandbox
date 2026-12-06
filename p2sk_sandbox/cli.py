"""CLI for running UU P2SK e-KYC & Fintech AI compliance evaluations."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .evaluator import (
    BiometricMetrics,
    EkycSubmission,
    evaluate_p2sk_compliance,
    render_compliance_markdown,
)


def sample_submission() -> EkycSubmission:
    return EkycSubmission(
        institution_name="PT Fintech Nusantara Demo",
        biometrics=BiometricMetrics(
            false_accept_rate=0.008,
            false_reject_rate=0.04,
            deepfake_attack_pass_rate=0.035,
        ),
        has_explainability_artifacts=True,
        has_human_override_sla=True,
        human_override_sla_hours=12.0,
        p2sk_controls={
            "biometric_template_encryption": True,
            "incident_reporting_24h": True,
            "data_residency_id": True,
            "independent_penetration_test": False,
            "consent_audit_trail": True,
        },
    )


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="UU P2SK e-KYC Compliance Sandbox CLI")
    parser.add_argument("--input", type=str, help="Path to JSON submission file")
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    args = parser.parse_args(argv)

    if args.input:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        sub = EkycSubmission(
            institution_name=raw["institution_name"],
            biometrics=BiometricMetrics(**raw["biometrics"]),
            has_explainability_artifacts=bool(raw["has_explainability_artifacts"]),
            has_human_override_sla=bool(raw["has_human_override_sla"]),
            human_override_sla_hours=float(raw.get("human_override_sla_hours", 24.0)),
            p2sk_controls=dict(raw.get("p2sk_controls", {})),
        )
    else:
        sub = sample_submission()

    assessment = evaluate_p2sk_compliance(sub)
    if args.format == "json":
        print(json.dumps(assessment.to_dict(), indent=2))
    else:
        print(render_compliance_markdown(assessment))
    return 0 if assessment.readiness_status == "compliant" else 1


if __name__ == "__main__":
    sys.exit(main())
