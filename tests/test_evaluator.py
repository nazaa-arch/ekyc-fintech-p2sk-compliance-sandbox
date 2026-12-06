import unittest

from p2sk_sandbox import (
    BiometricMetrics,
    EkycSubmission,
    evaluate_p2sk_compliance,
    render_compliance_markdown,
)
from p2sk_sandbox.cli import sample_submission
from p2sk_sandbox.evaluator import REQUIRED_P2SK_CONTROLS


class TestP2SKComplianceSandbox(unittest.TestCase):
    def _all_controls_true(self) -> dict[str, bool]:
        return {k: True for k in REQUIRED_P2SK_CONTROLS}

    def test_fully_compliant_submission(self) -> None:
        sub = EkycSubmission(
            institution_name="PT Bank Digital Patuh",
            biometrics=BiometricMetrics(
                false_accept_rate=0.004,
                false_reject_rate=0.02,
                deepfake_attack_pass_rate=0.005,
            ),
            has_explainability_artifacts=True,
            has_human_override_sla=True,
            human_override_sla_hours=8.0,
            p2sk_controls=self._all_controls_true(),
        )
        res = evaluate_p2sk_compliance(sub)
        self.assertEqual(res.readiness_status, "compliant")
        self.assertEqual(res.risk_score, 0)
        self.assertEqual(len(res.findings), 0)

    def test_spoofing_and_far_failure_marks_non_compliant(self) -> None:
        sub = EkycSubmission(
            institution_name="PT Fintech Rentan",
            biometrics=BiometricMetrics(
                false_accept_rate=0.025,
                false_reject_rate=0.03,
                deepfake_attack_pass_rate=0.06,
            ),
            has_explainability_artifacts=True,
            has_human_override_sla=True,
            human_override_sla_hours=12.0,
            p2sk_controls=self._all_controls_true(),
        )
        res = evaluate_p2sk_compliance(sub)
        self.assertEqual(res.readiness_status, "non_compliant")
        ids = {f.control_id for f in res.findings}
        self.assertIn("EKYC-FAR-01", ids)
        self.assertIn("EKYC-PAD-03", ids)

    def test_missing_explainability_and_slow_override_sla(self) -> None:
        sub = EkycSubmission(
            institution_name="PT Pinjol Opak",
            biometrics=BiometricMetrics(0.005, 0.03, 0.01),
            has_explainability_artifacts=False,
            has_human_override_sla=True,
            human_override_sla_hours=48.0,
            p2sk_controls=self._all_controls_true(),
        )
        res = evaluate_p2sk_compliance(sub)
        self.assertEqual(res.readiness_status, "conditional")
        ids = {f.control_id for f in res.findings}
        self.assertIn("AI-XAI-01", ids)
        self.assertIn("AI-HITL-02", ids)

    def test_missing_p2sk_controls_increase_risk(self) -> None:
        controls = self._all_controls_true()
        controls["biometric_template_encryption"] = False
        controls["incident_reporting_24h"] = False
        sub = EkycSubmission(
            institution_name="PT Dompet Digital",
            biometrics=BiometricMetrics(0.005, 0.02, 0.01),
            has_explainability_artifacts=True,
            has_human_override_sla=True,
            human_override_sla_hours=6.0,
            p2sk_controls=controls,
        )
        res = evaluate_p2sk_compliance(sub)
        self.assertEqual(res.risk_score, 16)
        self.assertEqual(res.readiness_status, "conditional")

    def test_markdown_report_rendering(self) -> None:
        res = evaluate_p2sk_compliance(sample_submission())
        md = render_compliance_markdown(res)
        self.assertIn("UU P2SK e-KYC & Fintech AI Compliance Report", md)
        self.assertIn("EKYC-PAD-03", md)
        self.assertIn("Remediation:", md)


if __name__ == "__main__":
    unittest.main()
