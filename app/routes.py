from flask import Blueprint, render_template

from app.database.models import Equipamento

main = Blueprint("main", __name__)


@main.route("/")
def home():

    equipamentos = Equipamento.query.all()

    total = len(equipamentos)

    online = total

    alarmes = 0

    return render_template(
        "pages/home.html",
        total=total,
        online=online,
        alarmes=alarmes
    )