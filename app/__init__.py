from flask import Flask

def create_app():
    app = Flask(__name__)
    from app.routes.api import api_bp
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.get("/")
    def home():
        page = (
            "<!doctype html><meta charset='utf-8'>"
            "<title>Student Academic API</title>"
            "<body style='font-family:system-ui;max-width:640px;margin:48px auto;padding:0 16px'>"
            "<h1>Student Academic API</h1>"
            "<p>A Flask REST API by Om Laware. Try these endpoints:</p>"
            "<ul>"
            "<li><a href='/api/health'>/api/health</a></li>"
            "<li><a href='/api/students'>/api/students</a></li>"
            "<li><a href='/api/courses'>/api/courses</a></li>"
            "</ul>"
            "<p><a href='https://github.com/omlaware07-code/student-academic-devops'>Source code</a></p>"
        )
        return page

    return app
