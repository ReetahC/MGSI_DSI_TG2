"""Validação de uma proposta: aceitar, corrigir ou rejeitar (versão final, após refactoring)."""

TRANSICOES = {
    ("proposta", "aceitar"): "aceite",
    ("proposta", "corrigir"): "corrigida",
    ("proposta", "rejeitar"): "rejeitada",
}


class TransicaoInvalida(Exception):
    pass


def validar(estado: str, acao: str, correcao: str | None = None) -> str:
    if acao == "corrigir" and not correcao:
        raise ValueError("Uma correção precisa do valor corrigido.")
    try:
        return TRANSICOES[(estado, acao)]
    except KeyError:
        raise TransicaoInvalida(f"Não se pode '{acao}' um registo '{estado}'.")
