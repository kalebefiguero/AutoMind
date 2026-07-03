from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length


class EquipmentForm(FlaskForm):

    tag = StringField(
        "TAG",
        validators=[DataRequired(), Length(max=20)]
    )

    nome = StringField(
        "Nome",
        validators=[DataRequired(), Length(max=100)]
    )

    tipo = StringField(
        "Tipo",
        validators=[DataRequired()]
    )

    setor = StringField(
        "Setor",
        validators=[DataRequired()]
    )

    fabricante = StringField(
        "Fabricante",
        validators=[DataRequired()]
    )

    modelo = StringField(
        "Modelo",
        validators=[DataRequired()]
    )

    corrente = StringField("Corrente")

    temperatura = StringField("Temperatura")

    rpm = StringField("RPM")

    submit = SubmitField("Salvar Equipamento")
