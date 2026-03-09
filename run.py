import os
from src.converter import csv_para_json


def main():

    pasta_entrada = "entrada"
    pasta_saida = "saida"

    os.makedirs(pasta_saida, exist_ok=True)

    arquivos = [f for f in os.listdir(pasta_entrada) if f.endswith(".csv")]

    if not arquivos:
        print("Nenhum CSV encontrado na pasta 'entrada'")
        return

    for arquivo in arquivos:

        caminho_csv = os.path.join(pasta_entrada, arquivo)

        nome_base = os.path.splitext(arquivo)[0]
        caminho_json = os.path.join(pasta_saida, f"{nome_base}.json")

        total = csv_para_json(caminho_csv, caminho_json)

        print(f"{arquivo} convertido → {caminho_json} ({total} registros)")


if __name__ == "__main__":
    main()