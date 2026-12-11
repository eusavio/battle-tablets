from types import SimpleNamespace

import pytest

from lib import external_functions as ef


@pytest.mark.parametrize(
    "cor_1, cor_2, esperado",
    [
        (0, 0, 0),
        (0, 1, 0),
        (0, 2, 0),
        (0, 3, 0),
        (1, 0, 0),
        (1, 1, 0),
        (1, 2, 1),
        (1, 3, 2),
        (2, 0, 0),
        (2, 1, 2),
        (2, 2, 0),
        (2, 3, 1),
        (3, 0, 0),
        (3, 1, 1),
        (3, 2, 2),
        (3, 3, 0),
    ],
)
def test_combate_entre_cores(cor_1, cor_2, esperado):
    monstro_1 = SimpleNamespace(colors=[cor_1, 0, 0, 0])
    monstro_2 = SimpleNamespace(colors=[0, 0, cor_2, 0])

    assert ef.checa_combate(monstro_1, 0, monstro_2, 2) == esperado


@pytest.mark.parametrize("dir_1, dir_2", [(0, 2), (1, 3), (2, 0), (3, 1)])
def test_combate_em_direcoes_opostas(dir_1, dir_2):
    monstro_1 = SimpleNamespace(colors=[0, 0, 0, 0])
    monstro_2 = SimpleNamespace(colors=[0, 0, 0, 0])
    monstro_1.colors[dir_1] = 1
    monstro_2.colors[dir_2] = 2

    assert ef.checa_combate(monstro_1, dir_1, monstro_2, dir_2) == 1
