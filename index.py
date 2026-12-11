import pygame
from pygame.locals import *
from sys import exit
from lib import classes
from lib import external_functions
from os import path


ESCALA = 2
ZERO = (0, 0)


JANELA_L, JANELA_A = 320, 180
TELA_L, TELA_A = JANELA_L * ESCALA, JANELA_A * ESCALA


dir_principal = path.dirname(__file__)
dir_sprites = path.join(dir_principal, "sprites")
dir_backgrounds = path.join(dir_sprites, "backgrounds")
dir_monstros = path.join(dir_sprites, "monsters")
dir_GUI = path.join(dir_sprites, "GUI")
dir_musica = path.join(dir_principal, "music")
dir_sfx = path.join(dir_principal, "sfx")


def inicializar_jogo():
    global grupo_de_sprites, relogio, musicas, sons
    global tela, janela, cursor, fonte, select_sfx, confirm_sfx, cancel_sfx

    pygame.init()
    grupo_de_sprites = pygame.sprite.Group()
    relogio = pygame.time.Clock()
    musicas = True
    sons = True

    tela = pygame.Surface((TELA_L, TELA_A))
    janela = pygame.display.set_mode((TELA_L, TELA_A))
    pygame.display.set_caption("BATTLE TABLETS")
    pygame.mouse.set_visible(False)

    cursor = pygame.image.load(path.join(dir_GUI, "cursor.png"))
    cursor = pygame.transform.scale(cursor, (cursor.get_width() * ESCALA, cursor.get_height() * ESCALA))
    fonte = classes.PixelFont(path.join(dir_GUI, "font.png"), 0, ESCALA)

    pygame.mixer.music.load(path.join(dir_musica, 'main_music.ogg'))
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

    select_sfx = pygame.mixer.Sound(path.join(dir_sfx, 'Select.wav'))
    select_sfx.set_volume(0.3)
    confirm_sfx = pygame.mixer.Sound(path.join(dir_sfx, 'Confirm.wav'))
    confirm_sfx.set_volume(0.3)
    cancel_sfx = pygame.mixer.Sound(path.join(dir_sfx, 'Cancel.wav'))
    cancel_sfx.set_volume(0.3)


def limpa_tela():
    grupo_de_sprites.empty()


def verifica_musica():
    return musicas


def verifica_sons():
    return sons


def altera_musica(valor: bool):
    global musicas
    musicas = valor
    if musicas:
        pygame.mixer.music.set_volume(0.3)
    else:
        pygame.mixer.music.set_volume(0)


def altera_sons(valor: bool):
    global sons
    sons = valor
    if sons:
        select_sfx.set_volume(0.3)
        confirm_sfx.set_volume(0.3)
        cancel_sfx.set_volume(0.3)
    else:
        select_sfx.set_volume(0)
        confirm_sfx.set_volume(0)
        cancel_sfx.set_volume(0)


def tela_de_titulo():
    limpa_tela()

    bg = classes.Background(path.join(dir_backgrounds, "TS_back.png"), ESCALA)


    sprite_logo = classes.MovingSprite(path.join(dir_GUI, "Game_title.png"), (tela.get_width() / 2, 32 * ESCALA),
                                       ESCALA, True)

    sprite_iniciar = classes.Spritesheet(path.join(dir_GUI, "Start_button.png"), 106, 26,
                                         (TELA_L / 2, 96 * ESCALA), ESCALA, True)

    sprite_sair = classes.Spritesheet(path.join(dir_GUI, "Exit_button.png"), 46, 22,
                                      (TELA_L / 2, 128 * ESCALA), ESCALA, True)

    sprite_musica = classes.Spritesheet(path.join(dir_GUI, "music_onoff.png"), 16, 16,
                                        (TELA_L - 32 * ESCALA, TELA_A - 12 * ESCALA), ESCALA, True)
    if not verifica_musica():
        sprite_musica.update_frame(1)

    sprite_sfx = classes.Spritesheet(path.join(dir_GUI, "sfx_onoff.png"), 16, 16,
                                     (TELA_L - 12 * ESCALA, TELA_A - 12 * ESCALA), ESCALA, True)
    if not verifica_sons():
        sprite_sfx.update_frame(1)


    grupo_de_sprites.add(bg, sprite_logo, sprite_iniciar, sprite_sair, sprite_musica, sprite_sfx)


    opc = 0


    sel_musica = False
    sel_sfx = False


    while True:
        for e in pygame.event.get():
            if e.type == QUIT:
                exit()
            if e.type == MOUSEBUTTONDOWN:
                if e.button == 1:
                    if sel_musica:
                        if sprite_musica.image_index == 0:
                            sprite_musica.update_frame(1)
                            select_sfx.play()
                            altera_musica(False)
                        else:
                            sprite_musica.update_frame(0)
                            select_sfx.play()
                            altera_musica(True)
                    if sel_sfx:
                        if sprite_sfx.image_index == 0:
                            select_sfx.play()
                            sprite_sfx.update_frame(1)
                            altera_sons(False)
                        else:
                            sprite_sfx.update_frame(0)
                            select_sfx.play()
                            altera_sons(True)

                    if opc != 0:
                        if opc == 1:
                            confirm_sfx.play()
                            return "partida", None

                        else:
                            confirm_sfx.play()
                            exit()


        if sprite_iniciar.rect.collidepoint(pygame.mouse.get_pos()):
            if opc != 1:
                select_sfx.play()
                opc = 1
                sprite_iniciar.update_frame(1)
                sprite_sair.update_frame(0)
        elif sprite_sair.rect.collidepoint(pygame.mouse.get_pos()):
            if opc != 2:
                select_sfx.play()
                opc = 2
                sprite_iniciar.update_frame(0)
                sprite_sair.update_frame(1)
        else:
            if opc != 0:
                opc = 0
                sprite_iniciar.update_frame(0)
                sprite_sair.update_frame(0)

        sel_musica = sprite_musica.rect.collidepoint(pygame.mouse.get_pos())
        sel_sfx = sprite_sfx.rect.collidepoint(pygame.mouse.get_pos())


        grupo_de_sprites.draw(tela)
        tela.blit(cursor, pygame.mouse.get_pos())
        janela.blit(tela, ZERO)
        pygame.display.flip()
        relogio.tick(60)


def tela_da_partida():
    limpa_tela()

    bg = classes.Background(path.join(dir_backgrounds, "Game_back.png"), ESCALA)


    sprite_voltar = classes.Spritesheet(path.join(dir_GUI, "Pointer.png"), 21, 18, (16 * ESCALA, TELA_A - 16 * ESCALA),
                                        ESCALA, True)


    grupo_de_sprites.add(bg, sprite_voltar)


    voltar_ativo = False


    lista_mao_1 = external_functions.criar_mao()
    lista_mao_2 = external_functions.criar_mao()


    monstros_mao_1 = external_functions.cria_monstros_mao(1, ESCALA, dir_monstros)
    monstros_mao_1 = external_functions.atualiza_monstro_mao(monstros_mao_1, lista_mao_1)

    for i in monstros_mao_1:
        grupo_de_sprites.add(i.sprite)

    monstros_mao_2 = external_functions.cria_monstros_mao(2, ESCALA, dir_monstros)
    monstros_mao_2 = external_functions.atualiza_monstro_mao(monstros_mao_2, lista_mao_2)

    for i in monstros_mao_2:
        grupo_de_sprites.add(i.sprite)


    sprite_borda = classes.Spritesheet(path.join(dir_GUI, "hover_monster.png"), 36, 36, (0, 0), ESCALA, True)
    sprite_borda.image.set_alpha(0)


    sprite_selecao = classes.MovingSprite(path.join(dir_GUI, "sel_monster.png"), (0, 0), ESCALA, True)
    sprite_selecao.image.set_alpha(0)


    grupo_de_sprites.add(sprite_borda, sprite_selecao)


    matriz_tabuleiro = external_functions.cria_matriz_tabuleiro()
    monstros_tabuleiro = external_functions.cria_monstros_tabuleiro(ESCALA, dir_monstros)


    turno = True


    monstro_sobreposto = -1


    monstro_selecionado = -1


    espaco_selecionado = (-1, -1)


    fim_de_jogo = False


    while True:


        placar = external_functions.conta_tabuleiro(matriz_tabuleiro)


        for e in pygame.event.get():
            if e.type == QUIT:
                exit()

            if e.type == MOUSEBUTTONDOWN:
                if e.button == 1:

                    if voltar_ativo:
                        cancel_sfx.play()
                        return "titulo", None

                    if monstro_sobreposto != -1:
                        for i in monstros_mao_1:
                            i.selected = False
                        for i in monstros_mao_2:
                            i.selected = False
                        if monstro_sobreposto < 10:
                            if lista_mao_1[monstro_sobreposto] != 0:
                                select_sfx.play()
                                monstros_mao_1[monstro_sobreposto].selected = True
                                monstro_selecionado = monstro_sobreposto
                                sprite_selecao.update_pos(monstros_mao_1[monstro_sobreposto].sprite.rect.center)
                                sprite_selecao.image.set_alpha(255)
                            else:
                                cancel_sfx.play()
                        else:
                            monstro_sobreposto -= 10
                            if lista_mao_2[monstro_sobreposto] != 0:
                                select_sfx.play()
                                monstros_mao_2[monstro_sobreposto].selected = True
                                monstro_selecionado = monstro_sobreposto
                                sprite_selecao.update_pos(monstros_mao_2[monstro_sobreposto].sprite.rect.center)
                                sprite_selecao.image.set_alpha(255)
                            else:
                                cancel_sfx.play()


                    if espaco_selecionado != (-1, -1) and monstro_selecionado != -1:
                        if turno:
                            if external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, espaco_selecionado):
                                select_sfx.play()
                                indice_monstro = str(monstros_mao_1[monstro_selecionado].index)
                                external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                       indice_monstro, 1)
                                monstros_tabuleiro[espaco_selecionado[0]][
                                    espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                    matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA, dir_monstros)
                                lista_mao_1[monstro_selecionado] = 0
                                lista_mao_1 = external_functions.organiza_mao(lista_mao_1)
                                monstros_mao_1 = external_functions.atualiza_monstro_mao(monstros_mao_1, lista_mao_1)
                                grupo_de_sprites.add(monstros_tabuleiro[espaco_selecionado[0]]
                                                     [espaco_selecionado[1]].sprite)


                                morto = False

                                if espaco_selecionado[1] > 0:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1] - 1]
                                    coord_inimigo = espaco_selecionado[0], espaco_selecionado[1] - 1
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 2:
                                        resultado = external_functions.checa_combate(monstro, 0, inimigo, 2)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            morto = True
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                if espaco_selecionado[0] < 2 and not morto:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0] + 1][espaco_selecionado[1]]
                                    coord_inimigo = espaco_selecionado[0] + 1, espaco_selecionado[1]
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 2:
                                        resultado = external_functions.checa_combate(monstro, 1, inimigo, 3)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            morto = True
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                if espaco_selecionado[1] < 2 and not morto:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1] + 1]
                                    coord_inimigo = espaco_selecionado[0], espaco_selecionado[1] + 1
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 2:
                                        resultado = external_functions.checa_combate(monstro, 2, inimigo, 0)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            morto = True
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                if espaco_selecionado[0] > 0 and not morto:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0] - 1][espaco_selecionado[1]]
                                    coord_inimigo = espaco_selecionado[0] - 1, espaco_selecionado[1]
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 2:
                                        resultado = external_functions.checa_combate(monstro, 3, inimigo, 1)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                monstro_sobreposto = -1
                                monstro_selecionado = -1
                                sprite_selecao.image.set_alpha(0)
                                turno = False
                            else:
                                cancel_sfx.play()
                        else:
                            if external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, espaco_selecionado):
                                select_sfx.play()
                                indice_monstro = str(monstros_mao_2[monstro_selecionado].index)
                                external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                       indice_monstro, 2)
                                monstros_tabuleiro[espaco_selecionado[0]][
                                    espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                    matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA, dir_monstros)
                                lista_mao_2[monstro_selecionado] = 0
                                lista_mao_2 = external_functions.organiza_mao(lista_mao_2)
                                monstros_mao_2 = external_functions.atualiza_monstro_mao(monstros_mao_2, lista_mao_2)
                                grupo_de_sprites.add(
                                    monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)


                                morto = False

                                if espaco_selecionado[1] > 0:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1] - 1]
                                    coord_inimigo = espaco_selecionado[0], espaco_selecionado[1] - 1
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 1:
                                        resultado = external_functions.checa_combate(monstro, 0, inimigo, 2)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            morto = True
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                if espaco_selecionado[0] < 2 and not morto:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0] + 1][espaco_selecionado[1]]
                                    coord_inimigo = espaco_selecionado[0] + 1, espaco_selecionado[1]
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 1:
                                        resultado = external_functions.checa_combate(monstro, 1, inimigo, 3)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            morto = True
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                if espaco_selecionado[1] < 2 and not morto:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1] + 1]
                                    coord_inimigo = espaco_selecionado[0], espaco_selecionado[1] + 1
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 1:
                                        resultado = external_functions.checa_combate(monstro, 2, inimigo, 0)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            morto = True
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                if espaco_selecionado[0] > 0 and not morto:
                                    monstro = monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]]
                                    inimigo = monstros_tabuleiro[espaco_selecionado[0] - 1][espaco_selecionado[1]]
                                    coord_inimigo = espaco_selecionado[0] - 1, espaco_selecionado[1]
                                    if not external_functions.checa_vazio_tabuleiro(matriz_tabuleiro, coord_inimigo) and \
                                            external_functions.valor_tabuleiro(
                                                    matriz_tabuleiro, coord_inimigo)[1] == 1:
                                        resultado = external_functions.checa_combate(monstro, 3, inimigo, 1)
                                        if resultado == 1:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[coord_inimigo[0]][coord_inimigo[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, coord_inimigo, 0,
                                                                                   1)
                                            monstros_tabuleiro[coord_inimigo[0]][
                                                coord_inimigo[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, coord_inimigo, ESCALA,
                                                dir_monstros)

                                        elif resultado == 2:
                                            grupo_de_sprites.remove(
                                                monstros_tabuleiro[espaco_selecionado[0]][espaco_selecionado[1]].sprite)
                                            external_functions.atualizar_tabuleiro(matriz_tabuleiro, espaco_selecionado,
                                                                                   0, 1)
                                            monstros_tabuleiro[espaco_selecionado[0]][
                                                espaco_selecionado[1]] = external_functions.atualiza_monstro_tabuleiro(
                                                matriz_tabuleiro, monstros_tabuleiro, espaco_selecionado, ESCALA,
                                                dir_monstros)

                                monstro_sobreposto = -1
                                monstro_selecionado = -1
                                sprite_selecao.image.set_alpha(0)
                                turno = True
                            else:
                                cancel_sfx.play()

                    if fim_de_jogo:
                        confirm_sfx.play()
                        vencedor = 0
                        if placar[0] > placar[1]:
                            vencedor = 1
                        elif placar[0] < placar[1]:
                            vencedor = 2
                        return "vitoria", vencedor


        if sprite_voltar.rect.collidepoint(pygame.mouse.get_pos()):
            if not voltar_ativo:
                cancel_sfx.play()
                voltar_ativo = True
                sprite_voltar.update_frame(1)
        else:
            if voltar_ativo:
                voltar_ativo = False
                sprite_voltar.update_frame(0)


        if turno:
            esta_selecionando = False
            for i in monstros_mao_1:
                if i.sprite.rect.collidepoint(pygame.mouse.get_pos()):
                    esta_selecionando = True
                    sprite_borda.update_frame(0)
                    sprite_borda.update_pos(i.sprite.rect.center)
                    monstro_sobreposto = monstros_mao_1.index(i)
            for i in monstros_mao_2:
                if i.sprite.rect.collidepoint(pygame.mouse.get_pos()):
                    esta_selecionando = True
                    sprite_borda.update_frame(1)
                    sprite_borda.update_pos(i.sprite.rect.center)
            if esta_selecionando:
                sprite_borda.image.set_alpha(255)
            else:
                monstro_sobreposto = -1
                sprite_borda.image.set_alpha(0)

        else:
            esta_selecionando = False
            for i in monstros_mao_2:
                if i.sprite.rect.collidepoint(pygame.mouse.get_pos()):
                    esta_selecionando = True
                    sprite_borda.update_frame(0)
                    sprite_borda.update_pos(i.sprite.rect.center)
                    monstro_sobreposto = monstros_mao_2.index(i) + 10
            for i in monstros_mao_1:
                if i.sprite.rect.collidepoint(pygame.mouse.get_pos()):
                    esta_selecionando = True
                    sprite_borda.update_frame(1)
                    sprite_borda.update_pos(i.sprite.rect.center)
            if esta_selecionando:
                sprite_borda.image.set_alpha(255)
            else:
                monstro_sobreposto = -1
                sprite_borda.image.set_alpha(0)


        esta_selecionando_campo = False
        for i in monstros_tabuleiro:
            for j in i:
                if j.sprite.rect.collidepoint(pygame.mouse.get_pos()):
                    espaco_selecionado = (monstros_tabuleiro.index(i), i.index(j))
                    esta_selecionando_campo = True
        if not esta_selecionando_campo:
            espaco_selecionado = (-1, -1)


        maos_vazias = external_functions.checa_mao_vazia(lista_mao_1) or external_functions.checa_mao_vazia(lista_mao_2)
        if external_functions.tabuleiro_cheio(matriz_tabuleiro) or maos_vazias:
            fim_de_jogo = True


        grupo_de_sprites.draw(tela)
        fonte.draw_font(tela, str(placar[0]), (128 * ESCALA, 8 * ESCALA))
        fonte.draw_font(tela, "|", (TELA_L / 2, 8 * ESCALA))
        fonte.draw_font(tela, str(placar[1]), ((JANELA_L - 128) * ESCALA, 8 * ESCALA))
        tela.blit(cursor, pygame.mouse.get_pos())
        janela.blit(tela, ZERO)
        pygame.display.flip()
        relogio.tick(60)


def tela_de_vitoria(vencedor: int):
    limpa_tela()

    bg = classes.Background(path.join(dir_backgrounds, "Win_back.png"), ESCALA)


    sprite_sair = classes.Spritesheet(path.join(dir_GUI, "Exit_button.png"), 46, 22, (TELA_L / 2, 128 * ESCALA), ESCALA, True)


    grupo_de_sprites.add(bg, sprite_sair)


    texto_vitoria = "O Jogador " + str(vencedor) + " venceu!"
    if vencedor == 0:
        texto_vitoria = "Foi um Empate!"


    sair_ativo = False


    while True:
        for e in pygame.event.get():
            if e.type == QUIT:
                exit()
            if e.type == MOUSEBUTTONDOWN:
                if e.button == 1:
                    if sair_ativo:
                        confirm_sfx.play()
                        return "titulo", None


        if sprite_sair.rect.collidepoint(pygame.mouse.get_pos()):
            if not sair_ativo:
                select_sfx.play()
                sair_ativo = True
                sprite_sair.update_frame(1)
        else:
            if sair_ativo:
                sair_ativo = False
                sprite_sair.update_frame(0)


        grupo_de_sprites.draw(tela)
        fonte.draw_font(tela, "FIM DE JOGO", (TELA_L / 2 - 76 * ESCALA, 16 * ESCALA))
        fonte.draw_font(tela, texto_vitoria, (64 * ESCALA, 64 * ESCALA))
        tela.blit(cursor, pygame.mouse.get_pos())
        janela.blit(tela, ZERO)
        pygame.display.flip()
        relogio.tick(60)


def main():
    inicializar_jogo()
    telas = {"titulo": tela_de_titulo, "partida": tela_da_partida, "vitoria": tela_de_vitoria}
    destino, vencedor = "titulo", None

    while True:
        if destino == "vitoria":
            destino, vencedor = telas[destino](vencedor)
        else:
            destino, vencedor = telas[destino]()


if __name__ == "__main__":
    main()
