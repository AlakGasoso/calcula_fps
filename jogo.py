import pygame


def inicializa():
    pygame.init()
    window = pygame.display.set_mode((800, 800), vsync=True, flags=pygame.SCALED)
    fonte_padrao = pygame.font.get_default_font()
    fonte = pygame.font.Font(fonte_padrao, 20)
    
    assets = {
        'fonte': fonte,
    }

    state = {
        # Use a chave 't0' para armazenar o tempo anterior
        # O valor -1 indica que o tempo anterior ainda não foi definido
        't0': -1,
    }

    return window, assets, state


def desenha(window, assets, state):
    window.fill((0, 0, 0))

    fps = 0
    # Sua tarefa é atualizar a variável fps com o framerate atual (FPS)
    # Dica: use pygame.time.get_ticks() para obter o tempo atual em milissegundos e armazene em uma variável t1
    # Dica: calcule o FPS
    # Dica: a chave 't0' no dicionário state deve armazenar o tempo anterior. Não se esqueça de atualizar o valor de t0 para t1 no final do loop
    # Implemente o código abaixo:

    while True:
        t1 = pygame.time.get_ticks()
        if state['t0'] == -1:
            state['t0'] = t1
            continue
        delta_t = (t1 - state['t0']) / 1000  # Convertendo para segundos
        if delta_t > 0:
            fps = 1 / delta_t
        state['t0'] = t1
        break
    
    # Modifique apenas as linhas até este comentário.

    texto_fps = assets['fonte'].render(f'FPS: {fps:.2f}', True, (255, 255, 255))
    window.blit(texto_fps, (10, 10))
    
    pygame.display.update()


def atualiza_estado(state):
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            return False
    return True


if __name__ == '__main__':
    window, assets, state = inicializa()
    while atualiza_estado(state):
        desenha(window, assets, state)
