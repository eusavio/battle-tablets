from lib import external_functions as ef


def test_valor_tabuleiro_vazio():
    campo = ef.cria_matriz_tabuleiro()

    resultado = ef.valor_tabuleiro(campo, (0, 0))

    assert resultado == (0, 0)


def test_valor_tabuleiro_ocupado():
    campo = ef.cria_matriz_tabuleiro()
    ef.atualizar_tabuleiro(campo, (1, 1), 12, 2)

    resultado = ef.valor_tabuleiro(campo, (1, 1))

    assert resultado == (12, 2)


def test_conta_tabuleiro_vazio():
    campo = ef.cria_matriz_tabuleiro()

    resultado = ef.conta_tabuleiro(campo)

    assert resultado == [0, 0]


def test_conta_tabuleiro_ocupado():
    campo = ef.cria_matriz_tabuleiro()

    ef.atualizar_tabuleiro(campo, (0, 0), 5, 1)
    ef.atualizar_tabuleiro(campo, (1, 1), 8, 2)
    ef.atualizar_tabuleiro(campo, (2, 2), 12, 1)

    resultado = ef.conta_tabuleiro(campo)

    assert resultado == [2, 1]


def test_dimensoes_tabuleiro():
    campo = ef.cria_matriz_tabuleiro()

    assert len(campo) == 3
    assert all(len(coluna) == 3 for coluna in campo)


def test_tabuleiro_inicialmente_vazio():
    campo = ef.cria_matriz_tabuleiro()

    assert all(
        ef.checa_vazio_tabuleiro(campo, (x, y))
        for x in range(3)
        for y in range(3)
    )


def test_independencia_celulas_tabuleiro():
    campo = ef.cria_matriz_tabuleiro()

    ef.atualizar_tabuleiro(campo, (0, 0), 5, 1)

    assert ef.valor_tabuleiro(campo, (0, 0)) == (5, 1)

    for x in range(3):
        for y in range(3):
            if (x, y) != (0, 0):
                assert ef.checa_vazio_tabuleiro(
                    campo, (x, y)
                )


def test_celula_ocupada():
    campo = ef.cria_matriz_tabuleiro()

    ef.atualizar_tabuleiro(campo, (1, 1), 8, 2)

    assert not ef.checa_vazio_tabuleiro(campo, (1, 1))


def test_limpa_espaco():
    campo = ef.cria_matriz_tabuleiro()
    ef.atualizar_tabuleiro(campo, (1, 1), 5, 1)

    ef.limpa_espaco(campo, (1, 1))

    assert ef.valor_tabuleiro(campo, (1, 1)) == (0, 0)
    assert ef.checa_vazio_tabuleiro(campo, (1, 1))


def test_tabuleiro_cheio_quando_vazio():
    campo = ef.cria_matriz_tabuleiro()

    assert not ef.tabuleiro_cheio(campo)


def test_tabuleiro_parcialmente_ocupado():
    campo = ef.cria_matriz_tabuleiro()

    for x in range(3):
        for y in range(3):
            ef.atualizar_tabuleiro(campo, (x, y), 5, 1)

    ef.limpa_espaco(campo, (2, 2))

    assert not ef.tabuleiro_cheio(campo)


def test_tabuleiro_completamente_ocupado():
    campo = ef.cria_matriz_tabuleiro()

    for x in range(3):
        for y in range(3):
            ef.atualizar_tabuleiro(campo, (x, y), 5, 1)

    assert ef.tabuleiro_cheio(campo)


def test_atualizar_tabuleiro_armazena_indice_textual_como_inteiro():
    campo = ef.cria_matriz_tabuleiro()
    indice_monstro = str(12)

    ef.atualizar_tabuleiro(campo, (1, 1), indice_monstro, 2)

    assert campo[1][1] == (12, 2)
