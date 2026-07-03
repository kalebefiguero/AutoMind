def analisar_equipamento(dados):

    temperatura = dados["temperatura"]
    corrente = dados["corrente"]
    rpm = dados["rpm"]
    health = dados["health"]

    # ===========================
    # CRÍTICO
    # ===========================

    if health < 60:

        return {
            "nivel": "Crítico",
            "icone": "🔴",
            "mensagem": "Alto risco de falha. Recomenda-se inspeção imediata."
        }

    # ===========================
    # ATENÇÃO
    # ===========================

    if health < 85:

        return {
            "nivel": "Atenção",
            "icone": "🟡",
            "mensagem": "Alguns parâmetros estão acima do normal."
        }

    # ===========================
    # ALERTAS ESPECÍFICOS
    # ===========================

    if temperatura > 65:

        return {
            "nivel": "Temperatura Elevada",
            "icone": "🌡️",
            "mensagem": "Temperatura acima da faixa ideal."
        }

    if corrente > 44:

        return {
            "nivel": "Sobrecarga",
            "icone": "⚡",
            "mensagem": "Consumo de corrente elevado."
        }

    if rpm > 1740:

        return {
            "nivel": "Rotação Elevada",
            "icone": "🌀",
            "mensagem": "RPM acima do esperado."
        }

    # ===========================
    # NORMAL
    # ===========================

    return {
        "nivel": "Excelente",
        "icone": "🟢",
        "mensagem": "Equipamento operando normalmente."
    }