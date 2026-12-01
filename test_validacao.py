import pytest
from validacao import validar, TransicaoInvalida


def test_aceitar_proposta():
    assert validar("proposta", "aceitar") == "aceite"


def test_rejeitar_proposta():
    assert validar("proposta", "rejeitar") == "rejeitada"


def test_corrigir_exige_valor():
    with pytest.raises(ValueError):
        validar("proposta", "corrigir")


def test_corrigir_com_valor():
    assert validar("proposta", "corrigir", correcao="novo valor") == "corrigida"


def test_nao_se_valida_duas_vezes():
    with pytest.raises(TransicaoInvalida):
        validar("aceite", "rejeitar")
