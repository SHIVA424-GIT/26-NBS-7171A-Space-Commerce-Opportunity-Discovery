import json
from flask import Blueprint, render_template
from app.repositories.mission_repository import get_summary, get_yearly_counts, get_country_counts, get_category_counts

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def dashboard():
    summary = get_summary()
    yearly = get_yearly_counts()
    countries = get_country_counts()
    categories = {
        "mission_types": get_category_counts("mission_type"),
        "technologies": get_category_counts("technology_used"),
        "satellite_types": get_category_counts("satellite_type"),
        "environmental_impact": get_category_counts("environmental_impact"),
    }
    return render_template("dashboard.html", summary=summary, yearly=yearly,
                           countries=countries, categories=categories)
