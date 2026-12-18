import csv
import io
from flask import Blueprint, render_template, request, Response, abort
from app.repositories.mission_repository import search_missions, get_filter_options, get_mission

missions_bp = Blueprint("missions", __name__)

@missions_bp.route("/")
def index():
    filters = {key: request.args.get(key, "").strip() for key in
               ("q", "country", "mission_type", "satellite_type", "technology_used", "year")}
    page = max(1, request.args.get("page", 1, type=int))
    rows, total = search_missions(filters, page=page)
    options = get_filter_options()
    years = sorted({int(r["year"]) for r in rows}, reverse=True)
    return render_template("missions/index.html", missions=rows, total=total,
                           page=page, pages=max(1, (total + 19) // 20),
                           filters=filters, options=options, years=years)

@missions_bp.route("/<int:mission_id>")
def detail(mission_id):
    mission = get_mission(mission_id)
    if not mission:
        abort(404)
    return render_template("missions/detail.html", mission=mission)

@missions_bp.route("/export.csv")
def export_csv():
    rows, total = search_missions({}, page=1, per_page=1000000)
    output = io.StringIO()
    fields = ["mission_id", "country", "year", "mission_name", "mission_type", "launch_site",
              "satellite_type", "budget_billion_usd", "success_rate", "technology_used",
              "environmental_impact", "collaborating_countries", "duration_days"]
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    return Response(output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=missions_export.csv"})
