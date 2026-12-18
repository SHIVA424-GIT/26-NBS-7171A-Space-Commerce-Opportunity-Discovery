import os
from flask import Flask

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "local-development-key-change-before-deployment"),
        DATABASE=os.environ.get("DATABASE_PATH", str(PathSafe.database_path())),
        MIN_DATASET_ROWS=int(os.environ.get("MIN_DATASET_ROWS", "2000")),
    )
    if test_config:
        app.config.update(test_config)

    from app.db import close_db
    app.teardown_appcontext(close_db)

    from app.routes.main import main_bp
    from app.routes.missions import missions_bp
    from app.routes.analysis import analysis_bp
    from app.routes.opportunities import opportunities_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(missions_bp, url_prefix="/missions")
    app.register_blueprint(analysis_bp, url_prefix="/analysis")
    app.register_blueprint(opportunities_bp, url_prefix="/opportunities")

    @app.errorhandler(404)
    def not_found(error):
        from flask import render_template
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(error):
        from flask import render_template
        return render_template("errors/500.html"), 500

    return app

class PathSafe:
    @staticmethod
    def database_path():
        return str((__import__("pathlib").Path(__file__).resolve().parent.parent / "data" / "database" / "space_intelligence.db"))
