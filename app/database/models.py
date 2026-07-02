from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Equipamento(db.Model):

    __tablename__ = "equipamentos"

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(120), nullable=False)

    tipo = db.Column(db.String(80))

    setor = db.Column(db.String(80))

    status = db.Column(db.String(30))

    criticidade = db.Column(db.String(20))

    def __repr__(self):
        return f"<Equipamento {self.nome}>"