from flask import Blueprint, render_template
from app.repositories.mission_repository import get_yearly_counts, get_country_counts, get_category_counts, get_summary

analysis_bp = Blueprint("analysis", __name__)

@analysis_bp.route("/")
def index():
    return render_template("analysis.html",
        summary=get_summary(),
        yearly=get_yearly_counts(),
        countries=get_country_counts(20),
        mission_types=get_category_counts("mission_type"),
        technologies=get_category_counts("technology_used"),
        impacts=get_category_counts("environmental_impact"))
