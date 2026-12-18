from app.db import get_db

def get_summary():
    db = get_db()
    row = db.execute("""
        SELECT COUNT(*) AS total_missions,
               COUNT(DISTINCT country) AS countries,
               ROUND(AVG(budget_billion_usd), 2) AS avg_budget,
               ROUND(AVG(success_rate), 2) AS avg_success,
               ROUND(AVG(duration_days), 1) AS avg_duration,
               MIN(year) AS first_year, MAX(year) AS last_year
        FROM missions
    """).fetchone()
    return dict(row)

def get_yearly_counts():
    rows = get_db().execute("""
        SELECT year, COUNT(*) AS mission_count
        FROM missions GROUP BY year ORDER BY year
    """).fetchall()
    return [dict(r) for r in rows]

def get_country_counts(limit=12):
    rows = get_db().execute("""
        SELECT country, COUNT(*) AS mission_count,
               ROUND(AVG(success_rate), 1) AS avg_success
        FROM missions GROUP BY country
        ORDER BY mission_count DESC, country LIMIT ?
    """, (limit,)).fetchall()
    return [dict(r) for r in rows]

def get_category_counts(column):
    allowed = {"mission_type", "satellite_type", "technology_used", "environmental_impact"}
    if column not in allowed:
        raise ValueError("Unsupported category")
    rows = get_db().execute(
        f"SELECT COALESCE(NULLIF({column}, ''), 'Unknown') AS category, COUNT(*) AS total "
        f"FROM missions GROUP BY category ORDER BY total DESC"
    ).fetchall()
    return [dict(r) for r in rows]

def search_missions(filters, page=1, per_page=20):
    conditions, params = [], []
    for key, value in filters.items():
        if value:
            if key == "q":
                conditions.append("(mission_name LIKE ? OR country LIKE ? OR launch_site LIKE ?)")
                term = f"%{value}%"
                params.extend([term, term, term])
            elif key in {"country", "mission_type", "satellite_type", "technology_used"}:
                conditions.append(f"{key} = ?")
                params.append(value)
            elif key == "year":
                conditions.append("year = ?")
                params.append(int(value))
    where = (" WHERE " + " AND ".join(conditions)) if conditions else ""
    db = get_db()
    total = db.execute("SELECT COUNT(*) FROM missions" + where, params).fetchone()[0]
    rows = db.execute(
        "SELECT * FROM missions" + where + " ORDER BY year DESC, mission_id DESC LIMIT ? OFFSET ?",
        (*params, per_page, (page - 1) * per_page)
    ).fetchall()
    return [dict(r) for r in rows], total

def get_filter_options():
    db = get_db()
    result = {}
    for field in ("country", "mission_type", "satellite_type", "technology_used"):
        result[field] = [r[0] for r in db.execute(
            f"SELECT DISTINCT {field} FROM missions WHERE {field} IS NOT NULL AND {field} != '' ORDER BY {field}"
        ).fetchall()]
    return result

def get_opportunity_indicators():
    db = get_db()
    technologies = db.execute("""
        SELECT technology_used AS name, COUNT(*) AS missions,
               ROUND(AVG(success_rate), 1) AS avg_success,
               ROUND(AVG(budget_billion_usd), 2) AS avg_budget
        FROM missions WHERE technology_used IS NOT NULL AND technology_used != ''
        GROUP BY technology_used ORDER BY missions DESC
    """).fetchall()
    mission_types = db.execute("""
        SELECT mission_type AS name, COUNT(*) AS missions,
               ROUND(AVG(success_rate), 1) AS avg_success,
               ROUND(AVG(budget_billion_usd), 2) AS avg_budget
        FROM missions WHERE mission_type IS NOT NULL AND mission_type != ''
        GROUP BY mission_type ORDER BY missions DESC
    """).fetchall()
    country_pairs = db.execute("""
        SELECT country, COUNT(*) AS missions, ROUND(AVG(success_rate), 1) AS avg_success
        FROM missions GROUP BY country ORDER BY missions DESC LIMIT 10
    """).fetchall()
    impact = db.execute("""
        SELECT environmental_impact AS name, COUNT(*) AS missions
        FROM missions GROUP BY environmental_impact ORDER BY missions DESC
    """).fetchall()
    return {
        "technologies": [dict(r) for r in technologies],
        "mission_types": [dict(r) for r in mission_types],
        "countries": [dict(r) for r in country_pairs],
        "impact": [dict(r) for r in impact],
    }

def get_mission(mission_id):
    row = get_db().execute("SELECT * FROM missions WHERE mission_id = ?", (mission_id,)).fetchone()
    return dict(row) if row else None

def get_quality_report():
    row = get_db().execute("SELECT report_json FROM data_quality ORDER BY created_at DESC LIMIT 1").fetchone()
    return row[0] if row else None
