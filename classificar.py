import json
import sys
from pathlib import Path

CUSTO_MAXIMO = 3000
PRAZO_MAXIMO = 5
CAMPOS = {
    "custo_reais": "custo",
    "prazo_dias_uteis": "prazo de entrega",
    "pessoas": "número de pessoas",
}


def carregar(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def motivos_de_exclusao(proposta):
    faltantes = [nome for campo, nome in CAMPOS.items() if proposta.get(campo) is None]
    if faltantes:
        return ["dado não informado: " + ", ".join(faltantes)]
    motivos = []
    if proposta["custo_reais"] > CUSTO_MAXIMO:
        motivos.append(f"custo R$ {proposta['custo_reais']} acima do limite de R$ {CUSTO_MAXIMO}")
    if proposta["prazo_dias_uteis"] > PRAZO_MAXIMO:
        motivos.append(f"prazo de {proposta['prazo_dias_uteis']} dias úteis acima do limite de {PRAZO_MAXIMO}")
    return motivos


def classificar(propostas):
    aprovadas, excluidas = [], []
    for proposta in propostas:
        motivos = motivos_de_exclusao(proposta)
        if motivos:
            excluidas.append((proposta, motivos))
        else:
            aprovadas.append(proposta)
    aprovadas.sort(key=lambda p: (-p["pessoas"], p["custo_reais"], p["id"]))
    excluidas.sort(key=lambda item: item[0]["id"])
    return aprovadas, excluidas


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "propostas.json"
    aprovadas, excluidas = classificar(carregar(caminho))

    print("Propostas aprovadas, em ordem:")
    for posicao, p in enumerate(aprovadas, start=1):
        print(
            f"{posicao}º {p['id']} | custo R$ {p['custo_reais']} | "
            f"prazo {p['prazo_dias_uteis']} dias úteis | {p['pessoas']} pessoas"
        )
    if not aprovadas:
        print("(nenhuma)")

    print("\nPropostas fora da classificação:")
    for p, motivos in excluidas:
        print(f"{p['id']}: " + "; ".join(motivos))
    if not excluidas:
        print("(nenhuma)")


if __name__ == "__main__":
    main()
