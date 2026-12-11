"""Testa o controlador com telas substitutas, sem simular eventos da interface."""

from pathlib import Path
import subprocess
import sys
import traceback
from unittest.mock import Mock, call

import pytest

import index


def test_importacao_sem_inicializacao_do_jogo():
    verificacao = """
from contextlib import ExitStack
from unittest.mock import patch

import pygame

operacoes = (
    "init", "display.init", "display.set_mode", "display.set_caption",
    "mouse.set_visible", "sprite.Group", "time.Clock", "Surface",
    "image.load", "transform.scale", "mixer.init", "mixer.Sound",
    "mixer.music.load", "mixer.music.set_volume", "mixer.music.play",
    "event.get",
)
with ExitStack() as pilha:
    for operacao in operacoes:
        pilha.enter_context(patch(
            f"pygame.{operacao}", side_effect=AssertionError(operacao)
        ))
    import index

assert not pygame.get_init()
assert not pygame.display.get_init()
assert pygame.display.get_surface() is None
assert pygame.mixer.get_init() is None
"""
    resultado = subprocess.run(
        [sys.executable, "-c", verificacao],
        cwd=Path(index.__file__).resolve().parent,
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert resultado.returncode == 0, resultado.stderr


@pytest.fixture
def jogo(monkeypatch):
    substitutos = Mock()
    for nome in ("inicializar_jogo", "tela_de_titulo", "tela_da_partida", "tela_de_vitoria"):
        monkeypatch.setattr(index, nome, getattr(substitutos, nome))
    return substitutos


def test_titulo_partida_titulo(jogo):
    jogo.tela_de_titulo.side_effect = [("partida", None), SystemExit()]
    jogo.tela_da_partida.return_value = ("titulo", None)

    with pytest.raises(SystemExit):
        index.main()

    assert jogo.mock_calls == [
        call.inicializar_jogo(), call.tela_de_titulo(),
        call.tela_da_partida(), call.tela_de_titulo(),
    ]


@pytest.mark.parametrize("vencedor", [1, 2, 0], ids=["jogador-1", "jogador-2", "empate"])
def test_titulo_partida_vitoria_titulo(jogo, vencedor):
    jogo.tela_de_titulo.side_effect = [("partida", None), SystemExit()]
    jogo.tela_da_partida.return_value = ("vitoria", vencedor)
    jogo.tela_de_vitoria.return_value = ("titulo", None)

    with pytest.raises(SystemExit):
        index.main()

    assert jogo.mock_calls == [
        call.inicializar_jogo(), call.tela_de_titulo(),
        call.tela_da_partida(), call.tela_de_vitoria(vencedor), call.tela_de_titulo(),
    ]


def test_transicoes_sucessivas_mantem_profundidade_da_pilha(jogo):
    profundidades = []
    rodadas = 100

    def titulo():
        profundidades.append(len(traceback.extract_stack()))
        if len(profundidades) > rodadas:
            raise SystemExit()
        return "partida", None

    jogo.tela_de_titulo.side_effect = titulo
    jogo.tela_da_partida.return_value = ("vitoria", 0)
    jogo.tela_de_vitoria.return_value = ("titulo", None)

    with pytest.raises(SystemExit):
        index.main()

    assert len(profundidades) == rodadas + 1
    assert len(set(profundidades)) == 1
    assert jogo.tela_da_partida.call_count == rodadas
    assert jogo.tela_de_vitoria.call_count == rodadas
    jogo.inicializar_jogo.assert_called_once_with()


def test_controlador_propaga_system_exit(jogo):
    jogo.tela_de_titulo.side_effect = index.exit

    with pytest.raises(SystemExit) as saida:
        index.main()

    assert saida.value.code is None
    assert jogo.mock_calls == [call.inicializar_jogo(), call.tela_de_titulo()]
