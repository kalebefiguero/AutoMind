from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    jsonify
)

from app.forms.equipment_form import EquipmentForm
from app.database import db
from app.database.models import Equipamento, Leitura, Evento

from app.services.simulator import simular_equipamento
from app.services.nexus_ai import analisar_equipamento
from app.services.diagnostico import gerar_diagnostico
from app.services.eventos import registrar_evento
from app.services.os_service import criar_os
from app.database.models import OrdemServico


equipamentos = Blueprint("equipamentos", __name__)


# =====================================================
# LISTA DE EQUIPAMENTOS
# =====================================================

@equipamentos.route("/equipamentos")
def listar_equipamentos():

    equipamentos_lista = Equipamento.query.all()

    return render_template(
        "pages/equipamentos.html",
        equipamentos=equipamentos_lista
    )


# =====================================================
# NOVO EQUIPAMENTO
# =====================================================

@equipamentos.route("/equipamentos/novo", methods=["GET", "POST"])
def novo_equipamento():

    form = EquipmentForm()

    if form.validate_on_submit():

        equipamento = Equipamento(

            tag=form.tag.data,
            nome=form.nome.data,
            tipo=form.tipo.data,
            setor=form.setor.data,
            fabricante=form.fabricante.data,
            modelo=form.modelo.data,
            corrente=form.corrente.data or 0,
            temperatura=form.temperatura.data or 0,
            rpm=form.rpm.data or 0,

        )

        db.session.add(equipamento)
        db.session.commit()

        return redirect(url_for("equipamentos.listar_equipamentos"))

    return render_template(
        "pages/cadastro_equipamento.html",
        form=form
    )


# =====================================================
# EXCLUIR
# =====================================================

@equipamentos.route("/equipamentos/excluir/<int:id>")
def excluir_equipamento(id):

    equipamento = Equipamento.query.get_or_404(id)

    db.session.delete(equipamento)
    db.session.commit()

    return redirect(url_for("equipamentos.listar_equipamentos"))


# =====================================================
# MONITORAMENTO
# =====================================================

@equipamentos.route("/monitoramento")
def monitoramento():

    equipamentos_lista = Equipamento.query.all()

    return render_template(
        "pages/monitoramento.html",
        equipamentos=equipamentos_lista
    )


# =====================================================
# PÁGINA DO EQUIPAMENTO
# =====================================================

@equipamentos.route("/equipamentos/<int:id>")
def visualizar_equipamento(id):

    equipamento = Equipamento.query.get_or_404(id)

    return render_template(
        "pages/equipamento.html",
        equipamento=equipamento
    )


# =====================================================
# API - EQUIPAMENTO
# =====================================================

@equipamentos.route("/api/equipamento/<int:id>")
def api_equipamento(id):

    equipamento = Equipamento.query.get_or_404(id)

    dados = simular_equipamento(equipamento)

    dados["ia"] = analisar_equipamento(dados)

    dados["diagnostico"] = gerar_diagnostico(dados)

    criar_os(equipamento.id, dados)

    if dados["status"] == "Crítico":

        registrar_evento(
            equipamento.id,
            "Crítico",
            "Equipamento entrou em estado crítico."
        )

    elif dados["status"] == "Atenção":

        registrar_evento(
            equipamento.id,
            "Atenção",
            "Equipamento entrou em estado de atenção."
        )

    leitura = Leitura(

        equipamento_id=equipamento.id,
        corrente=dados["corrente"],
        temperatura=dados["temperatura"],
        rpm=dados["rpm"],
        status=dados["status"]

    )

    db.session.add(leitura)
    db.session.commit()

    return jsonify(dados)


# =====================================================
# API - HISTÓRICO
# =====================================================

@equipamentos.route("/api/historico/<int:id>")
def historico(id):

    leituras = (
        Leitura.query
        .filter_by(equipamento_id=id)
        .order_by(Leitura.id.desc())
        .limit(30)
        .all()
    )

    leituras.reverse()

    return jsonify({

        "temperatura": [l.temperatura for l in leituras],

        "corrente": [l.corrente for l in leituras],

        "rpm": [l.rpm for l in leituras],

        "labels": [
            l.data.strftime("%H:%M:%S")
            for l in leituras
        ]

    })


# =====================================================
# API - EVENTOS
# =====================================================

@equipamentos.route("/api/eventos/<int:id>")
def api_eventos(id):

    eventos = (
        Evento.query
        .filter_by(equipamento_id=id)
        .order_by(Evento.id.desc())
        .limit(20)
        .all()
    )

    return jsonify([

        {

            "tipo": e.tipo,

            "mensagem": e.mensagem,

            "data": e.data.strftime("%H:%M:%S")

        }

        for e in eventos

    ])


# =====================================================
# CENTRO DE CONTROLE
# =====================================================

@equipamentos.route("/planta")
def planta():

    equipamentos_lista = Equipamento.query.all()

    total = len(equipamentos_lista)

    operando = len(
        [e for e in equipamentos_lista if e.status == "Operando"]
    )

    atencao = len(
        [e for e in equipamentos_lista if e.status == "Atenção"]
    )

    criticos = len(
        [e for e in equipamentos_lista if e.status == "Crítico"]
    )

    return render_template(

        "pages/planta.html",

        equipamentos=equipamentos_lista,

        total=total,

        operando=operando,

        atencao=atencao,

        criticos=criticos

    )