"""v66 (EN) formato «historia»: por qué el extremo del tubo de pasta de dientes tiene un cuadradito de color
(marca de registro / eye mark: el sensor de luz de la máquina llenadora-selladora la busca para saber dónde doblar,
cortar y sellar; el color NO indica los ingredientes — bulo; como el código de barras que lee la caja)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.65, 35.51)   # "You see" -> "...a cashier scans."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TUBEC = (0.96, 0.97, 0.99)
STRIPE = (0.15, 0.70, 0.75)
TILE = (0.70, 0.90, 0.88)
MARK = (0.10, 0.10, 0.14)
PASTE = (0.55, 0.92, 0.85)
BELT = (0.30, 0.30, 0.36)


def bath_bg(ctx, wall=TILE, floor_y=1320):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(0, floor_y, 130):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 130):
        ctx.move_to(x, 0); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.92, 0.92, 0.95), 5)


def factory_bg(ctx, floor_y=1250):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, (0.80, 0.84, 0.90))
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, 0, 30, floor_y); fill(ctx, (0.70, 0.74, 0.82))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.57, 0.62), 5)


def tube(ctx, x, y, s, rot=0.0, mark=MARK, crooked=0.0, leak=0.0, flip=False, body=TUBEC):
    """Tubo de pasta tumbado: tapón a la izquierda, extremo sellado (ondulado) a la derecha.
    mark = color del cuadradito (None = sin marca). crooked = giro del sellado. leak 0..1 = pasta saliendo."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 175, 330, 22, 0.25)
    rrect(ctx, -390, -55, 95, 110, 18); fill_ink(ctx, (0.95, 0.40, 0.35), 4)          # tapón
    ctx.move_to(-300, -75); ctx.line_to(250, -150); ctx.line_to(250, 150); ctx.line_to(-300, 75); ctx.close_path()
    fill_ink(ctx, body, 5)
    ctx.move_to(-300, -22); ctx.line_to(250, -45); ctx.line_to(250, 45); ctx.line_to(-300, 22); ctx.close_path()
    fill(ctx, STRIPE)
    ctx.save(); ctx.translate(-20, 0)
    if flip:
        ctx.rotate(math.pi)
    text(ctx, "MINTY", 0, 0, 62, WHITE, shadow=False)
    ctx.restore()
    # extremo sellado
    ctx.save(); ctx.translate(250, 0); ctx.rotate(crooked)
    ctx.rectangle(0, -160, 75, 320); fill_ink(ctx, mix(body, INKC, 0.08), 5)
    for k in range(9):
        ctx.move_to(10, -140 + k * 35); ctx.line_to(65, -140 + k * 35); stroke(ctx, mix(body, INKC, 0.35), 3)
    ctx.restore()
    if mark is not None:
        ctx.rectangle(168, -136, 72, 72); fill_ink(ctx, mark, 3)
    if leak > 0:
        ctx.save(); ctx.translate(300, 60)
        ctx.move_to(0, 0); ctx.curve_to(40, 30, 30, 90 * leak + 30, 10, 140 * leak + 40)
        ctx.curve_to(-20, 140 * leak + 40, -30, 60, 0, 0); fill_ink(ctx, PASTE, 4)
        ctx.restore()
    ctx.restore()


def brush(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -12, -260, 24, 200, 10); fill_ink(ctx, WOOD, 3)
    rrect(ctx, -32, -70, 64, 40, 6); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
    ctx.move_to(-32, -30); ctx.line_to(32, -30); ctx.line_to(22, 30); ctx.line_to(-22, 30); ctx.close_path(); fill_ink(ctx, MARK, 3)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    ctx.rectangle(120, -760, 70, 220); fill_ink(ctx, (0.70, 0.68, 0.66), 4)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pinta el cuadrado negro en un tubo gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    worker(ctx, 940, 520, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8, hat_kind="none")
    tube(ctx, 530, 1060, 1.35, mark=MARK)
    ph = math.sin(T * 9.0)
    bx, by = 530 + 1.35 * 204 + 22 * ph, 1060 - 1.35 * 100 + 10 * ph
    brush(ctx, bx, by, 1.15, rot=0.45 + 0.10 * ph)
    for j in range(4):   # gotitas de pintura
        q = (T * 2.2 + j / 4) % 1.0
        circle(ctx, bx - 30 + 25 * j, by + 40 + 120 * q, 9); fill(ctx, MARK, 1 - q)
    ctx.restore()


# 0.03 "This guy painted a black square on every toothpaste tube on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con cuadrado, sellado recto ✓ / sin cuadrado, torcido y goteando ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        bath_bg(ctx)
        tube(ctx, 430, 640, 0.95, mark=MARK)
        tube(ctx, 430, 1080, 0.95, mark=None, crooked=0.32, leak=clamp((T - 2.0) / 1.2), flip=True)
        ctx.restore()
        check(ctx, 905, 640, 1.6, pop(lt, 1.85), ok=True)
        check(ctx, 905, 1080, 1.6, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY IS THIS", ("SQUARE HERE?", WHITE)], T, t_fin=2.8, size=88)


# 3.91 "See, two factories are racing to sell the best toothpaste."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S FACTORY")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL FACTORY")
    ctx.restore()
    label(ctx, "BEST TOOTHPASTE", W / 2, 300, pop(lt, 5.95 - 3.91), rgb=YELLOW, size=56)


# 6.79 "His boss sees the square. Kid, that's ugly."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    tube(ctx, 600, 1050, 0.95, mark=MARK)
    worker(ctx, 190, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 7.78 else "normal", look=1)
    if T > 7.78:
        thumb_circle(ctx, 600 + 0.95 * 209, 1050 - 0.95 * 99, 110, 100)
    ctx.restore()
    label(ctx, "BOSS", 190, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THAT'S UGLY!", W / 2, 330, pop(lt, 8.18 - 6.79), size=52)


# 9.31 "But the kid keeps painting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        done = T > 9.45 + 0.4 * k
        tube(ctx, 380, 620 + k * 260, 0.62, mark=MARK if done else None)
    worker(ctx, 900, 780, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.60 "The other factory makes clean, perfect white tubes. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    for k in range(3):
        tube(ctx, 420, 560 + k * 250, 0.6, mark=None)
    worker(ctx, 910, 760, 0.7, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.30:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 13.35 - 10.60 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL FACTORY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "CLEAN & WHITE", W / 2, 420, pop(lt, 12.60 - 10.60), rgb=YELLOW, size=48)


def belt(ctx, y, T, speed=120):
    ctx.rectangle(-300, y, W + 600, 70); fill_ink(ctx, BELT, 5)
    off = (T * speed) % 90
    for k in range(-3, 16):
        ctx.move_to(k * 90 + off, y + 8); ctx.line_to(k * 90 + off - 30, y + 62); stroke(ctx, (0.45, 0.45, 0.52), 4)
    for k in range(0, 14):
        circle(ctx, k * 90 + 20, y + 95, 22); fill_ink(ctx, (0.40, 0.40, 0.46), 3)


# 14.49 "Then the machines start running. Tube one, a little crooked. Tube one hundred, the logo is sealed
#        upside down. By lunch, half their tubes are leaking all over the line."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 15.86 else (1 if T < 17.36 else (2 if T < 19.76 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx)
    belt(ctx, 1150, T)
    if stage <= 2:
        cr = (0.0, 0.18, 0.18, 0.0)[stage]
        tube(ctx, 470, 960, 1.0, mark=None, crooked=cr, flip=(stage == 2))
        if stage == 1:
            thumb_circle(ctx, 470 + 290, 960, 90, 190)
        if stage == 2:
            thumb_circle(ctx, 450, 960, 230, 110)
    else:
        for k in range(3):
            tube(ctx, 230 + k * 330, 1000 + (k % 2) * 30, 0.42, mark=None, crooked=0.3 * (1 - 2 * (k % 2)),
                 leak=clamp((T - 19.9 - 0.3 * k) / 1.0), flip=(k == 1))
        for j in range(6):
            ellipse(ctx, 120 + j * 170, 1150, 60, 16); fill(ctx, PASTE, clamp((T - 20.5) / 1.0))
    ctx.restore()
    step = ("START", "TUBE 1", "TUBE 100", "LUNCH")[stage]
    cal(ctx, W / 2, 360, 0.7, "RIVAL'S LINE", step, col=RED)
    if stage == 1:
        label(ctx, "CROOKED", W / 2, 620, pop(lt, 16.93 - 14.49), rgb=RED, size=52)
    if stage == 2:
        label(ctx, "UPSIDE DOWN", W / 2, 620, pop(lt, 18.99 - 14.49), rgb=RED, size=52)
    if stage == 3:
        label(ctx, "LEAKING", W / 2, 620, pop(lt, 21.28 - 14.49), rgb=RED, size=56)


# 22.56 "His boss checks the kid's tubes. Every seal, perfectly straight."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    belt(ctx, 1150, T, speed=60)
    for k in range(3):
        tube(ctx, 230 + k * 320, 1050, 0.40, mark=MARK)
    worker(ctx, 540, 560, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 24.0 else "normal")
    ctx.restore()
    label(ctx, "THE KID'S LINE", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "STRAIGHT", W / 2, 1250, pop(lt, 24.99 - 22.56), rgb=OKG, size=60)


# 25.65 "You see, the sealing machine has a tiny light sensor. It looks for that dark square to know exactly
#        where to fold, cut and seal."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    factory_bg(ctx)
    belt(ctx, 1150, T, speed=0)
    ctx.restore()
    # el tubo avanza hasta que la marca queda debajo del haz
    found = 28.95
    tx = 470 - 260 * (1 - ease(clamp((T - 26.2) / (found - 26.2))))
    tube(ctx, tx, 1000, 1.0, mark=MARK)
    sx = 470 + 209
    rrect(ctx, sx - 70, 420, 140, 110, 20); fill_ink(ctx, (0.25, 0.27, 0.33), 5)
    circle(ctx, sx, 500, 28); fill(ctx, RED if T < found else OKG)
    a = pop(lt, 27.28 - 25.65)
    ctx.move_to(sx - 10, 528); ctx.line_to(sx - 40, 880); ctx.line_to(sx + 40, 880); ctx.line_to(sx + 10, 528); ctx.close_path()
    fill(ctx, (1.0, 0.25, 0.25) if T < found else (0.4, 1.0, 0.5), 0.45 * a)
    label(ctx, "LIGHT SENSOR", W / 2, 330, a, rgb=YELLOW, size=52)
    if T > found:
        label(ctx, "FOUND IT", sx - 140, 640, pop(lt, found - 25.65), rgb=OKG, size=46)
    # mordazas que doblan, cortan y sellan
    if T > 30.5:
        close = ease(clamp((T - 30.5) / 0.4))
        ex = tx + 250 + 37
        rrect(ctx, ex - 70, 760 + 60 * close, 140, 70, 10); fill_ink(ctx, (0.70, 0.72, 0.78), 4)
        rrect(ctx, ex - 70, 1170 - 60 * close, 140, 70, 10); fill_ink(ctx, (0.70, 0.72, 0.78), 4)
    for i, (t, w) in enumerate(((30.58, "FOLD"), (31.03, "CUT"), (31.48, "SEAL"))):
        label(ctx, w, 230 + i * 310, 1280, pop(lt, t - 25.65), rgb=WHITE, size=54)


# 31.76 "And no, the color doesn't tell you what's inside."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 950)
    bath_bg(ctx, wall=(0.70, 0.76, 0.88))
    ctx.restore()
    cols = [(0.20, 0.70, 0.30), (0.20, 0.40, 0.90), (0.90, 0.20, 0.20), MARK]
    for k, c in enumerate(cols):
        x = 170 + k * 250
        ctx.rectangle(x - 80, 780, 160, 360); fill_ink(ctx, TUBEC, 5)
        for j in range(7):
            ctx.move_to(x - 70, 800 + j * 45); ctx.line_to(x + 70, 800 + j * 45); stroke(ctx, mix(TUBEC, INKC, 0.3), 3)
        ctx.rectangle(x - 45, 1040, 90, 80); fill_ink(ctx, c, 3)
    label(ctx, "COLOR = INGREDIENTS?", W / 2, 400, pop(lt, 32.46 - 31.76), rgb=YELLOW, size=54)
    check(ctx, W / 2, 620, 1.7, pop(lt, 32.67 - 31.76), ok=False)
    label(ctx, "MYTH", W / 2, 1260, pop(lt, 33.27 - 31.76), rgb=RED, size=60)


# 33.92 "Like the barcode a cashier scans."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bath_bg(ctx, wall=(0.70, 0.76, 0.88), floor_y=1150)
    ctx.restore()
    rrect(ctx, 300, 620, 480, 360, 20); fill_ink(ctx, (0.98, 0.95, 0.80), 5)
    for k in range(22):
        w = 6 + (k * 7 % 3) * 6
        ctx.rectangle(350 + k * 18, 700, w, 200); fill(ctx, MARK)
    rrect(ctx, 400, 1150, 280, 160, 24); fill_ink(ctx, (0.25, 0.27, 0.33), 5)
    sweep = math.sin(T * 6) * 180
    ctx.move_to(540, 1150); ctx.line_to(540 + sweep - 8, 800); ctx.line_to(540 + sweep + 8, 800); ctx.close_path()
    fill(ctx, (1.0, 0.15, 0.15), 0.6)
    label(ctx, "BARCODE", W / 2, 380, pop(lt, 34.31 - 33.92), rgb=YELLOW, size=56)
    if T > 35.05:
        text(ctx, "BEEP!", 820, 560, 70, OKG)


# 35.51 "In other words, the square wasn't decoration. It was a target."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    tube(ctx, 380, 1000, 1.35, mark=MARK)
    if T > 38.13:
        mx, my = 380 + 1.35 * 204, 1000 - 1.35 * 100
        g = ease(clamp((T - 38.13) / 0.3))
        for r, c in ((150, RED), (110, WHITE), (70, RED)):
            circle(ctx, mx, my, r * g); stroke(ctx, c, 14)
    ctx.restore()
    if T < 38.13:
        stamp(ctx, "DECORATION?", W / 2, 330, (T - 37.07) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "A TARGET", W / 2, 330, (T - 38.20) / 0.25, col=OKG, size=110)


# 38.70 "That's why the end of your toothpaste has a little colored square."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    bath_bg(ctx)
    rrect(ctx, 80, 1180, 920, 60, 14); fill_ink(ctx, (0.95, 0.95, 0.97), 5)   # estante
    icon(ctx, "🪥", 850, 1000, 230, 1.0)
    tube(ctx, 430, 1060, 0.95, mark=(0.20, 0.40, 0.90))
    if T > 40.80:
        thumb_circle(ctx, 430 + 0.95 * 209, 1060 - 0.95 * 99, 100, 90)
    ctx.restore()
    label(ctx, "YOUR TOOTHPASTE", W / 2, 300, pop(lt, 39.49 - 38.70), rgb=YELLOW, size=54)


# 41.27 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.91, e2), (6.79, e3), (9.31, e4), (10.60, e5), (14.49, e6), (22.56, e7), (25.65, e8),
           (31.76, e9), (33.92, e10), (35.51, e11), (38.70, e12), (41.27, e13)]

SFX = [(0.2, "squish"), (0.75, "squish"), (1.3, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"),
       (3.85, "whoosh"), (5.95, "pop"), (7.78, "tick"), (8.18, "drum"), (9.45, "squish"), (9.85, "squish"),
       (10.25, "squish"), (10.55, "whoosh"), (12.60, "pop"), (13.35, "pop"), (14.45, "whoosh"), (15.86, "tick"),
       (17.36, "thud"), (19.76, "squish"), (20.5, "squish"), (22.5, "whoosh"), (24.99, "ding"), (25.6, "whoosh"),
       (27.28, "rise"), (28.95, "ding"), (30.58, "thud"), (31.03, "crack"), (31.48, "thud"), (31.7, "whoosh"),
       (32.67, "thud"), (33.9, "whoosh"), (35.05, "ding"), (37.07, "thud"), (38.20, "thud"), (38.65, "whoosh"),
       (40.80, "pop"), (41.2, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1500)
    tube(ctx, 380, 1120, 1.55, mark=MARK)
    thumb_circle(ctx, 380 + 1.55 * 209, 1120 - 1.55 * 99, 150, 140)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THIS", ("SQUARE?", WHITE)], y=260, size=175)
