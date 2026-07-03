import random


def simular_equipamento(equipamento):

    tipo = equipamento.tipo.lower()

    status = "Operando"
    health = 100

    # ===========================
    # MOTOR
    # ===========================

    if tipo == "motor":

        corrente = round(random.uniform(40, 45), 1)
        temperatura = round(random.uniform(58, 68), 1)
        rpm = random.randint(1725, 1755)

        if temperatura > 65:
            health -= 25

        if corrente > 44:
            health -= 20

        if rpm > 1740:
            health -= 15

    # ===========================
    # ESTEIRA
    # ===========================

    elif tipo == "esteira":

        corrente = round(random.uniform(8, 12), 1)
        temperatura = round(random.uniform(30, 38), 1)
        rpm = random.randint(900, 980)

        if temperatura > 36:
            health -= 20

        if corrente > 11:
            health -= 15

    # ===========================
    # VENTILADOR
    # ===========================

    elif tipo == "ventilador":

        corrente = round(random.uniform(5, 8), 1)
        temperatura = round(random.uniform(28, 35), 1)
        rpm = random.randint(1450, 1480)

        if temperatura > 33:
            health -= 20

        if corrente > 7:
            health -= 15

    # ===========================
    # COMPRESSOR
    # ===========================

    elif tipo == "compressor":

        corrente = round(random.uniform(55, 70), 1)
        temperatura = round(random.uniform(65, 82), 1)
        rpm = random.randint(3550, 3650)

        if temperatura > 78:
            health -= 25

        if corrente > 65:
            health -= 20

        if rpm > 3600:
            health -= 15

    # ===========================
    # OUTROS
    # ===========================

    else:

        corrente = round(random.uniform(10, 20), 1)
        temperatura = round(random.uniform(35, 45), 1)
        rpm = random.randint(1000, 1500)

        if temperatura > 42:
            health -= 20

        if corrente > 18:
            health -= 15

    # ===========================
    # STATUS + IA
    # ===========================

    if health >= 85:

        status = "Operando"

        ia = {
            "nivel": "Excelente",
            "icone": "🟢",
            "mensagem": "Equipamento operando dentro dos parâmetros."
        }

    elif health >= 60:

        status = "Atenção"

        ia = {
            "nivel": "Atenção",
            "icone": "🟡",
            "mensagem": "Alguns parâmetros começaram a sair do padrão."
        }

    else:

        status = "Crítico"

        ia = {
            "nivel": "Crítico",
            "icone": "🔴",
            "mensagem": "Alto risco de falha. Recomenda-se inspeção imediata."
        }

    health = max(0, min(100, health))

    return {
        "corrente": corrente,
        "temperatura": temperatura,
        "rpm": rpm,
        "status": status,
        "health": health,
        "ia": ia
    }