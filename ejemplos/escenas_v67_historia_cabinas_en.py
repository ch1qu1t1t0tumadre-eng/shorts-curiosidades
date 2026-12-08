"""v67 (EN) formato «historia»: por qué las puertas de los baños públicos no llegan al suelo
(hueco de abajo: se friega todo el suelo de una pasada, circula el aire y, si alguien se desmaya,
se le ven los pies y se le puede ayudar rápido)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(28.67, 36.94)   # "You see" -> "...reach them fast."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
STALL = (0.36, 0.62, 0.66)      # paneles de las cabinas (verde azulado)
WALLC = (0.93, 0.92, 0.86)
FLOORC = (0.70, 0.72, 0.76)
WATER = (0.55, 0.80, 1.0)
AIRC = (0.55, 0.85, 1.0)
SAWC = (0.80, 0.82, 0.88)
STAFF = (0.95, 0.65, 0.15)


def room(ctx, floor_y=1300, tiles=True, wall=WALLC):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    if tiles:
        for y in range(0, floor_y, 110):
            ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, FLOORC, 5)
    for x in range(-300, W + 300, 140):
        ctx.move_to(x, floor_y); ctx.line_to(x - 120, floor_y + 600); stroke(ctx, mix(FLOORC, INKC, 0.15), 3)


def stall(ctx, x, floor_y, w=300, h=760, gap=0.0, col=STALL, locked=False):
    """Puerta de cabina vista de frente con sus paneles laterales. gap = hueco hasta el suelo."""
    for sx in (-1, 1):   # paneles laterales finos
        ctx.rectangle(x + sx * (w / 2 + 6) - 9, floor_y - h - 20, 18, h + 20 - gap); fill_ink(ctx, mix(col, INKC, 0.25), 3)
        if gap > 0:
            ctx.rectangle(x + sx * (w / 2 + 6) - 6, floor_y - gap, 12, gap); fill(ctx, (0.75, 0.76, 0.80))
    ctx.rectangle(x - w / 2, floor_y - h, w, h - gap); fill_ink(ctx, col, 5)
    rrect(ctx, x + w / 2 - 70, floor_y - h * 0.55, 40, 22, 6); fill_ink(ctx, RED if locked else OKG, 3)


def feet(ctx, x, floor_y, lying=False, a=1.0):
    if lying:   # alguien en el suelo: zapatos de lado
        for k in (-1, 1):
            ellipse(ctx, x + k * 45, floor_y - 18, 42, 18); fill(ctx, (0.15, 0.13, 0.16), a)
    else:
        for k in (-1, 1):
            ellipse(ctx, x + k * 35, floor_y - 14, 30, 14); fill(ctx, (0.15, 0.13, 0.16), a)


def saw(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-260, -30); ctx.line_to(120, -45); ctx.line_to(120, 30); ctx.line_to(-260, 15); ctx.close_path(); fill_ink(ctx, SAWC, 4)
    for i in range(14):
        xx = -255 + i * 27
        ctx.move_to(xx, 15 + i * 1.0); ctx.line_to(xx + 13, 32 + i * 1.0); ctx.line_to(xx + 26, 16 + i * 1.0); fill(ctx, mix(SAWC, INKC, 0.3))
    rrect(ctx, 110, -70, 120, 110, 30); fill_ink(ctx, (0.85, 0.30, 0.20), 4)
    rrect(ctx, 140, -40, 60, 50, 20); fill(ctx, (0.15, 0.13, 0.16))
    ctx.restore()


def mop(ctx, x, floor_y, s=1.0, tilt=0.5):
    ctx.save(); ctx.translate(x, floor_y); ctx.scale(s, s)
    ctx.move_to(0, -30); ctx.line_to(-260 * tilt, -620); stroke(ctx, INKC, 20); ctx.move_to(0, -30); ctx.line_to(-260 * tilt, -620); stroke(ctx, WOOD, 13)
    rrect(ctx, -90, -40, 180, 34, 10); fill_ink(ctx, (0.30, 0.55, 0.95), 4)
    for k in range(9):
        ctx.move_to(-80 + k * 20, -8); ctx.line_to(-84 + k * 20, 0); stroke(ctx, WHITE, 8)
    ctx.restore()


def puddles(ctx, floor_y, a=1.0, seed=0):
    for j in range(5):
        x = 120 + (j * 223 + seed * 91) % 860
        ellipse(ctx, x, floor_y + 60 + (j % 3) * 60, 90 + (j % 2) * 40, 22); fill(ctx, WATER, 0.75 * a)


def air_in(ctx, x0, y, T, a=1.0, n=5, length=300):
    for k in range(n):
        ph = (T * 0.9 + k / n) % 1.0
        xx = x0 + length * ph
        ctx.move_to(xx - 80, y); ctx.curve_to(xx - 50, y - 18, xx - 20, y + 18, xx + 10, y); stroke(ctx, AIRC, 14 * a)
        ctx.move_to(xx + 5, y - 22); ctx.line_to(xx + 35, y); ctx.line_to(xx + 5, y + 22); stroke(ctx, AIRC, 13 * a)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico sierra la parte de abajo de una puerta de cabina (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    room(ctx)
    stall(ctx, 420, 1300, w=520, h=1000, gap=70)
    ctx.rectangle(160, 1230, 520, 70); fill(ctx, (0.15, 0.13, 0.16), 0.35)
    ph = 1 - abs((T * 2.0) % 2 - 1)
    for j in range(6):   # serrín
        q = (T * 2.5 + j / 6) % 1.0
        circle(ctx, 300 + 300 * ph - 60 + 40 * math.sin(j * 2.1), 1240 + 60 * q, 8); fill(ctx, (0.95, 0.85, 0.65), 1 - q)
    saw(ctx, 330 + 280 * ph, 1215, 1.45)
    worker(ctx, 860, 860, 1.05, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    ctx.move_to(790, 1010); ctx.line_to(330 + 280 * ph + 250, 1180); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy sawed the bottom off every stall door on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con hueco la fregona pasa ✓ / sin hueco se queda fuera ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        room(ctx)
        stall(ctx, 270, 1300, w=320, h=720, gap=60)
        mop(ctx, 270 + 60 * math.sin(T * 4), 1300, 0.8)
        stall(ctx, 810, 1300, w=320, h=720, gap=0)
        mop(ctx, 600, 1300, 0.8)
        ctx.restore()
        check(ctx, 270, 600, 1.6, pop(lt, 1.85), ok=True)
        check(ctx, 810, 600, 1.6, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DON'T STALL DOORS", ("TOUCH THE FLOOR?", WHITE)], T, t_fin=2.8, size=84)


def restroom(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210, -560, 420, 560); fill_ink(ctx, (0.92, 0.88, 0.80), 5)
    rrect(ctx, -70, -260, 140, 260, 8); fill_ink(ctx, STALL, 4)
    rrect(ctx, -60, -430, 120, 110, 14); fill_ink(ctx, (0.35, 0.60, 1.0), 4); text(ctx, "WC", 0, -375, 54, WHITE, shadow=False)
    rrect(ctx, -200, -650, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -615, 40, WHITE, shadow=False)
    ctx.restore()


# 3.27 "See, two crews build stadium bathrooms."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.45, 0.70, 0.40))
    # estadio al fondo
    ctx.move_to(60, 700); ctx.curve_to(300, 560, 780, 560, 1020, 700); ctx.line_to(1020, 900); ctx.line_to(60, 900); ctx.close_path()
    fill_ink(ctx, (0.80, 0.82, 0.88), 5)
    for k in range(4):
        ctx.move_to(150 + k * 260, 560); ctx.line_to(150 + k * 260, 470); stroke(ctx, INKC, 8)
        circle(ctx, 150 + k * 260, 460, 22); fill_ink(ctx, YELLOW, 3)
    restroom(ctx, 280, 1250, 0.8, KID, "KID'S CREW")
    restroom(ctx, 800, 1250, 0.8, RIV, "RIVAL CREW")
    ctx.restore()
    label(ctx, "STADIUM BATHROOMS", W / 2, 300, pop(lt, 4.45 - 3.27), rgb=YELLOW, size=56)


# 5.50 "His boss sees the gap. Kid, everybody can see their feet."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    room(ctx)
    stall(ctx, 660, 1300, w=380, h=800, gap=70, locked=True)
    if T > 7.9:
        feet(ctx, 660, 1300)
    worker(ctx, 190, 880, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.5 else "normal", look=1)
    if T > 6.5:
        thumb_circle(ctx, 660, 1268, 230, 70)
    ctx.restore()
    label(ctx, "BOSS", 190, 640, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, EVERYBODY CAN SEE THEIR FEET!", W / 2, 330, pop(lt, 6.82 - 5.50), size=40)


# 8.73 "But the kid keeps sawing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    room(ctx)
    n = 1 + int(clamp((T - 8.8) / 0.9) * 2)
    for k in range(n):
        stall(ctx, 170 + k * 240, 1300, w=200, h=600, gap=45)
    worker(ctx, 920, 860, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.21 "The other crew hangs perfect doors, all the way to the floor. Total privacy. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room(ctx)
    for k in range(3):
        stall(ctx, 200 + k * 300, 1300, w=260, h=820, gap=0, col=mix(STALL, RIV, 0.55))
    worker(ctx, 950, 1000, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="cap")
    if T > 13.79:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1200, 100, pop(lt, 13.8 - 10.21 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "TOTAL PRIVACY", W / 2, 420, pop(lt, 13.07 - 10.21), rgb=YELLOW, size=50)


# 14.92 "Then game day comes. Hour one, the floors get wet. Hour two, the mops can't get inside.
#        By halftime, a fan faints behind a locked door, and nobody even knows."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 16.27 else (1 if T < 17.68 else (2 if T < 19.77 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room(ctx)
    col = mix(STALL, RIV, 0.55)
    for k in range(3):
        stall(ctx, 200 + k * 300, 1300, w=260, h=820, gap=0, col=col, locked=(k == 1 and stage == 3))
    if stage >= 1:
        puddles(ctx, 1300, a=1.0)
    if stage == 2:
        mop(ctx, 470 + 30 * math.sin(T * 8), 1300, 0.8)
        text(ctx, "BONK!", 520, 1080, 60, YELLOW, a=pop(lt, 18.3 - 14.92))
    if stage == 3:
        text(ctx, "?", 500, 820, 160, WHITE, a=pop(lt, 22.6 - 14.92))
        worker(ctx, 930, 1000, 0.5, T, col=STAFF, k=4, mood="normal", hat_kind="cap", look=-1)
    ctx.restore()
    if stage == 3:
        label(ctx, "SOMEONE FAINTED IN HERE", W / 2, 1180, pop(lt, 21.03 - 14.92), rgb=RED, size=44)
    step = ("GAME DAY", "HOUR 1", "HOUR 2", "HALF")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S STALLS", step, col=RED)


# 23.70 "His boss checks the kid's bathroom. Clean floors. And when someone falls, the staff sees their feet right away."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    room(ctx)
    for k in range(3):
        stall(ctx, 200 + k * 300, 1300, w=260, h=760, gap=60, locked=(k == 1 and T > 25.9))
    if T > 25.9:
        feet(ctx, 500, 1300, lying=True)
        thumb_circle(ctx, 500, 1275, 170, 55)
    if T > 27.1:
        worker(ctx, 900 - 140 * ease(clamp((T - 27.1) / 0.8)), 960, 0.55, T, col=STAFF, k=4, mood="shock", hat_kind="cap", look=-1)
    if T < 25.9:
        for j in range(4):   # brillos de suelo limpio
            x = 150 + j * 250
            ph = (T * 2 + j * 0.3) % 1.0
            text(ctx, "✦", x, 1380, 50 + 20 * ph, WHITE, a=1 - ph, shadow=False)
    ctx.restore()
    label(ctx, "THE KID'S BATHROOM", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "CLEAN FLOORS", W / 2, 420, pop(lt, 25.14 - 23.70), rgb=OKG, size=52)
    if T > 27.4:
        label(ctx, "HELP SEES THEM", W / 2, 540, pop(lt, 27.41 - 23.70), rgb=YELLOW, size=50)


# 28.67 "You see, that gap lets cleaners mop under every door in one pass, and it lets air flow through."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    room(ctx, wall=(0.75, 0.80, 0.90))
    for k in range(4):
        stall(ctx, 140 + k * 265, 1300, w=230, h=700, gap=60)
    p = ease(clamp((T - 29.97) / 1.9))
    mop(ctx, -60 + 1150 * p, 1300, 0.7, tilt=0.4)
    ctx.rectangle(-300, 1310, (-60 + 1150 * p) + 300, 140); fill(ctx, WHITE, 0.25)
    if T > 32.75:
        air_in(ctx, 40, 1265, T, n=6, length=1000)
    ctx.restore()
    label(ctx, "ONE PASS", W / 2, 300, pop(lt, 31.64 - 28.67), rgb=YELLOW, size=60)
    if T > 32.75:
        label(ctx, "AIR FLOWS", W / 2, 420, pop(lt, 32.97 - 28.67), rgb=AIRC, size=52)


# 33.68 "And if someone is in trouble, help can see them and reach them fast."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.15)]), 600, 1150)
    room(ctx, wall=(0.75, 0.80, 0.90))
    stall(ctx, 560, 1300, w=380, h=820, gap=70, locked=True)
    feet(ctx, 560, 1300, lying=True)
    k = ease(clamp((T - 35.0) / 0.9))
    worker(ctx, 960 - 180 * k, 960, 0.6, T, col=STAFF, k=4, mood="shock", hat_kind="cap", look=-1)
    if T > 35.3:
        arrow(ctx, 860, 1180, 660, 1270, pop(lt, 35.37 - 33.68), rgb=OKG, w=14)
    ctx.restore()
    label(ctx, "SEE THEM", W / 2, 320, pop(lt, 35.37 - 33.68), rgb=YELLOW, size=60)
    if T > 35.9:
        label(ctx, "REACH THEM FAST", W / 2, 450, pop(lt, 35.96 - 33.68), rgb=OKG, size=52)


# 36.94 "In other words, the gap wasn't a mistake. It was a window for help."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 1100)
    room(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    stall(ctx, W / 2, 1300, w=520, h=950, gap=75)
    if T > 39.7:
        air_in(ctx, 200, 1262, T, n=6, length=620)
    ctx.restore()
    if T < 39.6:
        stamp(ctx, "MISTAKE?", W / 2, 330, (T - 38.71) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A WINDOW FOR HELP", W / 2, 330, (T - 39.80) / 0.25, col=OKG, size=76)


# 40.56 "That's why bathroom stall doors don't touch the floor."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    room(ctx)
    for k in range(3):
        stall(ctx, 200 + k * 300, 1300, w=260, h=780, gap=60)
    if T > 41.9:
        thumb_circle(ctx, W / 2, 1270, 470, 70)
    ctx.restore()
    label(ctx, "EVERY PUBLIC BATHROOM", W / 2, 300, pop(lt, 40.93 - 40.56), rgb=YELLOW, size=52)


# 42.79 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.27, e2), (5.50, e3), (8.73, e4), (10.21, e5), (14.92, e6), (23.70, e7), (28.67, e8),
           (33.68, e9), (36.94, e10), (40.56, e11), (42.79, e12)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.2, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.2, "whoosh"),
       (4.45, "pop"), (6.5, "tick"), (6.82, "drum"), (9.0, "squish"), (9.5, "squish"), (10.15, "whoosh"), (13.07, "pop"),
       (13.8, "pop"), (14.9, "whoosh"), (16.27, "squish"), (18.3, "thud"), (21.03, "drum"), (23.65, "whoosh"),
       (25.14, "ding"), (25.9, "thud"), (27.41, "rise"), (28.6, "whoosh"), (29.97, "squish"), (32.75, "rise"),
       (33.65, "whoosh"), (35.37, "ding"), (36.9, "thud"), (38.71, "thud"), (39.80, "thud"), (40.5, "whoosh"),
       (41.9, "pop"), (42.75, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    room(ctx, floor_y=1500)
    stall(ctx, W / 2, 1500, w=580, h=1050, gap=90, locked=True)
    feet(ctx, W / 2, 1500)
    thumb_circle(ctx, W / 2, 1455, 340, 95)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THIS", ("GAP?", WHITE)], y=260, size=175)
