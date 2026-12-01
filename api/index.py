from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="TalentPulse AI")


class EmployeeInput(BaseModel):
    # Ranges mirror the limits on the frontend form, so bad input gets a clear 422
    age: int = Field(..., ge=18, le=60)
    monthly_income: float = Field(..., ge=0, le=10_000_000)
    years_at_company: int = Field(..., ge=0, le=50)
    months_at_company: int = Field(..., ge=0, le=11)
    overtime: int = Field(..., ge=0, le=1)             # 1 = Yes, 0 = No
    job_satisfaction: int = Field(..., ge=1, le=4)     # 1 to 4
    work_life_balance: int = Field(..., ge=1, le=4)    # 1 to 4


STABLE_ACTIONS = [
    "Maintain current talent engagement cadence and quarterly performance reviews.",
    "Offer specialized technical certifications to encourage long-term retention.",
    "Recognize contributions in team forums to reinforce organizational loyalty.",
    "Review career trajectory periodically during annual appraisal cycles.",
]


def compute_risk(data: EmployeeInput) -> dict:
    base_score = 0.15
    factors = []
    risk_actions = []   # actions that respond to an identified risk driver

    total_months = (data.years_at_company * 12) + data.months_at_company

    # 1. Overtime
    if data.overtime == 1:
        base_score += 0.25
        factors.append("High Overtime Frequency & Workload Pressure")
        risk_actions.append("Implement mandatory rest periods and redistribute project bandwidth to reduce burnout.")

    # 2. Job satisfaction
    if data.job_satisfaction <= 2:
        base_score += 0.20
        factors.append("Low Job & Role Satisfaction")
        risk_actions.append("Conduct a 1-on-1 Stay Interview to identify role blockers and realign daily tasks with career goals.")

    # 3. Work-life balance
    if data.work_life_balance <= 2:
        base_score += 0.15
        factors.append("Sub-optimal Work-Life Balance")
        risk_actions.append("Introduce flexible working schedules or hybrid work flexibility to support baseline wellness.")

    # 4. Compensation band (INR)
    if data.monthly_income < 30000:
        base_score += 0.15
        factors.append("Compensation Below Market Benchmark (Under ₹30k)")
        risk_actions.append("Trigger an immediate compensation review against current industry salary bands.")

    # 5. Tenure
    if total_months < 24:
        base_score += 0.10
        factors.append("Early Career/Tenure Flight Risk (< 2 Years)")
        risk_actions.append("Assign a mentor and a structured 90-day growth plan to strengthen early-tenure engagement.")

    probability = min(max(base_score, 0.05), 0.95)
    is_high_risk = probability >= 0.45

    # Risk tier. Actions that answer a real risk driver always come first,
    # then generic retention actions fill the list up to 4 points.
    if probability > 0.60:
        risk_level = "CRITICAL"
        header = ["🚨 Immediate Intervention: Escalate retention risk to HR Business Partner within 48 hours."]
    elif probability >= 0.45:
        risk_level = "WARNING"
        header = ["⚠️ Active Monitoring: Schedule monthly manager check-ins to track morale and sentiment."]
    else:
        risk_level = "STABLE"
        header = []

    actions = header + risk_actions
    for filler in STABLE_ACTIONS:
        if len(actions) >= 4:
            break
        actions.append(filler)
    final_actions = actions[:4]

    return {
        "attrition_risk": "High Risk" if is_high_risk else "Low Risk",
        "probability_percent": round(probability * 100, 1),
        "risk_level": risk_level,
        "key_risk_drivers": factors if factors else ["No critical risk drivers identified. Employee profile indicates high stability."],
        "recommended_actions": final_actions,
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/predict")
@app.post("/predict")
def predict_attrition(data: EmployeeInput):
    return compute_risk(data)
