"""v49 (EN) formato «historia»: por qué las galletas saladas (crackers) tienen agujeritos
(la masa tiene agua; en el horno se vuelve vapor y necesita salir; sin agujeros el vapor hincha la galleta como un globo
y se cuece desigual; los agujeros —"docking"— son chimeneas para el vapor y la galleta sale plana y crujiente)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.98, 34.06)   # "You see" -> "like a balloon."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
DOUGH = (0.96, 0.88, 0.70)
GOLD_C = (0.93, 0.70, 0.32)
BURNT = (0.36, 0.20, 0.10)
STEAM = (0.92, 0.95, 1.0)
TABLE = (0.62, 0.42, 0.26)


def cracker(ctx, x, y, s, holes=True, puff=0.0, col=GOLD_C, burn=0.0):
    """Galleta salada cuadrada vista de frente/arriba. puff 0..1 = se hincha como una almohada; burn 0..1 = tostada por arriba."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 150, 170, 20, 0.3)
    rrect(ctx, -150, -60, 300, 200, 26); fill_ink(ctx, col, 5)   # base
    if puff > 0:
        h = 260 * puff
        ctx.move_to(-150, 0); ctx.curve_to(-150, -h, 150, -h, 150, 0); ctx.line_to(150, 40); ctx.line_to(-150, 40); ctx.close_path()
        top = mix(col, BURNT, burn)
        fill_ink(ctx, top, 5)
        ellipse(ctx, -40, -0.55 * h, 50, 16); fill(ctx, WHITE, 0.35)
    else:
        rrect(ctx, -150, -60, 300, 200, 26); fill_ink(ctx, col, 5)
        for i in range(-1, 2):          # bordes festoneados
            circle(ctx, i * 100, -60, 9); fill(ctx, mix(col, BURNT, 0.25))
        if holes:
            for i in range(3):
                for j in range(2):
                    circle(ctx, -90 + i * 90, -5 + j * 90, 13); fill(ctx, mix(col, BURNT, 0.55))
    ctx.restore()


def fork(ctx, x, y, s, rot=0.0):
    """Tenedor gigante (pinchos hacia abajo). (x, y) = punta de los pinchos."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for i in range(4):
        rrect(ctx, -54 + i * 32, -150, 18, 150, 8); fill_ink(ctx, (0.82, 0.84, 0.90), 4)
    rrect(ctx, -60, -190, 120, 50, 20); fill_ink(ctx, (0.82, 0.84, 0.90), 4)
    rrect(ctx, -18, -420, 36, 240, 16); fill_ink(ctx, (0.82, 0.84, 0.90), 4)
    ctx.restore()


def table(ctx, y, P):
    ctx.rectangle(-200, y, W + 400, 900); fill_ink(ctx, TABLE, 5)
    ctx.rectangle(-200, y, W + 400, 26); fill(ctx, mix(TABLE, WHITE, 0.25))


def dough_sheet(ctx, x, y, w, h, n_holes, T):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-w / 2, -h / 2); ctx.line_to(w / 2, -h / 2); ctx.line_to(w / 2 + 60, h / 2); ctx.line_to(-w / 2 - 60, h / 2); ctx.close_path()
    fill_ink(ctx, DOUGH, 5)
    k = 0
    for j in range(3):
        for i in range(5):
            if k < n_holes:
                circle(ctx, -w / 2 + 70 + i * (w - 140) / 4, -h / 2 + 60 + j * (h - 120) / 2, 12); fill(ctx, mix(DOUGH, BURNT, 0.5))
            k += 1
    ctx.restore()


def bakery(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    for k in range(6):
        ctx.move_to(-240 + k * 80, -420); ctx.line_to(-200 + k * 80, -330); ctx.line_to(-160 + k * 80, -420); ctx.close_path()
        fill_ink(ctx, col if k % 2 == 0 else WHITE, 3)
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    ctx.save(); ctx.translate(-65, -170); ctx.scale(0.35, 0.35)
    rrect(ctx, -150, -60, 300, 200, 26); fill_ink(ctx, GOLD_C, 6)
    ctx.restore()
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 40, WHITE, shadow=False)
    ctx.restore()


def oven(ctx, x, y, s, T):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -300, 660, 560, 30); fill_ink(ctx, (0.55, 0.57, 0.62), 5)
    rrect(ctx, -280, -230, 560, 400, 20); fill_ink(ctx, (0.18, 0.10, 0.12), 5)
    g = 0.55 + 0.1 * math.sin(T * 6)
    rrect(ctx, -270, -220, 540, 380, 18); fill(ctx, (1.0, 0.45, 0.15), g * 0.55)
    ctx.move_to(-260, 120); ctx.line_to(260, 120); stroke(ctx, (0.85, 0.85, 0.9), 8)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico clava un tenedor gigante en la masa (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1150, P)
    dough_sheet(ctx, 470, 1060, 640, 300, 15, T)
    ph = 1 - abs((T * 1.8) % 2 - 1)    # onda triangular (continua en el bucle)
    fork(ctx, 470, 1010 - 170 * ph, 1.7, rot=0.0)
    if ph < 0.15:
        for j in range(5):
            a = j * 1.25
            ctx.move_to(470 + 60 * math.cos(a), 1010 + 25 * math.sin(a)); ctx.line_to(470 + 110 * math.cos(a), 1010 + 45 * math.sin(a))
            stroke(ctx, WHITE, 6)
    worker(ctx, 860, 600, 1.25, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(760, 780); ctx.line_to(500, 420 - 170 * ph); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy stabbed holes in his crackers on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con agujeros sale plana ✓ / sin agujeros, almohada ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        table(ctx, 1150, P); ctx.restore()
        cracker(ctx, 280, 1000, 1.05, holes=True)
        cracker(ctx, 800, 1000, 1.05, holes=False, puff=0.9, burn=0.6)
        check(ctx, 280, 640, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 640, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO CRACKERS", ("HAVE HOLES?", WHITE)], T, t_fin=2.7, size=100)


# 2.79 "See, two bakeries are racing to make the perfect cracker."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    bakery(ctx, 280, 1200, 0.95, KID, "KID'S BAKERY")
    bakery(ctx, 800, 1200, 0.95, RIV, "RIVAL BAKERY")
    ctx.restore()
    label(ctx, "PERFECT CRACKER", W / 2, 300, pop(lt, 4.86 - 2.79), rgb=YELLOW, size=56)


# 5.64 "His boss sees the holes. Kid, you're ruining the dough."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1150, P)
    dough_sheet(ctx, 620, 1060, 560, 260, 15, T)
    worker(ctx, 180, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.47 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 180, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 6.47:
        thumb_circle(ctx, 620, 1060, 230, 130)
    bubble(ctx, "KID, YOU'RE RUINING THE DOUGH!", W / 2, 330, pop(lt, 7.1 - 5.64), size=44)


# 8.61 "But the kid keeps stabbing."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1150, P)
    n = 1 + int(clamp((T - 8.7) / 1.0) * 3)
    for k in range(n):
        cracker(ctx, 170 + k * 230, 1080, 0.62, holes=True, col=DOUGH)
    ph = 1 - abs((T * 2.4) % 2 - 1)
    fork(ctx, 170 + (n - 1) * 230, 1050 - 120 * ph, 0.7)
    worker(ctx, 900, 700, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.95 "The other bakery makes a smooth, perfect cracker. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1150, P)
    cracker(ctx, W / 2, 1000, 1.4, holes=False, col=DOUGH)
    worker(ctx, 930, 640, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 12.43:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1250, 100, pop(lt, 12.5 - 9.95 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL BAKERY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "NO HOLES", W / 2, 470, pop(lt, 11.35 - 9.95), rgb=YELLOW, size=50)


# 13.61 "Then the ovens heat up. Minute one, a tiny bump. Minute three, a big bubble.
#        By minute five, every cracker is a puffy pillow, burnt on top and raw underneath."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 14.7 else (1 if T < 15.99 else (2 if T < 17.57 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1300, P)
    oven(ctx, W / 2, 1000, 1.25, T)
    puff = (0.0, 0.18, 0.55, 1.0)[stage]
    if stage == 3:
        puff = 0.55 + 0.45 * ease(clamp((T - 17.57) / 0.6))
    burn = 0.0 if stage < 3 else ease(clamp((T - 20.0) / 0.5))
    cracker(ctx, W / 2, 1030, 1.0, holes=False, puff=puff, col=DOUGH, burn=burn)
    ctx.restore()
    if T > 20.9:
        label(ctx, "RAW", W / 2, 1230, pop(lt, 21.14 - 13.61), rgb=RED, size=46)
    if T > 20.0:
        label(ctx, "BURNT", W / 2, 560, pop(lt, 20.09 - 13.61), rgb=RED, size=46)
    step = ("OVEN ON", "MIN 1", "MIN 3", "MIN 5")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S CRACKER", step, col=RED)


# 21.96 "His boss checks the kid's tray. Flat. Golden. Crispy."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1150, P)
    rrect(ctx, 300, 1000, 700, 160, 20); fill_ink(ctx, (0.75, 0.77, 0.82), 5)   # bandeja
    for k in range(3):
        cracker(ctx, 420 + k * 230, 1030, 0.6, holes=True)
    worker(ctx, 150, 760, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 23.4 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S TRAY", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "FLAT", 420, 760, pop(lt, 23.43 - 21.96), rgb=OKG, size=50)
    label(ctx, "GOLDEN", 650, 640, pop(lt, 24.09 - 21.96), rgb=OKG, size=50)
    label(ctx, "CRISPY", 880, 760, pop(lt, 24.38 - 21.96), rgb=OKG, size=50)


# 24.98 "You see, dough is full of water. In the oven, it turns to steam, and steam needs a way out."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    # corte de la masa (vista lateral gigante)
    rrect(ctx, 120, 900, 840, 260, 30); fill_ink(ctx, DOUGH, 5)
    steam = T > 27.28
    for j in range(12):
        x = 190 + (j % 6) * 140 + 30 * (j // 6)
        y = 980 + 100 * (j // 6)
        if not steam:
            circle(ctx, x, y + 6 * math.sin(T * 4 + j), 18); fill(ctx, (0.30, 0.60, 1.0), pop(lt, 25.79 - 24.98 + 0.05 * j))
        else:
            ph = (T * 0.9 + j / 12) % 1.0
            r = 18 + 14 * ph
            circle(ctx, x, y - 30 * ph, r); fill(ctx, STEAM, 0.9)
    if not steam:
        label(ctx, "WATER", W / 2, 760, pop(lt, 26.37 - 24.98), rgb=(0.45, 0.70, 1.0), size=56)
    else:
        label(ctx, "STEAM", W / 2, 1250, pop(lt, 28.08 - 24.98), rgb=STEAM, size=56)
        if T > 28.81:
            a = clamp((T - 28.81) / 0.3)
            for x in (300, 540, 780):
                arrow(ctx, x, 880, x, 600, a, rgb=YELLOW, w=14)
            label(ctx, "WAY OUT?", W / 2, 320, a, rgb=YELLOW, size=60)


# 29.57 "Like the lid rattling on a boiling pot."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    rrect(ctx, 260, 900, 560, 380, 40); fill_ink(ctx, (0.75, 0.30, 0.25), 5)   # olla
    rrect(ctx, 200, 960, 70, 40, 14); fill_ink(ctx, INKC, 3); rrect(ctx, 810, 960, 70, 40, 14); fill_ink(ctx, INKC, 3)
    jump = 22 * abs(math.sin(T * 14))
    tilt = 0.06 * math.sin(T * 11)
    ctx.save(); ctx.translate(540, 890 - jump); ctx.rotate(tilt)
    ellipse(ctx, 0, 0, 300, 40); fill_ink(ctx, (0.80, 0.82, 0.88), 5)
    rrect(ctx, -40, -60, 80, 40, 14); fill_ink(ctx, INKC, 3)
    ctx.restore()
    for k in range(6):
        ph = (T * 1.3 + k / 6) % 1.0
        circle(ctx, 250 + 580 * (k % 2) + 30 * math.sin(T * 3 + k), 880 - 300 * ph, 24 + 20 * ph); fill(ctx, STEAM, 0.85 * (1 - ph))
    text(ctx, "RATTLE!", 540, 560, 70, YELLOW)
    # fuego
    for k in range(5):
        fl = 30 + 12 * math.sin(T * 12 + k)
        ctx.move_to(330 + k * 105 - 30, 1330); ctx.line_to(330 + k * 105, 1330 - fl * 1.6); ctx.line_to(330 + k * 105 + 30, 1330); ctx.close_path()
        fill(ctx, (1.0, 0.55, 0.15))
    label(ctx, "BOILING POT", W / 2, 300, pop(lt, 0.3), rgb=YELLOW, size=54)


# 31.44 "No holes, and it blows the cracker up like a balloon."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    g = ease(clamp((T - 32.5) / 1.0))
    cracker(ctx, W / 2, 1100, 1.4, holes=False, puff=0.15 + 0.85 * g, col=DOUGH)
    for k in range(4):   # vapor atrapado dentro
        circle(ctx, W / 2 - 120 + 80 * k, 1060 - 120 * g + 15 * math.sin(T * 5 + k), 16 + 10 * g); fill(ctx, STEAM, 0.7)
    label(ctx, "NO HOLES", W / 2, 300, pop(lt, 0.2), rgb=RED, size=56)
    if T > 33.68:
        icon(ctx, "🎈", 880, 600, 150, pop(lt, 33.7 - 31.44))
    check(ctx, 200, 600, 1.8, pop(lt, 32.6 - 31.44), ok=False)


# 34.06 "In other words, the holes weren't damage. They were chimneys."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    cracker(ctx, W / 2, 1050, 2.2, holes=True)
    if T > 36.0:
        for i in range(3):
            for j in range(2):
                for k in range(2):
                    ph = (T * 1.1 + k / 2 + i * 0.17 + j * 0.3) % 1.0
                    hx = W / 2 + (-90 + i * 90) * 2.2
                    hy = 1050 + (-5 + j * 90) * 2.2
                    circle(ctx, hx + 10 * math.sin(T * 4 + i), hy - 30 - 330 * ph, 16 + 30 * ph); fill(ctx, STEAM, 0.9 * (1 - ph))
    ctx.restore()
    if T < 35.9:
        stamp(ctx, "DAMAGE?", W / 2, 330, (T - 35.29) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "CHIMNEYS", W / 2, 330, (T - 36.48) / 0.25, col=OKG, size=120)


# 37.10 "That's why the crackers in your pantry have little holes."
def e12(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); table(ctx, 1150, P)
    rrect(ctx, 120, 560, 330, 520, 20); fill_ink(ctx, (0.85, 0.20, 0.20), 5)   # caja de galletas genérica
    text(ctx, "CRACKERS", 285, 680, 48, WHITE, shadow=False)
    ctx.save(); ctx.translate(285, 880); ctx.scale(0.55, 0.55)
    rrect(ctx, -150, -60, 300, 200, 26); fill_ink(ctx, GOLD_C, 6)
    ctx.restore()
    cracker(ctx, 720, 1000, 1.05, holes=True)
    ctx.restore()
    label(ctx, "YOUR PANTRY", W / 2, 300, pop(lt, 38.29 - 37.10), rgb=YELLOW, size=54)
    if T > 38.76:
        arrow(ctx, 960, 560, 770, 900, clamp((T - 38.76) / 0.25), rgb=YELLOW, w=14)


# 39.92 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (2.79, e2), (5.64, e3), (8.61, e4), (9.95, e5), (13.61, e6), (21.96, e7), (24.98, e8),
           (29.57, e9), (31.44, e10), (34.06, e11), (37.10, e12), (39.92, e13)]

SFX = [(0.3, "thud"), (0.85, "thud"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "squish"), (2.75, "whoosh"), (4.86, "pop"),
       (6.47, "tick"), (7.1, "drum"), (8.9, "thud"), (9.4, "thud"), (9.9, "whoosh"), (11.35, "pop"), (12.5, "pop"),
       (13.6, "whoosh"), (14.7, "pop"), (15.99, "squish"), (17.57, "rise"), (20.09, "crack"), (21.9, "whoosh"),
       (23.43, "ding"), (24.09, "ding"), (24.38, "ding"), (24.95, "whoosh"), (27.28, "rise"), (28.81, "pop"),
       (29.55, "whoosh"), (31.4, "whoosh"), (32.6, "thud"), (33.7, "pop"), (34.0, "thud"), (36.48, "thud"),
       (37.05, "whoosh"), (38.76, "pop"), (39.9, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); table(ctx, 1450, P)
    cracker(ctx, W / 2, 1150, 2.3, holes=True)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("HOLES?", WHITE)], y=260, size=175)
    thumb_circle(ctx, W / 2 - 90 * 2.3, 1098, 80, 75)
