from app.database import db
from app.database.models import Evento


def registrar_evento(equipamento_id, tipo, mensagem):

    evento = Evento(
        equipamento_id=equipamento_id,
        tipo=tipo,
        mensagem=mensagem
    )

    db.session.add(evento)