import pygame
import random

pygame.init()

# --- CONSTANTES UI ---
TAILLE = 20
NB_CASES = 30
LARG, HAUT = NB_CASES * TAILLE, NB_CASES * TAILLE

fen = pygame.display.set_mode((LARG, HAUT))
pygame.display.set_caption("Snake 3D Style - Wrap Around")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 22, bold=True)

# Couleurs
VERT_CLAIR = (70, 255, 70)
ROUGE = (255, 80, 80)
FOND = (25, 25, 25)
GRILLE = (40, 40, 40)

# --- VARIABLES ---
serpent = [(10, 10)]
direction = (1, 0)
pomme = (15, 15)
score = 0

# --- DESSINS AVANCÉS ---
def dessiner_cube(x, y, couleur):
    rect = pygame.Rect(x, y, TAILLE, TAILLE)

    pygame.draw.rect(fen, couleur, rect)
    pygame.draw.rect(fen, (couleur[0]//2, couleur[1]//2, couleur[2]//2), rect, 5)

    pygame.draw.line(fen, (255,255,255), (x, y), (x + TAILLE, y), 2)
    pygame.draw.line(fen, (220,220,220), (x, y), (x, y + TAILLE), 2)

def dessiner_pomme(x, y):
    cx, cy = x*TAILLE + TAILLE//2, y*TAILLE + TAILLE//2

    pygame.draw.circle(fen, (150, 0, 0), (cx+3, cy+3), TAILLE//2)
    pygame.draw.circle(fen, ROUGE, (cx, cy), TAILLE//2)
    pygame.draw.circle(fen, (255,180,180), (cx-4, cy-4), TAILLE//6)

def dessiner_grille():
    for x in range(0, LARG, TAILLE):
        pygame.draw.line(fen, GRILLE, (x, 0), (x, HAUT))
    for y in range(0, HAUT, TAILLE):
        pygame.draw.line(fen, GRILLE, (0, y), (LARG, y))

def dessiner():
    fen.fill(FOND)
    dessiner_grille()

    for i, (sx, sy) in enumerate(serpent):
        couleur = (50, 200, 50) if i == 0 else VERT_CLAIR
        dessiner_cube(sx * TAILLE, sy * TAILLE, couleur)

    dessiner_pomme(pomme[0], pomme[1])

    txt = font.render(f"Score : {score}", True, (255,255,255))
    fen.blit(txt, (10, 10))

    pygame.display.update()

# --- BOUCLE DU JEU ---
running = True
while running:
    clock.tick(10)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif e.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif e.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif e.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    hx, hy = serpent[0]
    nx, ny = hx + direction[0], hy + direction[1]

    # --- WRAP-AROUND (PAS GAME OVER SUR LES MURS) ---
    nx %= NB_CASES
    ny %= NB_CASES

    # --- COLLISION AVEC SOI-MÊME ---
    if (nx, ny) in serpent:
        print("Game Over : tu t'es mangé toi-même")
        break

    serpent.insert(0, (nx, ny))

    if (nx, ny) == pomme:
        score += 1
        pomme = (random.randint(0, NB_CASES-1), random.randint(0, NB_CASES-1))
    else:
        serpent.pop()

    dessiner()

pygame.quit()
