import pygame
from os import path


class Background(pygame.sprite.Sprite):


    def __init__(self, filepath: str, scale):
        pygame.sprite.Sprite.__init__(self)
        sprite = pygame.image.load(filepath)
        new_size = []

        for i in sprite.get_rect().size:
            '''
            Para cada medida do retângulo que representa a área original da imagem, é adicionado à lista 'new_size' o
            valor correspondente multiplicado pelo fator de escala (Passado no argumento 'scale')
            '''
            new_size.append(i * scale)

        self.image = pygame.transform.scale(sprite, new_size)
        '''
        O atributo 'image' recebe a imagem agora escalonada que deve ser desenhada na tela
        '''
        self.rect = self.image.get_rect()
        self.rect.topleft = 0, 0


class MovingSprite(pygame.sprite.Sprite):


    def __init__(self, filepath: str, pos: tuple, scale: int, centered=False):
        pygame.sprite.Sprite.__init__(self)
        sprite = pygame.image.load(filepath)
        new_size = []

        for i in sprite.get_rect().size:
            '''
            Para cada medida do retângulo que representa a área original da imagem, é adicionado à lista 'new_size' o
            valor correspondente multiplicado pelo fator de escala (Passado no argumento 'scale')
            '''
            new_size.append(i * scale)

        self.image = pygame.transform.scale(sprite, new_size)
        '''
        O atributo 'image' recebe a imagem agora escalonada que deve ser desenhada na tela
        '''
        self.rect = self.image.get_rect()

        self.centered = centered

        if self.centered:
            '''
            Define a posição do retângulo na tela se baseando pelo centro na posição passada no argumento 'pos'
            '''
            self.rect.center = pos
        else:
            '''
            Define a posição do retângulo na tela se baseando pelo canto superior esquerdo na posição passada no
            argumento 'pos'
            '''
            self.rect.topleft = pos


    def update_pos(self, pos: tuple):

        if self.centered:
            '''
            Define a posição do retângulo na tela se baseando pelo centro na posição passada no argumento 'pos'
            '''
            self.rect.center = pos
        else:
            '''
            Define a posição do retângulo na tela se baseando pelo canto superior esquerdo na posição passada no
            argumento 'pos'
            '''
            self.rect.topleft = pos


class Spritesheet(pygame.sprite.Sprite):


    def __init__(self, filepath: str, w: int, h: int, pos: tuple, scale: int, centered=False):
        pygame.sprite.Sprite.__init__(self)
        sprite = pygame.image.load(filepath)


        self.frames = []
        for y in range(sprite.get_height() // h):
            for x in range(sprite.get_width() // w):
                '''
                Corta da folha um pedaço da imagem de 'w' de largura e 'h' de altura e armazena na variável 'frame'.
                depois adiciona o 'frame' na lista de Sprites
                '''
                frame = sprite.subsurface(x * w, y * h, w, h)
                self.frames.append(frame)


        new_size = (w * scale, h * scale)
        for i in range(len(self.frames)):
            self.frames[i] = pygame.transform.scale(self.frames[i], new_size)

        self.image_index = 0


        self.image = self.frames[self.image_index]

        self.rect = self.image.get_rect()

        self.centered = centered


        if self.centered:
            '''
            Define a posição do retângulo na tela se baseando pelo centro na posição passada no argumento 'pos'
            '''
            self.rect.center = pos
        else:
            '''
            Define a posição do retângulo na tela se baseando pelo canto superior esquerdo na posição passada no
            argumento 'pos'
            '''
            self.rect.topleft = pos


    def update_pos(self, pos):

        if self.centered:
            '''
            Define a posição do retângulo na tela se baseando pelo centro na posição passada no argumento 'pos'
            '''
            self.rect.center = pos
        else:
            '''
            Define a posição do retângulo na tela se baseando pelo canto superior esquerdo na posição passada no
            argumento 'pos'
            '''
            self.rect.topleft = pos


    def update_frame(self, index: int):
        self.image_index = index
        self.image = self.frames[self.image_index]


class PixelFont:


    def __init__(self, filepath: str, spacing: int, scale=1):

        self.character_list = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
                               'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
                               'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', ' ', '1',
                               '2',
                               '3', '4', '5', '6', '7', '8', '9', '0', ',', '.', '!', '?', '@', '#', '$', '%', '&', '(',
                               ')', '[', ']', '{', '}', '<', '>', '/', '\\', '|', ':', ';', '"', '*', "'", '-', '+',
                               '=', '_', '~', '^', 'ã', 'á', 'à', 'ç', 'ú', 'ó']


        sheet = pygame.image.load(filepath)
        self.sprite_frames = []

        cur_char_width = 0

        for x in range(sheet.get_width()):
            c = sheet.get_at((x, 0))
            if c[0] == 255:

                img = sheet.subsurface(x - cur_char_width, 0, cur_char_width, sheet.get_height())
                self.sprite_frames.append(img)
                cur_char_width = 0
            else:
                cur_char_width += 1


        self.scale = scale

        for s in range(len(self.sprite_frames)):
            sprite = self.sprite_frames[s]

            self.sprite_frames[s] = pygame.transform.scale(sprite,
                                                           (sprite.get_width() * scale, sprite.get_height() * scale))

        self.spacing = spacing


    def draw_font(self, surf: pygame.Surface, text: str, pos: tuple):
        x_offset = 0
        y_offset = 0

        for char in text:
            if char == '\n':

                y_offset += self.sprite_frames[0].get_height() + 1 * self.scale
                x_offset = 0
            else:

                surf.blit(self.sprite_frames[self.character_list.index(char)], (pos[0] + x_offset, pos[1] + y_offset))

                x_offset += self.sprite_frames[self.character_list.index(char)].get_width() + self.spacing * self.scale


class Monster:

    CORES_POR_ID = (
        (0, 0, 0, 0),
        (1, 3, 0, 1),
        (1, 3, 1, 3),
        (2, 2, 2, 2),
        (3, 3, 3, 3),
        (1, 1, 1, 1),
        (0, 2, 3, 2),
        (1, 2, 2, 1),
        (1, 2, 1, 2),
        (0, 1, 2, 1),
        (3, 0, 2, 0),
        (1, 0, 3, 2),
        (2, 0, 3, 0),
        (0, 1, 3, 2),
        (3, 0, 1, 0),
        (2, 0, 2, 0),
    )

    def __init__(self, index: int, pos: tuple, scale: int, player: int, sprites_dir):
        self.index = index


        if player == 1:
            self.sprite = Spritesheet(path.join(sprites_dir, 'Monsters.png'), 32, 32, pos, scale)
        else:
            self.sprite = Spritesheet(path.join(sprites_dir, 'Monsters_shade.png'), 32, 32, pos, scale)

        self.player = player
        self.sprite.update_frame(self.index)
        self.selected = False
        self.colors = list(self.CORES_POR_ID[self.index])

    def update_id(self, new_index: int):
        new_frame = new_index
        if new_index > 15:
            new_frame = 0
        self.index = new_frame
        self.sprite.update_frame(new_frame)
        self.colors = list(self.CORES_POR_ID[new_frame])
