from flask import Blueprint, render_template
from app.repositories.mission_repository import get_opportunity_indicators

opportunities_bp = Blueprint("opportunities", __name__)

@opportunities_bp.route("/")
def index():
    data = get_opportunity_indicators()
    scored = []
    for item in data["technologies"]:
        # Transparent screening heuristic: frequency and reported average success.
        # It is a prioritisation signal, not evidence of customer demand or investment return.
        frequency_score = min(100, item["missions"] / max(1, sum(x["missions"] for x in data["technologies"])) * 100 * 3)
        success_score = item["avg_success"] or 0
        score = round((0.4 * frequency_score) + (0.6 * success_score), 1)
        scored.append({**item, "frequency_score": round(frequency_score, 1), "score": score})
    scored.sort(key=lambda x: x["score"], reverse=True)
    return render_template("opportunities.html", data=data, scored=scored)
