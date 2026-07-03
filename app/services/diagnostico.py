def gerar_diagnostico(dados):

    temperatura = dados["temperatura"]
    corrente = dados["corrente"]
    rpm = dados["rpm"]

    causas = []

    if temperatura > 65:
        causas.append({
            "causa": "Rolamento desgastado",
            "probabilidade": 82
        })

        causas.append({
            "causa": "Lubrificação insuficiente",
            "probabilidade": 74
        })

    if corrente > 44:
        causas.append({
            "causa": "Sobrecarga do motor",
            "probabilidade": 88
        })

    if rpm > 1740:
        causas.append({
            "causa": "Desbalanceamento",
            "probabilidade": 69
        })

    return causas