"""v52 (EN) formato «historia»: por qué la F y la J del teclado tienen un bultito
(los mecanógrafos no miran el teclado: los índices descansan en F y J (fila guía) y el resto de dedos se colocan
a partir de ahí; las marcas táctiles les dejan encontrar la posición sin mirar)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.52, 36.73)   # "You see" -> "You need to feel it."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
KEYC = (0.95, 0.95, 0.97)
KBC = (0.30, 0.32, 0.40)
SKIN = (0.98, 0.80, 0.65)
DESK = (0.66, 0.46, 0.28)
ROWS = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]


def keyboard(ctx, x, y, s, bumps=True, hi=None, hl_col=YELLOW):
    """Teclado visto desde arriba. (x, y) = centro. hi = set de letras resaltadas."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 190, 470, 26, 0.3)
    rrect(ctx, -470, -170, 940, 340, 30); fill_ink(ctx, KBC, 5)
    for r, row in enumerate(ROWS):
        for i, ch in enumerate(row):
            kx = -420 + i * 88 + r * 22
            ky = -140 + r * 100
            col = hl_col if (hi and ch in hi) else KEYC
            rrect(ctx, kx, ky, 76, 80, 12); fill_ink(ctx, col, 4)
            text(ctx, ch, kx + 38, ky + 36, 34, INKC, shadow=False)
            if bumps and ch in "FJ":
                rrect(ctx, kx + 22, ky + 62, 32, 8, 4); fill(ctx, INKC)
    ctx.restore()


def key_pos(ch, x, y, s):
    for r, row in enumerate(ROWS):
        if ch in row:
            i = row.index(ch)
            return x + s * (-420 + i * 88 + r * 22 + 38), y + s * (-140 + r * 100 + 40)
    return x, y


def hands(ctx, x, y, s, shift=0, a=1.0):
    """Ocho yemas de los dedos sobre la fila guía (ASDF JKL;). shift = teclas desplazadas."""
    keys = "ASDF" + "JKL;"
    row = ROWS[1]
    for ch in keys:
        i = row.index(ch) + shift
        if 0 <= i < len(row):
            kx, ky = key_pos(row[i], x, y, s)
            ctx.save(); ctx.translate(kx, ky + 10 * s)
            rrect(ctx, -24 * s, -26 * s, 48 * s, 170 * s, 24 * s); fill_ink(ctx, SKIN, 4, a)
            ellipse(ctx, 0, -8 * s, 14 * s, 9 * s); fill(ctx, WHITE, 0.5 * a)
            ctx.restore()


def monitor(ctx, x, y, s, txt, col=INKC):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -220, 660, 400, 24); fill_ink(ctx, (0.20, 0.20, 0.26), 5)
    rrect(ctx, -300, -190, 600, 340, 14); fill_ink(ctx, WHITE, 3)
    ctx.rectangle(-40, 180, 80, 80); fill_ink(ctx, (0.30, 0.30, 0.36), 4)
    ctx.restore()
    text(ctx, txt, x, y - 20 * s, int(60 * s), col, shadow=False)


def glue(ctx, x, y, s, squeeze=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.5); ctx.scale(s, s)
    rrect(ctx, -45, -200, 90, 180, 24); fill_ink(ctx, (1.0, 0.95, 0.85), 5)
    ctx.rectangle(-45, -150, 90, 60); fill(ctx, (0.95, 0.55, 0.15))
    text(ctx, "GLUE", 0, -120, 26, WHITE, shadow=False)
    ctx.move_to(-22, -20); ctx.line_to(0, 40); ctx.line_to(22, -20); ctx.close_path(); fill_ink(ctx, (0.95, 0.55, 0.15), 4)
    ctx.restore()


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 36, WHITE, shadow=False)
    ctx.restore()
    keyboard(ctx, x - 65 * s, y - 205 * s, 0.22 * s, bumps=(col == KID))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico aprieta un bote de pegamento sobre la tecla F gigante (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1150, W + 400, 900); fill_ink(ctx, DESK, 5)
    keyboard(ctx, 470, 1050, 1.0, bumps=True, hi="F")
    fx, fy = key_pos("F", 470, 1050, 1.0)
    ph = 1 - abs((T * 1.6) % 2 - 1)
    glue(ctx, fx + 40, fy - 40 - 70 * ph, 1.3)
    rrect(ctx, fx - 16, fy + 22, 32, 8, 4); fill(ctx, (0.95, 0.55, 0.15))
    worker(ctx, 880, 640, 1.15, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(800, 790); ctx.line_to(fx + 170, fy - 250 - 70 * ph); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy glued tiny bumps onto two of his keyboard keys on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con bultitos los dedos caen en su sitio ✓ / sin ellos, desplazados ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        ctx.rectangle(-200, 1150, W + 400, 900); fill_ink(ctx, DESK, 5); ctx.restore()
        keyboard(ctx, W / 2, 820, 0.95, bumps=True, hi="FJ")
        hands(ctx, W / 2, 820, 0.95)
        keyboard(ctx, W / 2, 1180, 0.95, bumps=False)
        hands(ctx, W / 2, 1180, 0.95, shift=1)
        check(ctx, 960, 700, 1.3, pop(lt, 1.85), ok=True)
        check(ctx, 960, 1060, 1.3, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO F AND J", ("HAVE BUMPS?", WHITE)], T, t_fin=2.8, size=100)


# 3.95 "See, two companies are racing to build the fastest keyboard."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    shop(ctx, 280, 1200, 0.95, KID, "KID'S KEYBOARDS")
    shop(ctx, 800, 1200, 0.95, RIV, "RIVAL KEYBOARDS")
    ctx.restore()
    label(ctx, "FASTEST KEYBOARD", W / 2, 300, pop(lt, 5.90 - 3.95), rgb=YELLOW, size=56)


# 6.87 "His boss sees the bumps. Kid, you broke the keys."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1200, W + 400, 900); fill_ink(ctx, DESK, 5)
    keyboard(ctx, 640, 1080, 0.75, bumps=True)
    worker(ctx, 180, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.81 else "normal", look=1)
    if T > 7.81:
        for ch in "FJ":
            kx, ky = key_pos(ch, 640, 1080, 0.75)
            thumb_circle(ctx, kx, ky, 55, 50)
    ctx.restore()
    label(ctx, "BOSS", 180, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU BROKE THE KEYS!", W / 2, 330, pop(lt, 8.26 - 6.87), size=46)


# 9.69 "But the kid keeps gluing."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1250, W + 400, 900); fill_ink(ctx, DESK, 5)
    n = 1 + int(clamp((T - 9.75) / 1.0) * 2)
    for k in range(n):
        keyboard(ctx, 440, 1150 - k * 200, 0.55, bumps=True)
    worker(ctx, 900, 720, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.01 "The other company makes a smooth, perfect keyboard. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1200, W + 400, 900); fill_ink(ctx, DESK, 5)
    keyboard(ctx, W / 2, 1000, 1.05, bumps=False)
    worker(ctx, 930, 560, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.56:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 640, 100, pop(lt, 13.6 - 11.01 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SMOOTH", W / 2, 440, pop(lt, 12.30 - 11.01), rgb=YELLOW, size=50)


# 14.46 "Then the typing contest begins. Word one, perfect. Word fifty, a typo.
#        By word two hundred, their best typist is writing total nonsense."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 16.24 else (1 if T < 17.32 else (2 if T < 18.52 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1200, W + 400, 900); fill_ink(ctx, DESK, 5)
    ctx.restore()
    txt = ("READY...", "hello", "hellp", "jr;;p eptof")[stage]
    col = (INKC, OKG, RED, RED)[stage]
    monitor(ctx, W / 2, 800, 1.0, txt, col=col)
    keyboard(ctx, W / 2, 1200, 0.85, bumps=False)
    hands(ctx, W / 2, 1200, 0.85, shift=(0, 0, 1, 1)[stage])
    if stage == 3:
        worker(ctx, 960, 560, 0.5, T, col=RIV, k=2, mood="shock", hat_kind="none")
    step = ("START", "#1", "#50", "#200")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S WORD", step, col=RED)


# 21.98 "His boss checks the kid's typist. Eyes on the screen. Zero typos."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1200, W + 400, 900); fill_ink(ctx, DESK, 5)
    monitor(ctx, 640, 800, 0.85, "hello world", col=OKG)
    keyboard(ctx, 640, 1170, 0.7, bumps=True)
    hands(ctx, 640, 1170, 0.7)
    worker(ctx, 140, 740, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 23.6 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S TYPIST", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "EYES UP", 640, 470, pop(lt, 23.59 - 21.98), rgb=OKG, size=50)
    if T > 24.5:
        label(ctx, "0 TYPOS", 640, 1000, pop(lt, 24.50 - 21.98), rgb=OKG, size=56)


# 25.52 "You see, fast typists never look down. Their pointer fingers rest on F and J, and every other
#        finger lines up from there. Shift one key, and every word comes out scrambled."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    if T < 27.66:
        # ojo mirando hacia abajo tachado
        ellipse(ctx, W / 2, 800, 200, 110); fill_ink(ctx, WHITE, 6)
        circle(ctx, W / 2, 860, 60); fill(ctx, (0.25, 0.45, 0.75)); circle(ctx, W / 2, 860, 26); fill(ctx, INKC)
        arrow(ctx, W / 2, 980, W / 2, 1180, 1.0, rgb=YELLOW, w=16)
        keyboard(ctx, W / 2, 1260, 0.5, bumps=True)
        check(ctx, 860, 640, 1.4, pop(lt, 26.90 - 25.52), ok=False)
        label(ctx, "NEVER LOOK DOWN", W / 2, 320, pop(lt, 26.90 - 25.52), rgb=YELLOW, size=56)
    else:
        sh = 1 if T > 31.61 else 0
        keyboard(ctx, W / 2, 1050, 1.05, bumps=True, hi=("FJ" if T > 28.94 and not sh else None),
                 hl_col=YELLOW)
        hands(ctx, W / 2, 1050, 1.05, shift=sh)
        if not sh:
            label(ctx, "F + J = HOME", W / 2, 320, pop(lt, 29.44 - 25.52), rgb=YELLOW, size=58)
        else:
            label(ctx, "ONE KEY OFF", W / 2, 320, pop(lt, 32.11 - 25.52), rgb=RED, size=58)
            if T > 33.0:
                monitor(ctx, W / 2, 620, 0.55, "jr;;p", col=RED)


# 34.14 "Like finding the light switch in a dark room. You need to feel it."
def e9(ctx, lt, dur, T):
    on = T > 36.40
    ctx.set_source_rgb(*(mix((0.10, 0.10, 0.20), (0.98, 0.90, 0.70), 1.0 if on else 0.0))); ctx.paint()
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    rrect(ctx, 600, 760, 170, 260, 20); fill_ink(ctx, KEYC, 6)
    rrect(ctx, 655, 820, 60, 140, 14); fill_ink(ctx, (0.85, 0.85, 0.90) if on else (0.6, 0.6, 0.66), 4)
    q = clamp((T - 34.3) / 1.6)
    hx, hy = 300 + 330 * q, 1150 - 210 * q + 30 * math.sin(T * 5) * (1 - q)
    rrect(ctx, hx - 60, hy - 30, 140, 260, 50); fill_ink(ctx, SKIN, 5)
    rrect(ctx, hx + 40, hy - 70, 50, 120, 25); fill_ink(ctx, SKIN, 5)
    ctx.restore()
    if on:
        circle(ctx, W / 2, 200, 70); fill(ctx, (1.0, 0.95, 0.6))
    label(ctx, "DARK ROOM" if not on else "FEEL IT", W / 2, 400, pop(lt, 0.3), rgb=YELLOW, size=56)


# 36.73 "In other words, the bumps weren't damage. They were a map."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    rrect(ctx, W / 2 - 260, 780, 520, 540, 60); fill_ink(ctx, KEYC, 8)
    text(ctx, "F", W / 2, 1010, 300, INKC, shadow=False)
    rrect(ctx, W / 2 - 90, 1230, 180, 34, 16); fill(ctx, INKC)
    ctx.restore()
    if T < 39.3:
        stamp(ctx, "DAMAGE?", W / 2, 330, (T - 38.04) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "A MAP", W / 2, 330, (T - 39.59) / 0.25, col=OKG, size=140)


# 39.71 "That's why the F and J on your keyboard have tiny bumps."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1250, W + 400, 900); fill_ink(ctx, DESK, 5)
    # portátil genérico
    rrect(ctx, 140, 520, 800, 460, 24); fill_ink(ctx, (0.25, 0.27, 0.33), 5)
    rrect(ctx, 175, 550, 730, 400, 12); fill(ctx, (0.45, 0.65, 0.95))
    keyboard(ctx, W / 2, 1110, 0.9, bumps=True, hi=("FJ" if T > 40.26 else None))
    if T > 41.55:
        for ch in "FJ":
            kx, ky = key_pos(ch, W / 2, 1110, 0.9)
            thumb_circle(ctx, kx, ky, 60, 55)
    ctx.restore()
    label(ctx, "YOUR KEYBOARD", W / 2, 300, pop(lt, 41.12 - 39.71), rgb=YELLOW, size=54)


# 42.28 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.95, e2), (6.87, e3), (9.69, e4), (11.01, e5), (14.46, e6), (21.98, e7), (25.52, e8),
           (34.14, e9), (36.73, e10), (39.71, e11), (42.28, e12)]

SFX = [(0.3, "squish"), (1.1, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.9, "whoosh"), (5.9, "pop"),
       (7.81, "tick"), (8.26, "drum"), (9.9, "pop"), (10.4, "pop"), (10.95, "whoosh"), (12.30, "pop"), (13.6, "pop"),
       (14.4, "whoosh"), (16.24, "ding"), (17.32, "thud"), (18.52, "crack"), (21.95, "whoosh"), (23.59, "ding"),
       (24.50, "ding"), (25.45, "whoosh"), (26.90, "thud"), (28.94, "pop"), (31.61, "thud"), (33.0, "squish"),
       (34.1, "whoosh"), (36.40, "tick"), (36.7, "thud"), (38.04, "thud"), (39.59, "thud"), (39.65, "whoosh"),
       (41.55, "pop"), (42.25, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ctx.rectangle(-200, 1450, W + 400, 900); fill_ink(ctx, DESK, 5)
    keyboard(ctx, W / 2, 1150, 1.05, bumps=True)
    for ch in "FJ":
        kx, ky = key_pos(ch, W / 2, 1150, 1.05)
        thumb_circle(ctx, kx, ky, 70, 65)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHAT ARE", ("THESE BUMPS?", WHITE)], y=260, size=150)
