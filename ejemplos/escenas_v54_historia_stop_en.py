"""v54 (EN) formato «historia»: por qué las señales de STOP tienen ocho lados
(ninguna otra señal de tráfico es octogonal, así que se reconoce solo por la forma: tapada de nieve o vista por detrás)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.33, 36.75)   # "You see" -> "how they walk."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
SRED = (0.85, 0.12, 0.14)
SNOW = (0.96, 0.97, 1.0)
POLE = (0.62, 0.64, 0.70)
BACKC = (0.58, 0.60, 0.65)


def shape_path(ctx, kind, r):
    if kind == "oct":
        for i in range(8):
            a = math.pi / 8 + i * math.pi / 4
            (ctx.move_to if i == 0 else ctx.line_to)(r * math.cos(a), r * math.sin(a))
        ctx.close_path()
    elif kind == "sq":
        ctx.rectangle(-r * 0.92, -r * 0.92, r * 1.84, r * 1.84)
    elif kind == "tri":
        ctx.move_to(-r, -r * 0.8); ctx.line_to(r, -r * 0.8); ctx.line_to(0, r * 0.95); ctx.close_path()
    elif kind == "dia":
        ctx.move_to(0, -r); ctx.line_to(r, 0); ctx.line_to(0, r); ctx.line_to(-r, 0); ctx.close_path()
    elif kind == "circ":
        circle(ctx, 0, 0, r * 0.9)
    elif kind == "rect":
        ctx.rectangle(-r * 0.7, -r, r * 1.4, r * 2)


def sign(ctx, x, y, r, kind="oct", snow=0.0, back=False, pole=True, cut=0.0, txt="STOP", col=SRED, one=False):
    """Señal en (x, y) = centro de la placa. snow 0..1 = nieve tapando la cara. back = vista por detrás.
    cut 0..1 (solo kind='sq'): esquinas recortándose (transición cuadrado -> octógono)."""
    if pole:
        ctx.rectangle(x - 12, y, 24, r * 3.2); fill_ink(ctx, POLE, 4)
    ctx.save(); ctx.translate(x, y)
    if kind == "sq" and cut > 0:
        k = r * 0.92
        c = k * 0.59 * cut
        pts = [(-k + c, -k), (k - c, -k), (k, -k + c), (k, k - c), (k - c, k), (-k + c, k), (-k, k - c), (-k, -k + c)]
        if one:   # solo la esquina de arriba a la derecha recortada
            pts = [(-k, -k), (k - c, -k), (k, -k + c), (k, k), (-k, k)]
        for i, (px, py) in enumerate(pts):
            (ctx.move_to if i == 0 else ctx.line_to)(px, py)
        ctx.close_path()
    else:
        shape_path(ctx, kind, r)
    if back:
        fill_ink(ctx, BACKC, 6)
        circle(ctx, 0, -r * 0.45, 8); fill(ctx, INKC); circle(ctx, 0, r * 0.45, 8); fill(ctx, INKC)
    else:
        fill_ink(ctx, col, 6)
        if txt:
            text(ctx, txt, 0, 6, int(r * 0.52), WHITE, shadow=False)
    if snow > 0:
        ctx.save()
        if kind == "sq" and cut > 0:
            pass
        shape_path(ctx, kind if not (kind == "sq" and cut > 0) else "sq", r * 1.02)
        ctx.clip()
        h = 2 * r * snow
        ctx.move_to(-r * 1.2, -r * 1.1)
        for i in range(7):
            ctx.line_to(-r * 1.2 + i * r * 0.4, -r * 1.1 + h + 18 * math.sin(i * 1.7))
        ctx.line_to(r * 1.2, -r * 1.1); ctx.close_path(); fill(ctx, SNOW)
        ctx.restore()
        # nieve sobre el borde de arriba
        ellipse(ctx, 0, -r * 0.95, r * 0.75, r * 0.16 * snow + 4); fill_ink(ctx, SNOW, 4)
    ctx.restore()


def snowfall(ctx, T, a=1.0, n=60, seed=1):
    for j in range(n):
        x = (j * 137 + seed * 71) % W + 20 * math.sin(T * 1.3 + j)
        y = ((j * 211) % 1900 + T * (90 + (j % 5) * 25)) % 1950 - 20
        circle(ctx, x, y, 5 + (j % 3) * 2); fill(ctx, WHITE, 0.85 * a)


def snowy(ctx, y, P):
    ctx.rectangle(-200, y, W + 400, 1200); fill_ink(ctx, SNOW, 5)


def snips(ctx, x, y, s, T, rot=0.0):
    """Tijeras de chapa abriéndose y cerrándose."""
    o = 0.25 + 0.25 * math.sin(T * 9)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sg in (-1, 1):
        ctx.save(); ctx.rotate(sg * o)
        ctx.move_to(0, 0); ctx.line_to(-150, -14 * sg); ctx.line_to(-150, 6 * sg); ctx.close_path(); fill_ink(ctx, (0.85, 0.87, 0.92), 4)
        rrect(ctx, 0, -14 + 8 * sg, 170, 28, 12); fill_ink(ctx, (0.95, 0.75, 0.15) if sg < 0 else (0.20, 0.45, 0.85), 4)
        ctx.restore()
    circle(ctx, 0, 0, 10); fill(ctx, INKC)
    ctx.restore()


def car(ctx, x, y, s, col=(0.95, 0.65, 0.20), flip=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    soft_shadow(ctx, 0, 70, 170, 18, 0.35)
    rrect(ctx, -170, -20, 340, 90, 30); fill_ink(ctx, col, 5)
    ctx.move_to(-100, -20); ctx.line_to(-60, -90); ctx.line_to(70, -90); ctx.line_to(110, -20); ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.move_to(-80, -26); ctx.line_to(-52, -78); ctx.line_to(0, -78); ctx.line_to(0, -26); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    ctx.move_to(12, -26); ctx.line_to(12, -78); ctx.line_to(62, -78); ctx.line_to(90, -26); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    for sx in (-1, 1):
        circle(ctx, sx * 105, 70, 40); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
        circle(ctx, sx * 105, 70, 16); fill(ctx, (0.7, 0.7, 0.75))
    ctx.restore()


def crossing(ctx, y):
    ctx.rectangle(-200, y, W + 400, 300); fill_ink(ctx, (0.30, 0.30, 0.36), 5)
    for k in range(7):
        ctx.rectangle(60 + k * 140, y + 130, 80, 22); fill(ctx, WHITE, 0.85)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico recorta la esquina de una señal cuadrada roja gigante con unas tijeras de chapa."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.62, 0.66, 0.60))
    sign(ctx, 470, 880, 330, kind="sq", cut=0.75, txt="STOP", pole=False, one=True)
    ctx.rectangle(458, 1180, 24, 200); fill_ink(ctx, POLE, 4)
    # esquina cortada cayendo (bucle continuo)
    q = (T * 0.9) % 1.0
    ctx.save(); ctx.translate(760 + 40 * q, 1150 + 300 * q); ctx.rotate(q * 3)
    ctx.move_to(0, -60); ctx.line_to(60, 0); ctx.line_to(0, 0); ctx.close_path(); fill_ink(ctx, SRED, 4)
    ctx.restore()
    snips(ctx, 770, 600, 1.3, T, rot=-0.75)
    worker(ctx, 900, 440, 1.0, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(845, 560); ctx.line_to(880, 590); stroke(ctx, INKC, 14)
    for j in range(4):   # chispas del corte
        a = j * 1.4 + T * 7
        ctx.move_to(690 + 20 * math.cos(a), 640 + 20 * math.sin(a)); ctx.line_to(690 + 55 * math.cos(a), 640 + 55 * math.sin(a))
        stroke(ctx, YELLOW, 6)
    ctx.restore()


# 0.03 "This guy cut the corners off his stop signs on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: octógono nevado sigue siendo STOP ✓ / cuadrado nevado = ¿? ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        sky(ctx, T, P); snowy(ctx, 1300, P)
        sign(ctx, 280, 860, 190, kind="oct", snow=0.75)
        sign(ctx, 800, 860, 190, kind="sq", snow=0.75)
        ctx.restore()
        snowfall(ctx, T, 0.8)
        check(ctx, 280, 560, 1.6, pop(lt, 1.85), ok=True)
        check(ctx, 800, 560, 1.6, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO STOP SIGNS", ("HAVE 8 SIDES?", WHITE)], T, t_fin=2.75, size=100)


# 2.94 "See, two crews are racing to put signs on every corner in town."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1150, P, col=(0.62, 0.66, 0.60)); crossing(ctx, 1150)
    for x, kind, col in ((250, "oct", KID), (820, "sq", RIV)):
        sign(ctx, x, 700, 140, kind=kind)
        worker(ctx, x + (110 if x < 500 else -110), 790, 0.75, T, col=col, k=2 if col == RIV else 1, mood="feliz",
               hat=YELLOW if col == KID else (0.95, 0.95, 0.95), hat_kind="none")
    ctx.restore()
    label(ctx, "KID'S CREW", 250, 470, pop(lt, 0.3), rgb=(0.35, 0.60, 1.0), size=40)
    label(ctx, "RIVAL CREW", 820, 470, pop(lt, 0.5), rgb=RED, size=40)
    label(ctx, "EVERY CORNER", W / 2, 300, pop(lt, 5.49 - 2.94), rgb=YELLOW, size=56)


# 6.33 "His boss sees the eight sides. Kid, signs are square."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.66, 0.60))
    sign(ctx, 680, 820, 230, kind="oct")
    worker(ctx, 190, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.27 else "normal", look=1)
    if T > 7.27:   # numerar los 8 lados
        n = min(8, 1 + int((T - 7.27) / 0.08))
        for i in range(n):
            a = i * math.pi / 4
            text(ctx, str(i + 1), 680 + 275 * math.cos(a + math.pi / 8 - math.pi / 8), 820 + 275 * math.sin(a), 64, YELLOW)
    ctx.restore()
    label(ctx, "BOSS", 190, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, SIGNS ARE SQUARE!", W / 2, 330, pop(lt, 7.95 - 6.33), size=48)


# 9.34 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.66, 0.60))
    n = 1 + int(clamp((T - 9.4) / 1.0) * 2)
    for k in range(3):
        sign(ctx, 200 + k * 260, 900, 115, kind="oct" if k < n else "sq", pole=True)
    snips(ctx, 200 + min(n, 2) * 260 + 60, 760, 0.8, T, rot=-0.75)
    worker(ctx, 930, 660, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.73 "The other crew puts up perfect square stop signs. Everybody loves them."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.66, 0.60))
    sign(ctx, W / 2, 840, 240, kind="sq")
    worker(ctx, 930, 600, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.20:
        for k in range(3):
            icon(ctx, "❤️", 240 + k * 300, 1240, 100, pop(lt, 13.25 - 10.73 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECT SQUARE", W / 2, 440, pop(lt, 12.06 - 10.73), rgb=YELLOW, size=50)


# 14.27 "Then winter comes. Day one, a little snow. Day five, every sign is covered in white.
#        By day ten, drivers are rolling right through every square corner."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 15.45 else (1 if T < 16.66 else (2 if T < 19.04 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); snowy(ctx, 1100, P); crossing(ctx, 1100)
    snow = (0.0, 0.25, 0.9, 1.0)[stage]
    if stage == 2:
        snow = 0.25 + 0.65 * ease(clamp((T - 16.7) / 1.0))
    sign(ctx, 260, 720, 150, kind="sq", snow=snow)
    if stage == 3:
        q = clamp((T - 19.6) / 1.4)
        car(ctx, -150 + 1300 * q, 1200, 0.8)
        car(ctx, 1250 - 1300 * clamp((T - 20.6) / 1.4), 1330, 0.8, col=(0.35, 0.70, 0.95), flip=True)
    ctx.restore()
    snowfall(ctx, T, 0.4 + 0.15 * stage)
    if stage == 3 and T > 20.41:
        check(ctx, 760, 700, 1.4, pop(lt, 20.5 - 14.27), ok=False)
    step = ("WINTER", "DAY 1", "DAY 5", "DAY 10")[stage]
    cal(ctx, W / 2, 330, 0.7, "SQUARE SIGNS", step, col=RED)


# 22.28 "His boss checks the kid's corners. Covered in snow. And everybody stops."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); snowy(ctx, 1100, P); crossing(ctx, 1100)
    sign(ctx, 640, 700, 160, kind="oct", snow=1.0)
    stop = T > 25.14
    q = clamp((T - 23.0) / 2.0)
    car(ctx, -150 + 560 * ease(q), 1230, 0.8)
    worker(ctx, 150, 640, 0.8, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 23.96 else "normal", look=1)
    ctx.restore()
    snowfall(ctx, T, 0.5)
    label(ctx, "THE KID'S CORNER", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 23.96:
        label(ctx, "COVERED", 640, 470, pop(lt, 23.96 - 22.28), rgb=WHITE, size=48)
    if stop:
        check(ctx, 880, 960, 1.3, pop(lt, 25.14 - 22.28), ok=True)
        label(ctx, "EVERYBODY STOPS", W / 2, 1000 + 0 * lt, pop(lt, 25.77 - 22.28), rgb=OKG, size=50)


# 26.33 "You see, no other road sign has eight sides. So even covered in snow, or seen from behind,
#        drivers know it's a stop sign from the shape alone."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    if T < 28.95:
        shapes = (("tri", (0.95, 0.95, 0.95)), ("dia", (1.0, 0.80, 0.15)), ("circ", (0.95, 0.85, 0.20)), ("rect", WHITE), ("sq", (0.30, 0.55, 0.90)))
        for i, (k, c) in enumerate(shapes):
            x = 150 + (i % 3) * 390; y = 640 + (i // 3) * 300
            if i >= 3:
                x = 345 + (i - 3) * 390
            sign(ctx, x, y, 105, kind=k, pole=False, txt="", col=c)
        a = pop(lt, 28.09 - 26.33)
        sign(ctx, W / 2, 1180, 120, kind="oct", pole=False) if a > 0.01 else None
        label(ctx, "ONLY ONE HAS 8 SIDES", W / 2, 320, pop(lt, 27.07 - 26.33), rgb=YELLOW, size=54)
    else:
        behind = T > 30.91
        sign(ctx, W / 2, 860, 260, kind="oct", snow=0.0 if behind else 1.0, back=behind, pole=True)
        if not behind:
            label(ctx, "COVERED IN SNOW", W / 2, 320, pop(lt, 30.0 - 26.33), rgb=WHITE, size=56)
        else:
            label(ctx, "FROM BEHIND", W / 2, 320, pop(lt, 31.05 - 26.33), rgb=YELLOW, size=56)
        if T > 33.3:
            check(ctx, 900, 560, 1.4, pop(lt, 33.3 - 26.33), ok=True)
            label(ctx, "STILL STOP", W / 2, 1300, pop(lt, 33.3 - 26.33), rgb=OKG, size=54)


# 33.92 "Like spotting your best friend from across the street just by how they walk."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False); ground(ctx, 1250, P, col=(0.40, 0.42, 0.55)); crossing(ctx, 1250)
    q = clamp((T - 34.0) / 2.8)
    # amigo lejos con andares inconfundibles (saltitos)
    fx = 780 - 300 * q
    worker(ctx, fx, 800 - 40 * abs(math.sin(T * 7)), 0.6, T, col=(0.95, 0.55, 0.20), k=4, mood="feliz", hat_kind="none")
    worker(ctx, 170, 760, 0.9, T, col=KID, k=1, mood="feliz" if T > 35.0 else "normal", hat=YELLOW, arm=1.0 if T > 35.0 else 0.0, hat_kind="none")
    ctx.restore()
    label(ctx, "BEST FRIEND", fx, 560, pop(lt, 34.75 - 33.92), rgb=YELLOW, size=44)
    if T > 36.3:
        label(ctx, "BY THE WALK", W / 2, 320, pop(lt, 36.53 - 33.92), rgb=YELLOW, size=56)


# 36.75 "In other words, the corners weren't cut. They were the message."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    sign(ctx, W / 2, 1000, 320, kind="oct", pole=False)
    ctx.restore()
    if T < 39.3:
        stamp(ctx, "CUT?", W / 2, 330, (T - 38.07) / 0.25, col=RED, size=130)
    else:
        stamp(ctx, "THE MESSAGE", W / 2, 330, (T - 39.80) / 0.25, col=OKG, size=100)


# 40.08 "That's why the stop sign on your street has eight sides."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1150, P, col=(0.62, 0.66, 0.60)); crossing(ctx, 1150)
    for k in range(3):
        house2(ctx, 180 + 360 * k, 1150, 0.75)
    sign(ctx, 760, 700, 160, kind="oct")
    if T > 41.98:
        for i in range(8):
            a = math.pi / 8 + i * math.pi / 4
            circle(ctx, 760 + 160 * math.cos(a), 700 + 160 * math.sin(a), 14); fill(ctx, YELLOW)
    ctx.restore()
    label(ctx, "YOUR STREET", W / 2, 300, pop(lt, 41.36 - 40.08), rgb=YELLOW, size=54)
    if T > 41.98:
        label(ctx, "8 SIDES", 760, 440, pop(lt, 41.98 - 40.08), rgb=YELLOW, size=52)


# 42.64 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (2.94, e2), (6.33, e3), (9.34, e4), (10.73, e5), (14.27, e6), (22.28, e7), (26.33, e8),
           (33.92, e9), (36.75, e10), (40.08, e11), (42.64, e12)]

SFX = [(0.3, "crack"), (1.0, "crack"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (2.9, "whoosh"), (5.49, "pop"),
       (7.27, "tick"), (7.95, "drum"), (9.6, "crack"), (10.1, "crack"), (10.7, "whoosh"), (12.06, "pop"), (13.25, "pop"),
       (14.25, "whoosh"), (15.45, "pop"), (16.66, "squish"), (19.6, "rise"), (20.5, "thud"), (22.25, "whoosh"),
       (23.96, "squish"), (25.14, "ding"), (26.3, "whoosh"), (28.09, "pop"), (28.95, "squish"), (30.91, "whoosh"),
       (33.3, "ding"), (33.9, "whoosh"), (36.53, "pop"), (36.7, "thud"), (38.07, "thud"), (39.80, "thud"),
       (40.05, "whoosh"), (41.98, "pop"), (42.6, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); snowy(ctx, 1500, P)
    sign(ctx, W / 2, 1030, 330, kind="oct", snow=0.45)
    ctx.restore()
    snowfall(ctx, 0.5, 0.7)
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY", ("8 SIDES?", WHITE)], y=260, size=175)
