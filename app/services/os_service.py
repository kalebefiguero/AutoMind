from app.database import db
from app.database.models import OrdemServico


def criar_os(equipamento_id, dados):

    if dados["health"] > 60:
        return

    os = OrdemServico(

        equipamento_id=equipamento_id,

        prioridade="Alta",

        descricao=(
            "Health Score abaixo de 60%. "
            "Inspecionar rolamentos, lubrificação "
            "e alinhamento."
        )

    )

    db.session.add(os)