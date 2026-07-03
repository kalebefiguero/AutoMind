from flask import Flask

from config import Config

from app.database import db
from app.routes import main
from app.equipamentos.routes import equipamentos


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(main)
    app.register_blueprint(equipamentos)

    with app.app_context():
        db.create_all()

    return app