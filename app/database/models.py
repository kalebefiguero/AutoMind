from . import db
from datetime import datetime


class Equipamento(db.Model):

    __tablename__ = "equipamentos"

    id = db.Column(db.Integer, primary_key=True)

    tag = db.Column(db.String(20), unique=True, nullable=False)

    nome = db.Column(db.String(100), nullable=False)

    tipo = db.Column(db.String(50))

    setor = db.Column(db.String(80))

    fabricante = db.Column(db.String(80))

    modelo = db.Column(db.String(80))

    corrente = db.Column(db.Float, default=0)

    temperatura = db.Column(db.Float, default=0)

    rpm = db.Column(db.Integer, default=0)

    status = db.Column(db.String(20), default="Operando")

    leituras = db.relationship(
    "Leitura",
    backref="equipamento",
    lazy=True
)

    from datetime import datetime


class Leitura(db.Model):

    __tablename__ = "leituras"

    id = db.Column(db.Integer, primary_key=True)

    equipamento_id = db.Column(
        db.Integer,
        db.ForeignKey("equipamentos.id")
    )

    corrente = db.Column(db.Float)

    temperatura = db.Column(db.Float)

    rpm = db.Column(db.Integer)

    status = db.Column(db.String(30))

    data = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    class Evento(db.Model):

        __tablename__ = "eventos"

        id = db.Column(db.Integer, primary_key=True)

        equipamento_id = db.Column(
            db.Integer,
            db.ForeignKey("equipamentos.id")
    )

        tipo = db.Column(db.String(50))

        mensagem = db.Column(db.String(250))

        data = db.Column(
            db.DateTime,
            default=datetime.utcnow
    )
        
    class OrdemServico(db.Model):

        __tablename__ = "ordens_servico"

    id = db.Column(db.Integer, primary_key=True)

    equipamento_id = db.Column(
        db.Integer,
        db.ForeignKey("equipamentos.id")
    )

    prioridade = db.Column(db.String(20))

    descricao = db.Column(db.String(300))

    status = db.Column(
        db.String(30),
        default="Aberta"
    )

    data = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )