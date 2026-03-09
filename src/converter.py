import csv
import json


def encontrar_coluna(row, nomes_possiveis):
    """
    Encontra a primeira coluna existente entre vários nomes possíveis.
    """
    for nome in nomes_possiveis:
        if nome in row:
            return row.get(nome)
    return ""

COLUNAS = {
    "nome": [
        "Razão Social / Nome Completo",
        "Razão Social",
        "Nome",
        "Nome Completo"
    ],
    "fantasia": [
        "Nome Fantasia / Nome Abreviado",
        "Nome Fantasia",
        "Fantasia"
    ],
    "endereco": [
        "Endereço",
        "Endereco",
        "Logradouro"
    ],
    "cep": [
        "CEP"
    ],
    "cidade": [
        "Cidade"
    ],
    "estado": [
        "Estado",
        "UF"
    ],
    "situacao": [
        "Situação",
        "Situacao",
        "Status"
    ]
}

def extrair_partes_endereco(endereco_completo):
    if not endereco_completo:
        return "", "", ""

    partes = [p.strip() for p in endereco_completo.split(",")]

    endereco = partes[0] if len(partes) > 0 else ""
    numero = partes[1] if len(partes) > 1 else ""
    complemento = partes[2] if len(partes) > 2 else ""

    return endereco, numero, complemento


def status_para_ativo(status):
    return str(status).strip().lower() == "ativo"


def limpar_cidade(cidade):
    if not cidade:
        return ""
    return cidade.split("(")[0].strip()


def definir_referencia(nome, fantasia, complemento):
    fantasia = (fantasia or "").strip()
    nome = (nome or "").strip()

    if not fantasia or fantasia.lower() == nome.lower():
        return complemento
    return fantasia


def encontrar_cabecalho(csv_path):
    with open(csv_path, encoding="utf-8-sig") as f:
        for i, linha in enumerate(f):
            if "Situação" in linha:
                return i
    return 0


def mapear_linha(row, idx):

    endereco_raw = encontrar_coluna(row, COLUNAS["endereco"])
    endereco, numero, complemento = extrair_partes_endereco(endereco_raw)

    nome = encontrar_coluna(row, COLUNAS["nome"])
    fantasia = encontrar_coluna(row, COLUNAS["fantasia"])

    return {
        "id": idx,
        "nome": nome,
        "cep": encontrar_coluna(row, COLUNAS["cep"]),
        "endereco": endereco,
        "numero": numero,
        "cidade": limpar_cidade(encontrar_coluna(row, COLUNAS["cidade"])),
        "estado": encontrar_coluna(row, COLUNAS["estado"]),
        "ponto_referencia": definir_referencia(nome, fantasia, complemento),
        "ativo": status_para_ativo(
            encontrar_coluna(row, COLUNAS["situacao"])
        )
    }


def csv_para_json(csv_path, json_path):

    header_row = encontrar_cabecalho(csv_path)
    resultado = []

    with open(csv_path, newline='', encoding='utf-8-sig') as csvfile:

        for _ in range(header_row):
            next(csvfile)

        reader = csv.DictReader(csvfile, delimiter=';')

        for idx, row in enumerate(reader, start=1):
            resultado.append(mapear_linha(row, idx))

    with open(json_path, 'w', encoding='utf-8') as jsonfile:
        json.dump(resultado, jsonfile, indent=2, ensure_ascii=False)

    return len(resultado)