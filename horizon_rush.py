import os
import random
import sys
import pygame

pygame.init()
pygame.display.set_caption("HORIZON RUSH")
ANDROID = sys.platform == "android" or "ANDROID_ARGUMENT" in os.environ
BASE_W, BASE_H = 960, 540
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) if ANDROID else pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)
canvas = pygame.Surface((BASE_W, BASE_H))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 32)
big = pygame.font.Font(None, 64)

ROAD_X, ROAD_W = 245, 470
player = pygame.Rect(BASE_W // 2 - 31, BASE_H - 142, 62, 112)
traffic = []
score = 0
speed = 300.0
spawn_timer = 0.0
road_scroll = 0.0
nitro = 100.0
nitro_active = False
running = True
crashed = False

def draw_text(text, x, y, face=font, color=(245, 248, 255)):
    canvas.blit(face.render(text, True, color), (x, y))

def draw_car(rect, body, glass, player_car=False):
    pygame.draw.rect(canvas, (8, 10, 15), rect.inflate(8, 8), border_radius=18)
    pygame.draw.rect(canvas, body, rect, border_radius=17)
    pygame.draw.polygon(canvas, body, [
        (rect.centerx, rect.top - 3),
        (rect.left + 7, rect.top + 24),
        (rect.left + 3, rect.bottom - 18),
        (rect.centerx, rect.bottom + 3),
        (rect.right - 3, rect.bottom - 18),
        (rect.right - 7, rect.top + 24)
    ])
    pygame.draw.rect(canvas, glass, (rect.x + 11, rect.y + 25, rect.w - 22, 29), border_radius=8)
    pygame.draw.rect(canvas, (20, 25, 32), (rect.x + 9, rect.y + 62, rect.w - 18, 17), border_radius=5)
    if player_car:
        pygame.draw.line(canvas, (235, 240, 245), (rect.x + 9, rect.y + 13), (rect.x + 20, rect.y + 13), 4)
        pygame.draw.line(canvas, (235, 240, 245), (rect.right - 20, rect.y + 13), (rect.right - 9, rect.y + 13), 4)
        pygame.draw.rect(canvas, (0, 210, 255), (rect.x + 5, rect.bottom - 17, 8, 5), border_radius=2)
        pygame.draw.rect(canvas, (0, 210, 255), (rect.right - 13, rect.bottom - 17, 8, 5), border_radius=2)

def reset_game():
    global score, speed, spawn_timer, crashed, traffic, nitro
    score = 0
    speed = 300.0
    spawn_timer = 0.0
    traffic = []
    player.centerx = BASE_W // 2
    crashed = False
    nitro = 100.0

while running:
    dt = min(clock.tick(60) / 1000.0, 0.04)
    left = right = accelerate = boost = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif crashed and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                reset_game()
        elif event.type in (pygame.FINGERDOWN, pygame.FINGERMOTION):
            px, py = event.x * BASE_W, event.y * BASE_H
            if py > BASE_H * 0.65:
                left = px < BASE_W * 0.34
                right = px > BASE_W * 0.66
                accelerate = BASE_W * 0.34 <= px <= BASE_W * 0.66
            boost = px > BASE_W * 0.78 and py < BASE_H * 0.45
            if crashed and event.type == pygame.FINGERDOWN:
                reset_game()
        elif event.type == pygame.FINGERUP:
            left = right = accelerate = boost = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx = event.pos[0] * BASE_W / max(1, screen.get_width())
            my = event.pos[1] * BASE_H / max(1, screen.get_height())
            if crashed:
                reset_game()
            elif my > BASE_H * 0.65:
                left = mx < BASE_W * 0.34
                right = mx > BASE_W * 0.66
                accelerate = BASE_W * 0.34 <= mx <= BASE_W * 0.66
            elif mx > BASE_W * 0.78 and my < BASE_H * 0.45:
                boost = True

    keys = pygame.key.get_pressed()
    left = left or keys[pygame.K_LEFT] or keys[pygame.K_a]
    right = right or keys[pygame.K_RIGHT] or keys[pygame.K_d]
    accelerate = accelerate or keys[pygame.K_UP] or keys[pygame.K_w]
    boost = boost or keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]

    if not crashed:
        player.x += int((right - left) * 390 * dt)
        player.x = max(ROAD_X + 18, min(ROAD_X + ROAD_W - player.width - 18, player.x))
        nitro_active = boost and nitro > 0
        if nitro_active:
            nitro = max(0.0, nitro - 38.0 * dt)
        else:
            nitro = min(100.0, nitro + 13.0 * dt)
        speed = (560.0 if nitro_active else 410.0) if accelerate or nitro_active else 290.0
        road_scroll = (road_scroll + speed * dt) % 100

        spawn_timer += dt
        if spawn_timer > max(0.42, 1.05 - score * 0.008):
            spawn_timer = 0.0
            lane_x = random.choice([ROAD_X + 72, ROAD_X + 205, ROAD_X + 338])
            traffic.append(pygame.Rect(lane_x, -125, 54, 96))

    canvas.fill((18, 44, 54))
    pygame.draw.rect(canvas, (34, 104, 76), (0, 0, BASE_W, BASE_H))
    pygame.draw.polygon(canvas, (25, 78, 67), [(0, 170), (120, 75), (245, 170), (390, 95), (520, 175), (690, 80), (850, 175), (960, 105), (960, 0), (0, 0)])
    for y in range(-80, BASE_H + 80, 130):
        yy = int((y + road_scroll * 1.4) % (BASE_H + 130)) - 65
        pygame.draw.circle(canvas, (18, 67, 49), (150, yy), 22)
        pygame.draw.circle(canvas, (18, 67, 49), (810, yy + 40), 25)

    pygame.draw.rect(canvas, (42, 45, 53), (ROAD_X, 0, ROAD_W, BASE_H))
    pygame.draw.line(canvas, (245, 238, 205), (ROAD_X + 9, 0), (ROAD_X + 9, BASE_H), 5)
    pygame.draw.line(canvas, (245, 238, 205), (ROAD_X + ROAD_W - 9, 0), (ROAD_X + ROAD_W - 9, BASE_H), 5)
    for y in range(-100, BASE_H + 100, 100):
        yy = int((y + road_scroll) % (BASE_H + 100)) - 50
        pygame.draw.rect(canvas, (220, 222, 215), (BASE_W // 2 - 4, yy, 8, 48))

    for car in traffic[:]:
        if not crashed:
            car.y += int(speed * dt)
        draw_car(car, (180, 75, 58), (45, 61, 73))
        if car.top > BASE_H:
            traffic.remove(car)
            score += 1
        elif player.colliderect(car):
            crashed = True

    draw_car(player, (17, 19, 24), (62, 82, 96), player_car=True)
    draw_text("HORIZON RUSH", 24, 18, big)
    draw_text(f"SCORE: {score}", 27, 83)
    draw_text(f"SPEED: {int(speed)}", 27, 119)
    draw_text("NITRO", BASE_W - 150, 24, font, (90, 225, 255))
    pygame.draw.rect(canvas, (22, 28, 38), (BASE_W - 155, 58, 125, 13), border_radius=6)
    pygame.draw.rect(canvas, (0, 205, 255), (BASE_W - 155, 58, int(125 * nitro / 100), 13), border_radius=6)
    draw_text("HOLD SHIFT / TOP-RIGHT", BASE_W - 260, 82, pygame.font.Font(None, 20), (190, 220, 235))
    draw_text("LEFT", 45, BASE_H - 62)
    draw_text("ACCELERATE", BASE_W // 2 - 75, BASE_H - 62)
    draw_text("RIGHT", BASE_W - 135, BASE_H - 62)

    if crashed:
        overlay = pygame.Surface((BASE_W, BASE_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 145))
        canvas.blit(overlay, (0, 0))
        draw_text("CRASH!", BASE_W // 2 - 105, BASE_H // 2 - 50, big, (255, 210, 110))
        draw_text("Tap screen or press ENTER to restart", BASE_W // 2 - 220, BASE_H // 2 + 18)

    if ANDROID:
        screen.blit(pygame.transform.smoothscale(canvas, screen.get_size()), (0, 0))
    else:
        current = pygame.display.get_surface()
        screen = current
        screen.blit(pygame.transform.smoothscale(canvas, screen.get_size()), (0, 0))
    pygame.display.flip()

pygame.quit()
