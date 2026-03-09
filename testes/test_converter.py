from src.converter import extrair_partes_endereco


def test_endereco():

    e, n, c = extrair_partes_endereco("Rua A, 10, Casa")

    assert e == "Rua A"
    assert n == "10"
    assert c == "Casa"