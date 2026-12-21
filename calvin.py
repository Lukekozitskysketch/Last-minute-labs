import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Screen settings (Scratch-inspired 4:3 aspect ratio, scaled up for modern monitors)
WIDTH, HEIGHT = 960, 720
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Calvin and Hobbes: The Game (Python Edition)")
clock = pygame.time.Clock()

# Colors
SKY_BLUE = (135, 206, 235)
GRASS_GREEN = (76, 175, 80)
DIRT_BROWN = (121, 85, 72)
CALVIN_SHIRT = (220, 38, 38)
CALVIN_HAIR = (253, 224, 71)
SKIN_TONE = (255, 218, 185)
PANTHER_BLACK = (20, 20, 25)
TIGER_ORANGE = (249, 115, 22)
WHITE = (255, 255, 255)
BLACK = (15, 15, 15)
TUNA_GOLD = (245, 158, 11)
MOE_PURPLE = (107, 33, 168)

# Fonts
font_ui = pygame.font.SysFont("comicsansms", 26, bold=True)
font_title = pygame.font.SysFont("comicsansms", 48, bold=True)
font_sub = pygame.font.SysFont("comicsansms", 24)


def draw_calvin(surface, rect, facing_right, anim_frame):
    """Draws a custom vector-style Calvin sprite."""
    x, y, w, h = rect
    # Legs (animated when moving)
    leg_offset = int(math.sin(anim_frame * 0.4) * 5) if anim_frame > 0 else 0
    pygame.draw.rect(surface, PANTHER_BLACK, (x + 10, y + 36 + leg_offset, 8, 14))
    pygame.draw.rect(surface, PANTHER_BLACK, (x + 22, y + 36 - leg_offset, 8, 14))
    # Shoes
    pygame.draw.rect(surface, WHITE, (x + 8, y + 48 + leg_offset, 11, 5))
    pygame.draw.rect(surface, WHITE, (x + 21, y + 48 - leg_offset, 11, 5))

    # Striped Red/Black Shirt
    pygame.draw.rect(surface, CALVIN_SHIRT, (x + 8, y + 20, 24, 18), border_radius=3)
    pygame.draw.line(surface, BLACK, (x + 8, y + 25), (x + 31, y + 25), 3)
    pygame.draw.line(surface, BLACK, (x + 8, y + 31), (x + 31, y + 31), 3)

    # Head
    pygame.draw.circle(surface, SKIN_TONE, (x + 20, y + 13), 11)

    # Spiky Blonde Hair
    spikes = [
        [(x + 8, y + 10), (x + 5, y + 1), (x + 13, y + 6)],
        [(x + 12, y + 6), (x + 14, y - 3), (x + 19, y + 5)],
        [(x + 18, y + 5), (x + 22, y - 4), (x + 25, y + 6)],
        [(x + 24, y + 6), (x + 32, y + 0), (x + 30, y + 10)],
    ]
    for spike in spikes:
        pygame.draw.polygon(surface, CALVIN_HAIR, spike)

    # Eyes
    eye_x = x + 24 if facing_right else x + 14
    pygame.draw.circle(surface, WHITE, (eye_x, y + 12), 3)
    pygame.draw.circle(surface, BLACK, (eye_x + (1 if facing_right else -1), y + 12), 1)


def draw_hobbes(surface, x, y, bob_offset):
    """Draws Hobbes waiting at the G.R.O.S.S. treehouse flag."""
    y = int(y + bob_offset)
    # Tail
    pygame.draw.arc(surface, TIGER_ORANGE, (x - 18, y + 15, 25, 25), 1.5, 4.7, 5)
    # Body
    pygame.draw.ellipse(surface, TIGER_ORANGE, (x, y + 15, 28, 36))
    # Belly
    pygame.draw.ellipse(surface, WHITE, (x + 6, y + 20, 16, 24))
    # Stripes
    pygame.draw.line(surface, BLACK, (x + 1, y + 24), (x + 8, y + 24), 2)
    pygame.draw.line(surface, BLACK, (x + 20, y + 24), (x + 27, y + 24), 2)
    pygame.draw.line(surface, BLACK, (x + 1, y + 32), (x + 8, y + 32), 2)
    pygame.draw.line(surface, BLACK, (x + 20, y + 32), (x + 27, y + 32), 2)
    # Head
    pygame.draw.circle(surface, TIGER_ORANGE, (x + 14, y + 10), 13)
    pygame.draw.circle(surface, WHITE, (x + 14, y + 13), 8)
    # Ears
    pygame.draw.circle(surface, TIGER_ORANGE, (x + 4, y), 4)
    pygame.draw.circle(surface, TIGER_ORANGE, (x + 24, y), 4)
    # Eyes & Nose
    pygame.draw.circle(surface, BLACK, (x + 10, y + 8), 2)
    pygame.draw.circle(surface, BLACK, (x + 18, y + 8), 2)
    pygame.draw.polygon(surface, BLACK, [(x + 12, y + 12), (x + 16, y + 12), (x + 14, y + 15)])


def draw_tuna(surface, rect, bob):
    """Draws a collectible Tuna Sandwich."""
    x, y, w, h = rect
    y += int(bob)
    # Bread slices & Tuna filling
    pygame.draw.polygon(surface, (230, 190, 138), [(x, y + 16), (x + 14, y + 4), (x + 28, y + 16)])
    pygame.draw.rect(surface, (244, 114, 182), (x + 2, y + 15, 24, 4))
    pygame.draw.rect(surface, (210, 165, 110), (x, y + 19, 28, 6), border_radius=2)


def draw_enemy(surface, rect, label):
    """Draws Moe or Rosalyn patrolling a platform."""
    x, y, w, h = rect
    pygame.draw.rect(surface, MOE_PURPLE, rect, border_radius=6)
    pygame.draw.circle(surface, SKIN_TONE, (x + w // 2, y + 12), 10)
    # Angry eyebrows
    pygame.draw.line(surface, BLACK, (x + 10, y + 8), (x + 18, y + 11), 2)
    pygame.draw.line(surface, BLACK, (x + 30, y + 8), (x + 22, y + 11), 2)
    tag = pygame.font.SysFont("arial", 13, bold=True).render(label, True, WHITE)
    surface.blit(tag, (x + w // 2 - tag.get_width() // 2, y - 18))


class Enemy:
    def __init__(self, x, y, left_bound, right_bound, speed, name):
        self.rect = pygame.Rect(x, y, 40, 48)
        self.left_bound = left_bound
        self.right_bound = right_bound
        self.speed = speed
        self.name = name

    def update(self):
        self.rect.x += self.speed
        if self.rect.left <= self.left_bound or self.rect.right >= self.right_bound:
            self.speed *= -1


def build_levels():
    """Returns 3 handcrafted levels inspired by Calvin and Hobbes adventures."""
    return [
        # Level 1: The Backyard & Woods
        {
            "title": "Level 1: The Backyard Woods",
            "spawn": (60, 560),
            "goal": (850, 140),
            "platforms": [
                pygame.Rect(0, 640, 960, 80),      # Ground
                pygame.Rect(180, 530, 180, 24),
                pygame.Rect(440, 440, 200, 24),
                pygame.Rect(160, 340, 180, 24),
                pygame.Rect(420, 250, 180, 24),
                pygame.Rect(700, 190, 220, 24),    # Treehouse ledge
            ],
            "tunas": [
                pygame.Rect(255, 490, 28, 28),
                pygame.Rect(525, 400, 28, 28),
                pygame.Rect(235, 300, 28, 28),
                pygame.Rect(495, 210, 28, 28),
            ],
            "enemies": [
                Enemy(450, 392, 440, 640, 2, "MOE"),
            ],
            "hazards": [
                pygame.Rect(390, 622, 160, 18),    # Mud puddle
            ],
        },
        # Level 2: Spaceman Spiff's Planet Zorg
        {
            "title": "Level 2: Planet Zorg (Recess)",
            "spawn": (50, 560),
            "goal": (860, 120),
            "platforms": [
                pygame.Rect(0, 640, 260, 80),
                pygame.Rect(340, 580, 160, 24),
                pygame.Rect(580, 510, 180, 24),
                pygame.Rect(320, 410, 190, 24),
                pygame.Rect(80, 320, 170, 24),
                pygame.Rect(340, 230, 220, 24),
                pygame.Rect(680, 170, 240, 24),
            ],
            "tunas": [
                pygame.Rect(405, 540, 28, 28),
                pygame.Rect(655, 470, 28, 28),
                pygame.Rect(150, 280, 28, 28),
                pygame.Rect(435, 190, 28, 28),
            ],
            "enemies": [
                Enemy(330, 362, 320, 510, 3, "MOE"),
                Enemy(350, 182, 340, 560, 2, "ROSALYN"),
            ],
            "hazards": [
                pygame.Rect(260, 680, 700, 40),    # Bottomless pit
            ],
        },
        # Level 3: Escape from Babysitter Rosalyn
        {
            "title": "Level 3: G.R.O.S.S. Headquarters",
            "spawn": (50, 560),
            "goal": (860, 110),
            "platforms": [
                pygame.Rect(0, 640, 200, 80),
                pygame.Rect(270, 560, 130, 24),
                pygame.Rect(480, 490, 130, 24),
                pygame.Rect(700, 420, 160, 24),
                pygame.Rect(450, 330, 150, 24),
                pygame.Rect(200, 250, 160, 24),
                pygame.Rect(450, 180, 150, 24),
                pygame.Rect(710, 160, 210, 24),
            ],
            "tunas": [
                pygame.Rect(320, 520, 28, 28),
                pygame.Rect(765, 380, 28, 28),
                pygame.Rect(265, 210, 28, 28),
                pygame.Rect(510, 140, 28, 28),
            ],
            "enemies": [
                Enemy(705, 372, 700, 860, 3, "ROSALYN"),
                Enemy(205, 202, 200, 360, 3, "MOE"),
            ],
            "hazards": [
                pygame.Rect(200, 680, 760, 40),
            ],
        },
    ]


def main():
    levels = build_levels()
    current_level_idx = 0
    score = 0
    game_state = "TITLE"  # TITLE, PLAYING, WIN

    def load_level(idx):
        lvl = levels[idx]
        player_rect = pygame.Rect(lvl["spawn"][0], lvl["spawn"][1], 40, 52)
        platforms = lvl["platforms"]
        tunas = [t.copy() for t in lvl["tunas"]]
        enemies = [Enemy(e.rect.x, e.rect.y, e.left_bound, e.right_bound, e.speed, e.name) for e in lvl["enemies"]]
        hazards = lvl["hazards"]
        goal_rect = pygame.Rect(lvl["goal"][0], lvl["goal"][1], 40, 50)
        return player_rect, platforms, tunas, enemies, hazards, goal_rect, lvl["title"]

    player, platforms, tunas, enemies, hazards, goal, level_title = load_level(current_level_idx)
    vel_y = 0
    on_ground = False
    facing_right = True
    anim_frame = 0
    tick = 0

    while True:
        tick += 1
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if game_state == "TITLE" and event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    game_state = "PLAYING"
                elif game_state == "WIN" and event.key == pygame.K_r:
                    current_level_idx = 0
                    score = 0
                    player, platforms, tunas, enemies, hazards, goal, level_title = load_level(0)
                    game_state = "PLAYING"
                elif game_state == "PLAYING":
                    if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w) and on_ground:
                        vel_y = -15.5
                        on_ground = False
                    elif event.key == pygame.K_r:
                        player, platforms, tunas, enemies, hazards, goal, level_title = load_level(current_level_idx)
                        vel_y = 0

        if game_state == "TITLE":
            screen.fill(SKY_BLUE)
            pygame.draw.rect(screen, GRASS_GREEN, (0, 600, WIDTH, 120))
            title_surf = font_title.render("CALVIN & HOBBES: THE GAME", True, CALVIN_SHIRT)
            sub_surf = font_sub.render("Collect Tuna Sandwiches and reach Hobbes at the G.R.O.S.S. Flag!", True, BLACK)
            start_surf = font_ui.render("Press SPACE to Start", True, WHITE)
            pygame.draw.rect(screen, BLACK, (WIDTH // 2 - 160, 415, 320, 50), border_radius=10)
            screen.blit(title_surf, (WIDTH // 2 - title_surf.get_width() // 2, 180))
            screen.blit(sub_surf, (WIDTH // 2 - sub_surf.get_width() // 2, 270))
            screen.blit(start_surf, (WIDTH // 2 - start_surf.get_width() // 2, 422))
            draw_calvin(screen, pygame.Rect(380, 548, 40, 52), True, tick)
            draw_hobbes(screen, 520, 548, math.sin(tick * 0.1) * 4)
            pygame.display.flip()
            clock.tick(FPS)
            continue

        if game_state == "WIN":
            screen.fill(SKY_BLUE)
            pygame.draw.rect(screen, GRASS_GREEN, (0, 600, WIDTH, 120))
            win_surf = font_title.render("G.R.O.S.S. MISSION COMPLETE!", True, CALVIN_SHIRT)
            score_surf = font_ui.render(f"Final Tuna Score: {score}", True, BLACK)
            restart_surf = font_sub.render("Press R to Play Again", True, BLACK)
            screen.blit(win_surf, (WIDTH // 2 - win_surf.get_width() // 2, 180))
            screen.blit(score_surf, (WIDTH // 2 - score_surf.get_width() // 2, 270))
            screen.blit(restart_surf, (WIDTH // 2 - restart_surf.get_width() // 2, 340))
            draw_calvin(screen, pygame.Rect(410, 548, 40, 52), True, tick)
            draw_hobbes(screen, 480, 548, math.sin(tick * 0.15) * 6)
            pygame.display.flip()
            clock.tick(FPS)
            continue

        # --- PLAYING STATE ---
        keys = pygame.key.get_pressed()
        dx = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -6
            facing_right = False
            anim_frame += 1
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = 6
            facing_right = True
            anim_frame += 1
        else:
            anim_frame = 0

        # Horizontal movement & collision
        player.x += dx
        player.x = max(0, min(WIDTH - player.width, player.x))
        for plat in platforms:
            if player.colliderect(plat):
                if dx > 0:
                    player.right = plat.left
                elif dx < 0:
                    player.left = plat.right

        # Gravity & vertical movement
        vel_y += 0.75
        if vel_y > 16:
            vel_y = 16
        player.y += int(vel_y)
        on_ground = False

        for plat in platforms:
            if player.colliderect(plat):
                if vel_y > 0:
                    player.bottom = plat.top
                    vel_y = 0
                    on_ground = True
                elif vel_y < 0:
                    player.top = plat.bottom
                    vel_y = 0

        # Update Enemies
        for enemy in enemies:
            enemy.update()
            if player.colliderect(enemy.rect):
                # Stomp on enemy head
                if vel_y > 0 and player.bottom - vel_y <= enemy.rect.top + 12:
                    enemies.remove(enemy)
                    vel_y = -11
                    score += 50
                else:
                    # Reset current level
                    player, platforms, tunas, enemies, hazards, goal, level_title = load_level(current_level_idx)
                    vel_y = 0
                    break

        # Check Hazards
        for haz in hazards:
            if player.colliderect(haz):
                player, platforms, tunas, enemies, hazards, goal, level_title = load_level(current_level_idx)
                vel_y = 0
                break

        # Collect Tuna Sandwiches
        for tuna in tunas[:]:
            if player.colliderect(tuna):
                tunas.remove(tuna)
                score += 100

        # Check Goal (Hobbes)
        if player.colliderect(goal):
            current_level_idx += 1
            if current_level_idx >= len(levels):
                game_state = "WIN"
            else:
                player, platforms, tunas, enemies, hazards, goal, level_title = load_level(current_level_idx)
                vel_y = 0

        # --- RENDER ---
        screen.fill(SKY_BLUE)

        # Decorative Scratch-style clouds
        for cx, cy in [(120, 90), (450, 70), (760, 110)]:
            pygame.draw.circle(screen, WHITE, (cx, cy), 28)
            pygame.draw.circle(screen, WHITE, (cx + 25, cy - 8), 32)
            pygame.draw.circle(screen, WHITE, (cx + 50, cy), 26)

        # Draw Platforms
        for plat in platforms:
            pygame.draw.rect(screen, DIRT_BROWN, plat, border_radius=4)
            pygame.draw.rect(screen, GRASS_GREEN, (plat.x, plat.y, plat.width, 8), border_radius=4)

        # Draw Hazards
        for haz in hazards:
            color = (101, 67, 33) if haz.y < 650 else (239, 68, 68)
            pygame.draw.rect(screen, color, haz)

        # Draw Tuna Sandwiches
        bob = math.sin(tick * 0.1) * 4
        for tuna in tunas:
            draw_tuna(screen, tuna, bob)

        # Draw Goal (G.R.O.S.S. Flag + Hobbes)
        pygame.draw.line(screen, BLACK, (goal.x + 36, goal.y - 20), (goal.x + 36, goal.y + 50), 3)
        pygame.draw.polygon(screen, CALVIN_SHIRT, [(goal.x + 36, goal.y - 20), (goal.x + 68, goal.y - 10), (goal.x + 36, goal.y)])
        draw_hobbes(screen, goal.x, goal.y, math.sin(tick * 0.12) * 3)

        # Draw Enemies
        for enemy in enemies:
            draw_enemy(screen, enemy.rect, enemy.name)

        # Draw Calvin
        draw_calvin(screen, player, facing_right, anim_frame)

        # Scratch-style HUD Variables
        pygame.draw.rect(screen, WHITE, (14, 14, 210, 40), border_radius=8)
        pygame.draw.rect(screen, TUNA_GOLD, (14, 14, 210, 40), 2, border_radius=8)
        score_text = font_ui.render(f"Tuna Score: {score}", True, BLACK)
        screen.blit(score_text, (24, 17))

        lvl_text = font_sub.render(level_title, True, BLACK)
        screen.blit(lvl_text, (WIDTH - lvl_text.get_width() - 20, 18))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
