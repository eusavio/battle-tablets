from types import SimpleNamespace

import pytest

from lib import classes


@pytest.fixture
def cria_monstro(monkeypatch):
    def cria_sprite(*args):
        sprite = SimpleNamespace(image_index=0)

        def atualiza_quadro(indice):
            sprite.image_index = indice

        sprite.update_frame = atualiza_quadro
        return sprite

    monkeypatch.setattr(classes, "Spritesheet", cria_sprite)

    def cria(indice):
        return classes.Monster(indice, (0, 0), 1, 1, "")

    return cria


@pytest.mark.parametrize(
    "indice, cores",
    [
        (0, [0, 0, 0, 0]),
        (1, [1, 3, 0, 1]),
        (2, [1, 3, 1, 3]),
        (3, [2, 2, 2, 2]),
        (4, [3, 3, 3, 3]),
        (5, [1, 1, 1, 1]),
        (6, [0, 2, 3, 2]),
        (7, [1, 2, 2, 1]),
        (8, [1, 2, 1, 2]),
        (9, [0, 1, 2, 1]),
        (10, [3, 0, 2, 0]),
        (11, [1, 0, 3, 2]),
        (12, [2, 0, 3, 0]),
        (13, [0, 1, 3, 2]),
        (14, [3, 0, 1, 0]),
        (15, [2, 0, 2, 0]),
    ],
)
def test_monstro_preserva_cores_originais(cria_monstro, indice, cores):
    monstro = cria_monstro(indice)

    assert monstro.colors == cores


def test_monstro_sincroniza_atualizacoes_sucessivas(cria_monstro):
    monstro = cria_monstro(0)

    monstro.update_id(1)

    assert (monstro.index, monstro.colors, monstro.sprite.image_index) == (
        1, [1, 3, 0, 1], 1
    )

    monstro.update_id(15)

    assert (monstro.index, monstro.colors, monstro.sprite.image_index) == (
        15, [2, 0, 2, 0], 15
    )


@pytest.mark.parametrize("novo_indice", [0, 16])
def test_monstro_atualiza_para_quadro_e_cores_do_zero(cria_monstro, novo_indice):
    monstro = cria_monstro(1)

    monstro.update_id(novo_indice)

    assert (monstro.index, monstro.colors, monstro.sprite.image_index) == (
        0, [0, 0, 0, 0], 0
    )


def test_monstros_possuem_listas_de_cores_independentes(cria_monstro):
    primeiro = cria_monstro(1)
    segundo = cria_monstro(2)

    segundo.update_id(1)

    assert primeiro.colors == segundo.colors == [1, 3, 0, 1]
    assert primeiro.colors is not segundo.colors
