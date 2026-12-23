import pygame
import random

pygame.init()
screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Miudinho na Cozinha")

clock = pygame.time.Clock()
running = True

# carregar sprite do ursinho e redimensionar
miudinho_img = pygame.image.load("miudinho.png").convert_alpha()
miudinho_img = pygame.transform.scale(miudinho_img, (64, 64))  # ajusta tamanho
miudinho_rect = miudinho_img.get_rect(center=(200, 500))

# variáveis de movimento
gravity = 0
jump_strength = -8
speed = 5

# obstáculos e ingredientes
obstacles = []
ingredients = []
scroll_speed = 5

while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and miudinho_rect.left > 0:
        miudinho_rect.x -= speed
        gravity = jump_strength  # pulinho ao andar
    if keys[pygame.K_RIGHT] and miudinho_rect.right < 400:
        miudinho_rect.x += speed
        gravity = jump_strength

    # aplicar gravidade (efeito de cair depois do pulinho)
    gravity += 0.5
    miudinho_rect.y += gravity
    if miudinho_rect.bottom > 560:
        miudinho_rect.bottom = 560
        gravity = 0

    # spawn obstáculos (longe do Miudinho)
    if random.randint(0, 30) == 1:
        x = random.randint(0, 360)
        if abs(x - miudinho_rect.x) > 100:  # distância mínima maior
            obstacles.append(pygame.Rect(x, -40, 40, 40))

    # spawn ingrediente (mais raro e longe do Miudinho)
    if random.randint(0, 200) == 1:
        x = random.randint(0, 360)
        if abs(x - miudinho_rect.x) > 100:
            ingredients.append(pygame.Rect(x, -40, 40, 40))

    # mover objetos
    for obs in obstacles[:]:
        obs.y += scroll_speed
        if obs.colliderect(miudinho_rect):
            print("Bateu na panela!")
            running = False
        if obs.top > 600:
            obstacles.remove(obs)

    for ing in ingredients[:]:
        ing.y += scroll_speed
        if ing.colliderect(miudinho_rect):
            print("Pegou ingrediente!")
            ingredients.remove(ing)
        if ing.top > 600:
            ingredients.remove(ing)

    # desenhar
    screen.fill((255, 255, 255))
    screen.blit(miudinho_img, miudinho_rect)
    for obs in obstacles:
        pygame.draw.rect(screen, (200, 0, 0), obs)
    for ing in ingredients:
        pygame.draw.rect(screen, (0, 200, 0), ing)
    pygame.display.flip()

pygame.quit()
