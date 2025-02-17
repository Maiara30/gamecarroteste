import pandas as pd
import win32
import random
import pygame

# Inicializa o pygame
pygame.init()

# Definir cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
AMARELO = (255, 255, 0)
AZUL = (0, 0, 255)

# Definir a tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo de Corrida 2D")

# Carregar imagens
carro_img = pygame.image.load("./asset/car1_1.png")
obstaculo_img = pygame.image.load("./asset/Porsche.png")
fundo_img = pygame.image.load("./asset/fund.png")
menu_img = pygame.image.load("./asset/tela_Menu.png")


# Redimensionar as imagens
carro_img = pygame.transform.scale(carro_img, (50, 100))
carro_img = pygame.transform.rotate(carro_img,90)
obstaculo_img = pygame.transform.scale(obstaculo_img, (50, 50))
obstaculo_img =pygame.transform.rotate(obstaculo_img,90)
fundo_img = pygame.transform.scale(fundo_img, (LARGURA, ALTURA))
menu_img = pygame.transform.scale(menu_img, (LARGURA, ALTURA))

# Carregar sons (substitua os caminhos para os seus arquivos de som)
pygame.mixer.init()
som_fundo = pygame.mixer.Sound("./asset/musica_fundo.mp3.mp3")  # Som de fundo
som_colisao = pygame.mixer.Sound("./asset/colisao.mp3")  # Som de colisão
som_menu = pygame.mixer.Sound("./asset/music_menu.mp3")  # Som de fundo do menu



# Função para desenhar o menu
# Função para desenhar o menu
def menu():
    rodando = True
    som_menu.play(loops=-1, fade_ms=200)

    menu_img_redimensionada = pygame.transform.scale(menu_img, (LARGURA, ALTURA))

    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:

                rodando = False
            if evento.type == pygame.MOUSEBUTTONDOWN:
                # Obter a posição do clique do mouse
                pos = pygame.mouse.get_pos()
                if 300 <= pos[0] <= 500 and 150 <= pos[1] <= 200:  # Iniciar Jogo
                    som_menu.stop() # Parar o som de fundo do menu
                    jogo()  # Chama a função que inicia o jogo
                    som_menu.play(loops=-1, fade_ms=200)  # Retorna o som do menu quando o jogo acabar
                elif 300 <= pos[0] <= 500 and 250 <= pos[1] <= 300:  # Sair

                    rodando = False

        # Desenha a imagem de fundo do menu
        tela.blit(menu_img, (0, 0))

        tela.blit(menu_img_redimensionada, (0, 0))

        # Desenhar o título do jogo
        titulo = fonte_menu.render("Jogo de Corrida 2D", True, AMARELO)
        tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 50))

        # Definir cores dos botões
        fundo_botao = (0, 0, 0)  # Preto (fundo dos botões)

        cor_texto = BRANCO  # Branco (cor do texto)
        largura_borda = 5

        # Botão "Iniciar Jogo" (com fundo preto e bordas arredondadas)
        botão_iniciar = pygame.Rect(300, 150, 200, 50)
        pygame.draw.rect(tela, fundo_botao, botão_iniciar, border_radius=20)  # Fundo preto e bordas arredondadas


        # Botão "Sair" (com fundo preto e bordas arredondadas)
        botão_sair = pygame.Rect(300, 250, 200, 50)
        pygame.draw.rect(tela, fundo_botao, botão_sair, border_radius=20)  # Fundo preto e bordas arredondadas


        # Texto dos botões (em branco)
        iniciar_texto = fonte_opcoes.render("Iniciar Jogo", True, cor_texto)
        sair_texto = fonte_opcoes.render("Sair", True, cor_texto)

        tela.blit(iniciar_texto, (LARGURA // 2 - iniciar_texto.get_width() // 2, 160))
        tela.blit(sair_texto, (LARGURA // 2 - sair_texto.get_width() // 2, 260))

        # Atualizar a tela
        pygame.display.update()

# Função do jogo
def jogo():
    # Lógica do jogo
    carro_x = LARGURA // 2 - 10
    carro_y = ALTURA - 80
    carro_velocidade = 5
    obstaculos = []
    clock = pygame.time.Clock()
    rodando = True
    pontos = 0

    # Tocar o som de fundo do jogo (loop)
    som_fundo.play(loops=-1, fade_ms=200)

    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and carro_x > 0:
            carro_x -= carro_velocidade
        if teclas[pygame.K_RIGHT] and carro_x < LARGURA - 50:
            carro_x += carro_velocidade

        # Gerar novos obstáculos
        if random.randint(1, 60) == 1:  # A cada 60 quadros, cria um novo obstáculo
            obstaculo_x = random.randint(0, LARGURA - 50)
            obstaculo_y = -50  # Começa fora da tela
            obstaculos.append([obstaculo_x, obstaculo_y, False])  # Adiciona um novo obstáculo

        # Atualizar a posição dos obstáculos e contar pontos
        for obstaculo in obstaculos:
            obstaculo[1] += 8  # Velocidade do obstáculo

            # Se o obstáculo já passou da posição do carro (em relação ao eixo Y)
            if obstaculo[1] > carro_y + 50 and not obstaculo[2]:  # Verifica se não foi contado ainda
                obstaculo[2] = True  # Marca que o obstáculo já passou do carro
                pontos += 1  # Aumenta a pontuação

        # Remover obstáculos que saíram da tela
        obstaculos = [obstaculo for obstaculo in obstaculos if obstaculo[1] < ALTURA]

        # Verificar colisões
        for obstaculo in obstaculos:
            if carro_x < obstaculo[0] + 50 and carro_x + 50 > obstaculo[0] and carro_y < obstaculo[1] + 50 and carro_y + 50 > obstaculo[1]:
                som_fundo.stop()  # Parar o som de fundo ao colidir
                som_colisao.play()  # Tocar o som de colisão
                rodando = False  # O jogo termina se houver colisão

        # Atualiza a tela
        tela.blit(fundo_img, (0, 0))  # Fundo
        tela.blit(carro_img, (carro_x, carro_y))  # Desenha o carro

        # Desenha os obstáculos
        for obstaculo in obstaculos:
            tela.blit(obstaculo_img, (obstaculo[0], obstaculo[1]))

        # Exibir pontos
        pontos_texto = fonte_opcoes.render(f"Pontos: {pontos}", True, BRANCO)
        tela.blit(pontos_texto, (10, 10))

        pygame.display.update()
        clock.tick(60)  # Taxa de quadros por segundo

    # Parar o som de fundo quando o jogo acabar
    som_fundo.stop()

    # Exibir uma tela de fim de jogo
    tela.fill(PRETO)  # Fundo preto
    fim_texto = fonte_menu.render("Fim de Jogo", True, AMARELO)
    tela.blit(fim_texto, (LARGURA // 2 - fim_texto.get_width() // 2, ALTURA // 2 - fim_texto.get_height() // 2))
    pygame.display.update()
    pygame.time.wait(2000)  # Espera 2 segundos antes de fechar




# Definir o texto do menu
fonte_menu = pygame.font.SysFont(None, 50)
fonte_opcoes = pygame.font.SysFont(None, 30)


# Iniciar o menu
menu()

# Finalizar o pygame
pygame.quit()
