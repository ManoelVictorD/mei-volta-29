"""Regra de volta ao Simei para MEI desenquadrado (recorte declarado)."""
from __future__ import annotations

LIMITE_2026 = 81000.0
TOLERANCIA = 97200.0
LIMITE_NOVO = 110000.0
PRAZO_PEDIDO = "2027-01-29"
VENCIMENTO_DAS_DEZEMBRO = "2027-01-20"


def avaliar(dados: dict) -> dict:
    """Classifica a faixa de receita de 2026 e monta o checklist de volta."""
    try:
        receita = float(dados.get("receita_2026", 0))
        meses = int(dados.get("meses_atividade", 12))
    except (TypeError, ValueError):
        return {"ok": False, "erro": "Receita e meses precisam ser números."}
    if receita < 0 or not 1 <= meses <= 12:
        return {"ok": False, "erro": "Receita negativa ou meses fora de 1 a 12."}
    proporcional = LIMITE_NOVO * meses / 12
    if receita <= LIMITE_2026:
        faixa, elegivel = "dentro do limite antigo", True
        leitura = "A receita cabe no limite de R$ 81 mil de 2026."
    elif receita <= TOLERANCIA:
        faixa, elegivel = "tolerância de 20 por cento", True
        leitura = "Acima de R$ 81 mil e até R$ 97,2 mil: desenquadramento sem retroagir."
    elif receita <= LIMITE_NOVO:
        faixa, elegivel = "porta de volta de janeiro", True
        leitura = "Até R$ 110 mil em 2026: pedir opção ou retorno ao Simei até 29/01/2027."
    else:
        faixa, elegivel = "acima do limite novo", False
        leitura = "Acima de R$ 110 mil em 2026: a porta de volta não alcança este caso."
    checklist = [
        "Conferir a receita bruta de 2026 mês a mês, sem misturar 2027.",
        "Pagar o DAS de dezembro/2026 até 20/01/2027.",
        "Pedir a opção ou o retorno só no Portal do Simples Nacional, até 29/01/2027.",
        "Nunca informar senha do Gov.br fora do canal oficial.",
    ]
    if dados.get("pendencias"):
        checklist.insert(1, "Regularizar pendências antes do pedido e guardar o comprovante.")
    return {
        "ok": True, "faixa": faixa, "elegivel": elegivel, "leitura": leitura,
        "limite_proporcional_meses": round(proporcional, 2),
        "prazo_pedido": PRAZO_PEDIDO, "vencimento_das": VENCIMENTO_DAS_DEZEMBRO,
        "checklist": checklist,
    }
