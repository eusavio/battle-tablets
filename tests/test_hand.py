from collections import Counter
from random import Random

import pytest

from lib import external_functions as ef


@pytest.fixture
def mao_gerada(monkeypatch):
    gerador = Random(0)
    monkeypatch.setattr(ef.random, "randrange", gerador.randrange)

    return ef.criar_mao()


def test_criar_mao_contem_nove_elementos(mao_gerada):
    assert len(mao_gerada) == 9


def test_criar_mao_contem_identificadores_validos(mao_gerada):
    assert all(
        type(identificador) is int and 1 <= identificador <= 15
        for identificador in mao_gerada
    )


def test_criar_mao_limita_ocorrencias_por_identificador(mao_gerada):
    ocorrencias = Counter(mao_gerada)

    assert all(quantidade <= 2 for quantidade in ocorrencias.values())


def test_criar_mao_rejeita_terceira_ocorrencia(monkeypatch):
    identificadores = iter([1, 1, 1, 2, 3, 4, 5, 6, 7, 8])

    def proximo_identificador(inicio, fim):
        return next(identificadores)

    monkeypatch.setattr(ef.random, "randrange", proximo_identificador)

    mao = ef.criar_mao()

    assert mao == [1, 1, 2, 3, 4, 5, 6, 7, 8]


@pytest.mark.parametrize(
    "mao, esperada",
    [
        ([5, 0, 3, 0, 7, 2, 0, 8, 4], [5, 3, 7, 2, 8, 4, 0, 0, 0]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        ([0] * 9, [0] * 9),
        ([1, 1, 2, 2, 3, 3, 0, 0, 0], [1, 1, 2, 2, 3, 3, 0, 0, 0]),
        ([], []),
    ],
)
def test_organiza_mao_move_zeros_para_o_final(mao, esperada):
    organizada = ef.organiza_mao(mao)

    assert organizada == esperada


def test_organiza_mao_preserva_lista_original():
    mao = [5, 0, 3, 0, 7, 2, 0, 8, 4]
    original = mao.copy()

    ef.organiza_mao(mao)

    assert mao == original


def test_organiza_mao_e_idempotente():
    mao = [5, 0, 3, 0, 7, 2, 0, 8, 4]
    organizada = ef.organiza_mao(mao)
    esperada = organizada.copy()

    reorganizada = ef.organiza_mao(organizada)

    assert reorganizada == esperada


@pytest.mark.parametrize(
    "mao, esperado",
    [
        ([0] * 9, True),
        ([0, 0, 0, 0, 0, 0, 0, 0, 5], False),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], False),
        ([], True),
    ],
)
def test_checa_mao_vazia(mao, esperado):
    vazia = ef.checa_mao_vazia(mao)

    assert vazia is esperado
