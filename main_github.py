#na plataforma usar #pgzero e import pygame
import pgzrun
import pygame


WIDTH = 600
HEIGHT = 600
TITLE = "Exemplo animação"
FPS = 30

WALK_SPEED = 3

#Configurações para a animação do sprite
frame_index = 0
animation_speed = 0.1
looking_left = False #verifica se o personagem está olhando para a esquerda

#Listas com o nome dos diferentes sprites
#Nota: Neste exemplo eu tenho dentro da pasta do meu projeto o arquivo principal (este daqui) e mais duas pastas. Uma pasta chamada "pasta_idle" com os sprites de idle e outra pasta chamada "pasta_walk" com os sprites de caminhada. 
personagem_idle = ["pasta_idle/sprite_idle0", "pasta_idle/sprite_idle1",
               "pasta_idle/sprite_idle2", "pasta_idle/sprite_idle3"]

personagem_walk = ["pasta_walk/sprite_walk0", "pasta_walk/sprite_walk1", 
               "pasta_walk/sprite_walk2", "pasta_walk/sprite_walk3",
               "pasta_walk/sprite_walk4", "pasta_walk/sprite_walk5",
               "pasta_walk/sprite_walk6", "pasta_walk/sprite_walk7"]


#Criando o ator (veja que a imagem inicial é o índice 0 da lista personagem_idle)
personagem = Actor(personagem_idle[0], (WIDTH // 2, HEIGHT // 2))

#Ao invés de colocar direto na função update(dt), criei uma função separada. Código fica mais limpo e organizado
def handle_input():
    global looking_left
    if keyboard.left and personagem.midleft[0] > -20: #para o personagem se tocar na borda esquerda
        personagem.x -= WALK_SPEED #anda para a direita na velocidade WALK_SPEED
        looking_left = True #personagem está olhando para a esquerda
    if keyboard.right and personagem.midright[0] < WIDTH + 20: #para o personagem se tocar na borda direita
        personagem.x += WALK_SPEED #anda para a direita na velocidade WALK_SPEED
        looking_left = False #personagem está olhando para a direita

#criando uma função para alterar a imagem do personagem. A função tem como parâmetro a lista de sprites que será usada na animação, assim podemos usar a mesma função para diferentes animações
def animation_new(list):
    global frame_index, animation_speed, looking_left
    frame_index += animation_speed #controla a velocidade da animação

    if frame_index >= len(list): #altera o index de volta para 0 quando chegar ao final da lista
        frame_index = 0

    personagem.image = list[int(frame_index)] #altera a imagem do ator para o frame atual

    if looking_left: #inverte a imagem do ator (só funciona com Pygame)
        personagem._surf = pygame.transform.flip(personagem._surf, True, False) #espelha a imagem para esquerda
    #Nota: eu não consegui fazer o espelhamento usando pgzero puro, talvez tenha um jeito, mas eu só consegui usando pygame diretamente. Outra forma seria ter uma outra lista com as imagens espelhadas e trocar a imagem do ator por essa lista quando o personagem estiver olhando para a esquerda, o que não é muito desejável.

def draw():
    screen.fill("white")
    personagem.draw()

def update(dt):
    if not keyboard.left and not keyboard.right: #se nenhuma tecla de movimento estiver sendo pressionada
        animation_new(personagem_idle) #a animação vai ser feita usando a lista nandor_idle
    elif keyboard.left or keyboard.right: #se alguma tecla de movimento estiver sendo pressionada
        animation_new(personagem_walk) #a animação vai ser feita usando a lista nandor_walk
    handle_input() #chama a função que trata o input do jogador


pgzrun.go() #não precisa dessa linha na plataforma