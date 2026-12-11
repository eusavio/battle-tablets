import random
from lib import classes


Celula = tuple[int, int]
Coordenada = tuple[int, int]
Tabuleiro = list[list[Celula]]


def cria_matriz_tabuleiro() -> Tabuleiro:
    return [[(0, 0) for _ in range(3)] for _ in range(3)]


def valor_tabuleiro(campo: Tabuleiro, coord: Coordenada) -> Celula:
    return campo[coord[0]][coord[1]]


def checa_vazio_tabuleiro(campo: Tabuleiro, coord: Coordenada) -> bool:
    id_monstro, _ = valor_tabuleiro(campo, coord)
    return id_monstro == 0


def atualizar_tabuleiro(
    campo: Tabuleiro,
    coord: Coordenada,
    id_monstro: int | str,
    jogador: int
) -> None:
    x, y = coord
    campo[x][y] = (int(id_monstro), jogador)

def limpa_espaco(campo: Tabuleiro, coord: Coordenada) -> None:
    atualizar_tabuleiro(campo, coord, 0, 0)


def conta_tabuleiro(campo: Tabuleiro) -> list[int]:
    contador = [0, 0]

    for coluna in campo:
        for id_monstro, jogador in coluna:
            if id_monstro == 0:
                continue
            if jogador == 1:
                contador[0] += 1
            else:
                contador[1] += 1

    return contador


def tabuleiro_cheio(campo: Tabuleiro) -> bool:
    return all(
        not checa_vazio_tabuleiro(campo, (x, y))
        for x in range(3)
        for y in range(3)
    )


def checa_combate(
    monstro_1: classes.Monster,
    dir_1: int,
    monstro_2: classes.Monster,
    dir_2: int
) -> int:
    cor_1 = monstro_1.colors[dir_1]
    cor_2 = monstro_2.colors[dir_2]

    vantagens = ((1, 2), (2, 3), (3, 1))

    if (cor_1, cor_2) in vantagens:
        return 1

    if (cor_2, cor_1) in vantagens:
        return 2

    return 0


def criar_mao() -> list[int]:
    mao = []

    while len(mao) < 9:
        novo_monstro = random.randrange(1, 16)

        if mao.count(novo_monstro) < 2:
            mao.append(novo_monstro)

    return mao


def organiza_mao(mao: list[int]) -> list[int]:
    nova_mao = [monstro for monstro in mao if monstro != 0]
    quantidade_vazios = len(mao) - len(nova_mao)

    return nova_mao + [0] * quantidade_vazios


def checa_mao_vazia(mao: list[int]) -> bool:
    return all(monstro == 0 for monstro in mao)


def cria_monstros_mao(jogador: int, escala: int, dir_sprites):
    monstros = []
    for i in range(4):
        posicao_monstro = (4 + (320 - 44) * (jogador - 1)) * escala, (8 + (36 * i)) * escala
        novo_monstro = classes.Monster(0, posicao_monstro, escala, jogador, dir_sprites)
        monstros.append(novo_monstro)
    return monstros


def atualiza_monstro_mao(monstros: list, mao: list):
    for i in range(len(monstros)):
        monstros[i].update_id(mao[i])
    return monstros


def cria_monstros_tabuleiro(escala: int, dir_sprites):
    campo = []
    x_base = 104
    y_base = 32
    for x in range(3):
        nova_coluna = []
        for y in range(3):
            posicao_monstro = (x_base + 40 * x) * escala, (y_base + 40 * y) * escala
            novo_monstro_vazio = classes.Monster(0, posicao_monstro, escala, 1, dir_sprites)
            nova_coluna.append(novo_monstro_vazio)
        campo.append(nova_coluna)
    return campo


def atualiza_monstro_tabuleiro(campo: list, monstros: list, pos: tuple, escala: int, dir_sprites):
    x_base = 104
    y_base = 32
    posicao_monstro = (x_base + 40 * pos[0]) * escala, (y_base + 40 * pos[1]) * escala
    dados_monstro = valor_tabuleiro(campo, pos)
    novo_monstro = classes.Monster(dados_monstro[0], posicao_monstro, escala, dados_monstro[1], dir_sprites)
    monstros[pos[0]][pos[1]] = novo_monstro
    return monstros[pos[0]][pos[1]]
