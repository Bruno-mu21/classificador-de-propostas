import json
from pathlib import Path


CUSTO_MAXIMO = 3000
PRAZO_MAXIMO = 5


def carregar_propostas():
    caminho = Path(__file__).with_name("propostas.json")

    with caminho.open("r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def verificar_proposta(proposta):
    motivos = []

    custo = proposta["custo_reais"]
    prazo = proposta["prazo_dias_uteis"]
    pessoas = proposta["pessoas"]

    # Verifica informações ausentes
    if custo is None:
        motivos.append("Custo não informado")

    if prazo is None:
        motivos.append("Prazo de entrega não informado")

    if pessoas is None:
        motivos.append("Número de pessoas não informado")

    # Verifica os limites das propostas completas
    if motivos:
        return motivos

    if custo > CUSTO_MAXIMO:
        motivos.append("Custo superior a R$ 3.000")

    if prazo > PRAZO_MAXIMO:
        motivos.append("Prazo superior a 5 dias úteis")

    return motivos


def classificar_propostas(propostas):
    aprovadas = []
    reprovadas = []

    for proposta in propostas:
        motivos = verificar_proposta(proposta)

        if motivos:
            reprovadas.append((proposta, motivos))
        else:
            aprovadas.append(proposta)

    # Ordena por pessoas, custo e código
    aprovadas.sort(
        key=lambda p: (
            -p["pessoas"],
            p["custo_reais"],
            p["id"]
        )
    )

    return aprovadas, reprovadas


def exibir_resultados(aprovadas, reprovadas):
    print("=" * 55)
    print("CLASSIFICAÇÃO DAS PROPOSTAS APROVADAS")
    print("=" * 55)

    for posicao, proposta in enumerate(aprovadas, start=1):
        print(
            f"{posicao}º - Proposta {proposta['id']} | "
            f"R$ {proposta['custo_reais']} | "
            f"{proposta['prazo_dias_uteis']} dias úteis | "
            f"{proposta['pessoas']} pessoas"
        )

    print("\n" + "=" * 55)
    print("PROPOSTAS FORA DA CLASSIFICAÇÃO")
    print("=" * 55)

    for proposta, motivos in reprovadas:
        print(
            f"Proposta {proposta['id']} - "
            f"{', '.join(motivos)}"
        )


def main():
    propostas = carregar_propostas()

    aprovadas, reprovadas = classificar_propostas(propostas)

    exibir_resultados(aprovadas, reprovadas)


if __name__ == "__main__":
    main()