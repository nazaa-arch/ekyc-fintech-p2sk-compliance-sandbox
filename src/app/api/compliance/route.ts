import { NextResponse } from "next/server";
import { getSampleAssessment } from "@/lib/compliance";

export async function GET() {
  return NextResponse.json(getSampleAssessment(), { status: 200 });
}

export async function POST(request: Request) {
  const body = (await request.json()) as {
    institution_name?: string;
    false_accept_rate?: number;
    deepfake_attack_pass_rate?: number;
    has_explainability_artifacts?: boolean;
  };
  const far = Number(body.false_accept_rate ?? 0.005);
  const pad = Number(body.deepfake_attack_pass_rate ?? 0.01);
  const xai = body.has_explainability_artifacts ?? true;

  let risk = 0;
  if (far > 0.01) risk += 20;
  if (pad > 0.02) risk += 25;
  if (!xai) risk += 15;

  const readiness_status = risk === 0 ? "compliant" : risk <= 20 ? "conditional" : "non_compliant";
  return NextResponse.json({
    institution_name: body.institution_name ?? "Fintech Sandbox Applicant",
    risk_score: risk,
    readiness_status,
  });
}
