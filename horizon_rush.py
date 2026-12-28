import os, random, sys
import pygame

W, H = 960, 540
ANDROID = sys.platform == "android" or "ANDROID_ARGUMENT" in os.environ

# Initialize SDL/Pygame in stages so devices that reject the fullscreen
# mode can still start the game in a normal landscape window.
pygame.init()
pygame.display.init()
pygame.display.set_caption("HORIZON RUSH")
if ANDROID:
    try:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    except pygame.error:
        screen = pygame.display.set_mode((W, H))
else:
    screen = pygame.display.set_mode((W, H), pygame.RESIZABLE)
canvas = pygame.Surface((W, H))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 34)
big = pygame.font.Font(None, 64)
road_x, road_w = 245, 470
player = pygame.Rect(W//2-28,H-125,56,92)
cars=[]
score=0
speed=300
spawn=0
running=True
touch_left=touch_right=touch_go=False
def label(s,x,y,f=font,c=(245,250,255)):
    canvas.blit(f.render(s,True,c),(x,y))
while running:
    dt=min(clock.tick(60)/1000,0.04)
    left=right=go=False
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        if e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE: running=False
        if e.type in (pygame.FINGERDOWN,pygame.FINGERMOTION):
            px=e.x*W; py=e.y*H
            left=px<W*.3 and py>H*.65
            right=px>W*.7 and py>H*.65
            go=py>H*.65
        if e.type==pygame.FINGERUP: left=right=go=False
        if e.type==pygame.MOUSEBUTTONDOWN:
            if e.pos[0]<screen.get_width()*.3: left=True
            elif e.pos[0]>screen.get_width()*.7: right=True
    keys=pygame.key.get_pressed()
    left=left or keys[pygame.K_LEFT] or keys[pygame.K_a]
    right=right or keys[pygame.K_RIGHT] or keys[pygame.K_d]
    go=go or keys[pygame.K_UP] or keys[pygame.K_w]
    player.x += (right-left)*int(380*dt)
    player.x=max(road_x+15,min(road_x+road_w-15-player.width,player.x))
    speed=380 if go else 270
    spawn += dt
    if spawn>max(.38,1.05-score*.006):
        spawn=0
        x=random.randint(road_x+35,road_x+road_w-75)
        cars.append(pygame.Rect(x,-110,48,82))
    canvas.fill((18,35,53))
    pygame.draw.rect(canvas,(40,112,79),(0,0,W,H))
    pygame.draw.rect(canvas,(38,42,52),(road_x,0,road_w,H))
    pygame.draw.line(canvas,(245,245,230),(road_x+8,0),(road_x+8,H),5)
    pygame.draw.line(canvas,(245,245,230),(road_x+road_w-8,0),(road_x+road_w-8,H),5)
    for y in range(-80,H,100):
        yy=(y+int(pygame.time.get_ticks()*.35))%H
        pygame.draw.rect(canvas,(225,225,210),(W//2-4,yy,8,48))
    pygame.draw.rect(canvas,(40,210,235),player,border_radius=12)
    pygame.draw.rect(canvas,(15,45,65),(player.x+9,player.y+13,player.w-18,27),border_radius=8)
    crash=False
    for car in cars[:]:
        car.y += int(speed*dt)
        pygame.draw.rect(canvas,(238,105,75),car,border_radius=10)
        pygame.draw.rect(canvas,(50,55,68),(car.x+8,car.y+12,car.w-16,24),border_radius=6)
        if car.top>H: cars.remove(car); score+=1
        elif player.colliderect(car): crash=True
    label("HORIZON RUSH",24,18,big)
    label("SCORE: "+str(score),24,82)
    label("LEFT",35,H-70); label("RIGHT",W-125,H-70); label("GO",W//2-20,H-70)
    if crash:
        label("CRASH!  Tap / press ENTER to restart",W//2-260,H//2,big,(255,210,100))
        pygame.display.flip()
        wait=True
        while wait:
            for e in pygame.event.get():
                if e.type==pygame.QUIT: running=False; wait=False
                if e.type==pygame.KEYDOWN and e.key in (pygame.K_RETURN,pygame.K_SPACE):
                    cars.clear(); score=0; player.x=W//2-28; wait=False
                if e.type==pygame.FINGERDOWN or e.type==pygame.MOUSEBUTTONDOWN:
                    cars.clear(); score=0; player.x=W//2-28; wait=False
            clock.tick(30)
    if ANDROID:
        frame=pygame.transform.smoothscale(canvas,screen.get_size())
        screen.blit(frame,(0,0))
    else:
        screen=pygame.display.get_surface()
        if screen.get_size()!=canvas.get_size():
            screen.blit(pygame.transform.smoothscale(canvas,screen.get_size()),(0,0))
        else: screen.blit(canvas,(0,0))
    pygame.display.flip()
pygame.quit()
