"""v56 (EN) formato «historia»: por qué la puerta del baño no toca el suelo
(el extractor saca el aire húmedo, pero el aire no puede salir de un cuarto si no entra aire nuevo;
la rendija de abajo de la puerta deja entrar ese aire de reposición; como un brik de zumo que se arruga si no entra aire)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.08, 36.96)   # "You see" -> "...can get inside."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
DOORC = (0.78, 0.55, 0.35)
TILE = (0.82, 0.90, 0.92)
FLOORC = (0.62, 0.62, 0.68)
AIRC = (0.55, 0.85, 1.0)
STEAM = (0.95, 0.96, 1.0)
MOLD = (0.30, 0.45, 0.25)
SAWC = (0.80, 0.82, 0.88)


def room(ctx, wall=TILE, floor_y=1300, tiles=True):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    if tiles:
        for y in range(0, floor_y, 120):
            ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.15), 3)
        for x in range(-240, W + 300, 120):
            ctx.move_to(x, 0); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.15), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, FLOORC, 5)


def door(ctx, x, floor_y, w=360, h=760, gap=0.0, col=DOORC, frame=True):
    """Puerta vista de frente. gap = rendija en px entre la puerta y el suelo."""
    if frame:
        ctx.rectangle(x - w / 2 - 26, floor_y - h - 26, w + 52, h + 26); fill_ink(ctx, mix(col, WHITE, 0.4), 5)
        ctx.rectangle(x - w / 2, floor_y - h, w, h); fill(ctx, (0.15, 0.13, 0.16))
    ctx.rectangle(x - w / 2, floor_y - h, w, h - gap); fill_ink(ctx, col, 5)
    for yy in (0.12, 0.55):
        rrect(ctx, x - w / 2 + 40, floor_y - h + h * yy, w - 80, h * 0.33, 10); stroke(ctx, mix(col, INKC, 0.35), 4)
    circle(ctx, x + w / 2 - 50, floor_y - h * 0.48, 18); fill_ink(ctx, GOLD, 3)


def saw(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-260, -30); ctx.line_to(120, -45); ctx.line_to(120, 30); ctx.line_to(-260, 15); ctx.close_path(); fill_ink(ctx, SAWC, 4)
    for i in range(14):
        xx = -255 + i * 27
        ctx.move_to(xx, 15 + i * 1.0); ctx.line_to(xx + 13, 32 + i * 1.0); ctx.line_to(xx + 26, 16 + i * 1.0); fill(ctx, mix(SAWC, INKC, 0.3))
    rrect(ctx, 110, -70, 120, 110, 30); fill_ink(ctx, (0.85, 0.30, 0.20), 4)
    rrect(ctx, 140, -40, 60, 50, 20); fill(ctx, (0.15, 0.13, 0.16))
    ctx.restore()


def mirror(ctx, x, y, w, h, fog=0.0):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 20); fill_ink(ctx, (0.75, 0.88, 1.0), 6)
    ctx.move_to(x - w / 2 + 40, y - h / 2 + 70); ctx.line_to(x - w / 2 + 110, y - h / 2 + 20); stroke(ctx, WHITE, 8)
    if fog > 0:
        rrect(ctx, x - w / 2, y - h / 2, w, h, 20); fill(ctx, (0.95, 0.96, 0.98), 0.9 * fog)


def fan(ctx, x, y, s, T, on=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, -60, 180, 120, 14); fill_ink(ctx, (0.92, 0.92, 0.95), 4)
    ctx.save(); ctx.rotate(T * 9 if on else 0)
    for k in range(4):
        ctx.save(); ctx.rotate(k * math.pi / 2); ellipse(ctx, 0, -28, 14, 26); fill(ctx, (0.55, 0.58, 0.65)); ctx.restore()
    ctx.restore()
    for k in range(5):
        ctx.move_to(-80, -50 + k * 25); ctx.line_to(80, -50 + k * 25); stroke(ctx, mix(WHITE, INKC, 0.25), 3)
    ctx.restore()


def steam_puffs(ctx, T, a=1.0, n=8, y0=1100, spread=900):
    for j in range(n):
        ph = (T * 0.4 + j / n) % 1.0
        x = 90 + (spread * (j * 0.37 % 1.0))
        circle(ctx, x + 30 * math.sin(T + j), y0 - 700 * ph, 50 + 70 * ph); fill(ctx, STEAM, a * 0.55 * (1 - ph))


def mold(ctx, a, seed=1):
    for j in range(22):
        x = 60 + (j * 173 + seed * 51) % 960; y = 260 + (j * 97 + seed * 37) % 900
        circle(ctx, x, y, 18 + (j % 4) * 10); fill(ctx, MOLD, 0.75 * a)
        circle(ctx, x + 18, y + 12, 10 + (j % 3) * 6); fill(ctx, mix(MOLD, INKC, 0.3), 0.75 * a)


def air_in(ctx, x0, y, T, a=1.0, n=5, length=300):
    """Flechitas de aire entrando por debajo de la puerta (de izquierda a derecha)."""
    for k in range(n):
        ph = (T * 0.9 + k / n) % 1.0
        xx = x0 + length * ph
        ctx.move_to(xx - 80, y); ctx.curve_to(xx - 50, y - 18, xx - 20, y + 18, xx + 10, y); stroke(ctx, AIRC, 14 * a)
        ctx.move_to(xx + 5, y - 22); ctx.line_to(xx + 35, y); ctx.line_to(xx + 5, y + 22); stroke(ctx, AIRC, 13 * a)


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210, -700, 420, 700); fill_ink(ctx, (0.92, 0.88, 0.80), 5)
    for r in range(5):
        for c in range(3):
            rrect(ctx, -170 + c * 120, -660 + r * 120, 90, 80, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -60, -110, 120, 110, 8); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -790, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -755, 38, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico sierra la parte de abajo de una puerta (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    room(ctx, wall=(0.93, 0.88, 0.80), tiles=False)
    door(ctx, 430, 1300, w=500, h=1000, gap=40, frame=False)
    ctx.rectangle(180, 1260, 500, 40); fill(ctx, (0.15, 0.13, 0.16))
    ph = 1 - abs((T * 2.0) % 2 - 1)
    for j in range(6):   # serrín
        q = (T * 2.5 + j / 6) % 1.0
        circle(ctx, 300 + 300 * ph - 60 + 40 * math.sin(j * 2.1), 1260 + 60 * q, 8); fill(ctx, (0.95, 0.80, 0.55), 1 - q)
    saw(ctx, 330 + 280 * ph, 1240, 1.45, rot=0.0)
    worker(ctx, 860, 860, 1.05, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    ctx.move_to(790, 1010); ctx.line_to(330 + 280 * ph + 250, 1200); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy sawed the bottom off his brand-new doors on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con rendija entra aire ✓ / sin rendija, vapor atrapado ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        room(ctx, wall=(0.93, 0.88, 0.80), tiles=False)
        door(ctx, 270, 1300, w=330, h=720, gap=45)
        air_in(ctx, 90, 1280, T, n=4, length=320)
        door(ctx, 810, 1300, w=330, h=720, gap=0)
        for j in range(5):
            ph = (T * 0.5 + j / 5) % 1.0
            circle(ctx, 700 + 50 * j, 1100 - 500 * ph, 40 + 40 * ph); fill(ctx, STEAM, 0.6 * (1 - ph))
        ctx.restore()
        check(ctx, 270, 440, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 810, 440, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DON'T BATHROOM", ("DOORS TOUCH THE FLOOR?", WHITE)], T, t_fin=2.8, size=84)


# 3.57 "See, two builders are racing to finish the same apartment building."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S CREW")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL CREW")
    ctx.restore()
    label(ctx, "SAME BUILDING", W / 2, 300, pop(lt, 5.93 - 3.57), rgb=YELLOW, size=56)


# 6.73 "His boss sees the gap. Kid, that door doesn't even fit."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    room(ctx, wall=(0.93, 0.88, 0.80), tiles=False)
    door(ctx, 660, 1300, w=380, h=800, gap=45)
    worker(ctx, 190, 880, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.55 else "normal", look=1)
    if T > 7.55:
        thumb_circle(ctx, 660, 1275, 230, 70)
    ctx.restore()
    label(ctx, "BOSS", 190, 640, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THAT DOOR DOESN'T EVEN FIT!", W / 2, 330, pop(lt, 8.04 - 6.73), size=42)


# 9.78 "But the kid keeps sawing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    room(ctx, wall=(0.93, 0.88, 0.80), tiles=False)
    n = 1 + int(clamp((T - 9.85) / 1.0) * 2)
    for k in range(n):
        door(ctx, 180 + k * 250, 1300, w=200, h=560, gap=30, frame=False)
    worker(ctx, 920, 860, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.20 "The other builder hangs perfect doors that touch the floor. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room(ctx, wall=(0.93, 0.88, 0.80), tiles=False)
    door(ctx, W / 2, 1300, w=400, h=820, gap=0)
    worker(ctx, 930, 720, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.96:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1220, 100, pop(lt, 14.0 - 11.20 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "TOUCHES THE FLOOR", W / 2, 420, pop(lt, 13.40 - 11.20), rgb=YELLOW, size=48)


# 15.34 "Then people move in. Day one, the bathroom gets a little steamy. Day ten, the mirrors never clear.
#        By winter, mold is crawling up every wall."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 16.36 else (1 if T < 18.48 else (2 if T < 20.58 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room(ctx)
    mirror(ctx, 330, 760, 360, 440, fog=(0.0, 0.3, 1.0, 1.0)[stage])
    door(ctx, 800, 1300, w=300, h=720, gap=0)
    if stage == 3:
        mold(ctx, ease(clamp((T - 20.6) / 0.8)))
    if stage >= 1:
        steam_puffs(ctx, T, a=(0, 0.6, 0.9, 1.0)[stage])
    ctx.restore()
    if stage == 3:
        label(ctx, "MOLD", 330, 1180, pop(lt, 21.32 - 15.34), rgb=RED, size=54)
    step = ("MOVE IN", "DAY 1", "DAY 10", "WINTER")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S BATH", step, col=RED)


# 23.15 "His boss checks the kid's building. Dry walls. Fresh air."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    room(ctx)
    mirror(ctx, 560, 720, 340, 420)
    door(ctx, 870, 1300, w=280, h=700, gap=40)
    air_in(ctx, 780, 1280, T, n=3, length=200)
    worker(ctx, 170, 880, 0.9, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24.6 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S BATHROOM", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "DRY", 560, 1050, pop(lt, 24.64 - 23.15), rgb=OKG, size=56)
    label(ctx, "FRESH AIR", 560, 430, pop(lt, 25.57 - 23.15), rgb=OKG, size=52)


# 26.08 "You see, a bathroom fan pulls wet air out. But air can't leave a room if no new air can get in."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    room(ctx, wall=(0.70, 0.76, 0.88), tiles=False)
    ctx.restore()
    fan(ctx, 540, 360, 1.4, T, on=True)
    blocked = T > 28.54
    door(ctx, 880, 1300, w=260, h=680, gap=0)
    a = pop(lt, 27.29 - 26.08)
    for k in range(4):   # aire húmedo subiendo hacia el extractor
        ph = (T * (0.9 if not blocked else 0.25) + k / 4) % 1.0
        x = 380 + 110 * k
        arrow(ctx, x, 1150 - 600 * ph, x + (540 - x) * 0.3, 1000 - 600 * ph, a * (1 - 0.6 * ph), rgb=AIRC, w=18)
    label(ctx, "FAN PULLS AIR OUT", W / 2, 560, a, rgb=WHITE, size=46)
    if blocked:
        check(ctx, 880, 1000, 1.4, pop(lt, 29.6 - 26.08), ok=False)
        label(ctx, "NO AIR IN", 880, 560 + 150, pop(lt, 30.23 - 26.08), rgb=RED, size=46)


# 31.35 "The gap under the door is where that fresh air sneaks in."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.15)]), 700, 1150)
    room(ctx, wall=(0.70, 0.76, 0.88), tiles=False)
    door(ctx, 700, 1300, w=420, h=860, gap=50)
    air_in(ctx, 420, 1275, T, n=6, length=520)
    ctx.restore()
    label(ctx, "THE GAP", W / 2, 320, pop(lt, 31.51 - 31.35), rgb=YELLOW, size=60)
    label(ctx, "FRESH AIR IN", W / 2, 470, pop(lt, 32.97 - 31.35), rgb=AIRC, size=52)


# 34.12 "Like a juice box that crumples when no air can get inside."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    c = ease(clamp((T - 35.1) / 1.2))
    x, y = W / 2, 1000
    w = 300 * (1 - 0.35 * c)
    ctx.move_to(x - w / 2, y - 260); ctx.line_to(x + w / 2, y - 260)
    ctx.curve_to(x + w / 2 - 60 * c, y - 100, x + w / 2 - 70 * c, y + 100, x + w / 2, y + 260)
    ctx.line_to(x - w / 2, y + 260)
    ctx.curve_to(x - w / 2 + 70 * c, y + 100, x - w / 2 + 60 * c, y - 100, x - w / 2, y - 260); ctx.close_path()
    fill_ink(ctx, (1.0, 0.62, 0.15), 6)
    text(ctx, "JUICE", x, y, 60, WHITE, shadow=False)
    ctx.move_to(x + 40, y - 260); ctx.line_to(x + 90, y - 470); stroke(ctx, INKC, 18); ctx.move_to(x + 40, y - 260); ctx.line_to(x + 90, y - 470); stroke(ctx, (0.95, 0.35, 0.45), 12)
    label(ctx, "NO AIR IN", W / 2, 320, pop(lt, 35.78 - 34.12), rgb=RED, size=56)
    if T > 35.6:
        text(ctx, "CRUNCH!", 830, 620, 64, YELLOW)


# 36.96 "In other words, the gap wasn't a mistake. It was a door for air."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 1100)
    room(ctx, wall=(0.93, 0.88, 0.80), tiles=False)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    door(ctx, W / 2, 1300, w=520, h=950, gap=55)
    if T > 39.6:
        air_in(ctx, 200, 1272, T, n=6, length=620)
    ctx.restore()
    if T < 39.7:
        stamp(ctx, "MISTAKE?", W / 2, 330, (T - 38.79) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A DOOR FOR AIR", W / 2, 330, (T - 40.10) / 0.25, col=OKG, size=90)


# 40.97 "That's why your bathroom door doesn't touch the floor."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    room(ctx)
    door(ctx, W / 2, 1300, w=420, h=860, gap=45)
    rrect(ctx, W / 2 - 70, 520, 140, 90, 12); fill_ink(ctx, (0.35, 0.60, 1.0), 4); text(ctx, "WC", W / 2, 565, 50, WHITE, shadow=False)
    if T > 42.6:
        thumb_circle(ctx, W / 2, 1278, 250, 70)
    ctx.restore()
    label(ctx, "YOUR BATHROOM", W / 2, 300, pop(lt, 41.53 - 40.97), rgb=YELLOW, size=54)


# 43.45 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.57, e2), (6.73, e3), (9.78, e4), (11.20, e5), (15.34, e6), (23.15, e7), (26.08, e8),
           (31.35, e9), (34.12, e10), (36.96, e11), (40.97, e12), (43.45, e13)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.2, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.5, "whoosh"),
       (5.93, "pop"), (7.55, "tick"), (8.04, "drum"), (10.1, "squish"), (10.6, "squish"), (11.15, "whoosh"), (13.40, "pop"),
       (14.0, "pop"), (15.3, "whoosh"), (16.36, "rise"), (18.48, "squish"), (20.58, "crack"), (23.1, "whoosh"),
       (24.64, "ding"), (25.57, "ding"), (26.0, "whoosh"), (27.29, "rise"), (29.6, "thud"), (31.3, "whoosh"),
       (32.97, "pop"), (34.1, "whoosh"), (35.6, "crack"), (36.9, "thud"), (38.79, "thud"), (40.10, "thud"),
       (40.9, "whoosh"), (42.6, "pop"), (43.4, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    room(ctx, floor_y=1500)
    door(ctx, W / 2, 1500, w=560, h=1050, gap=70)
    thumb_circle(ctx, W / 2, 1465, 320, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THIS", ("GAP?", WHITE)], y=260, size=175)
