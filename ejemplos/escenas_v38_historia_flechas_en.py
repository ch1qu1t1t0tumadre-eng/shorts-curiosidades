"""v38 (EN) formato «historia» (como v27 aceras, el más visto): por qué las flechas llevan plumas
(si la flecha gira, el aire empuja las plumas de atrás y la endereza: la punta siempre va delante)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(22.61, 31.99)   # "You see" -> "into the wind."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
SHAFT = (0.62, 0.40, 0.20)
GOLDA = (0.95, 0.78, 0.25)


def draw_arrow(ctx, x, y, ang, L, feathers=True, s=1.0, shaft=SHAFT, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-L / 2, 0); ctx.line_to(L / 2, 0); stroke(ctx, INKC, 18, a)
    ctx.new_path(); ctx.move_to(-L / 2, 0); ctx.line_to(L / 2, 0); stroke(ctx, shaft, 11, a)
    ctx.new_path(); ctx.move_to(L / 2 + 70, 0); ctx.line_to(L / 2, -32); ctx.line_to(L / 2, 32); ctx.close_path()
    fill_ink(ctx, (0.78, 0.80, 0.86), 4, a)
    if feathers:
        for sg in (-1, 1):
            ctx.new_path(); ctx.move_to(-L / 2 - 10, 0); ctx.curve_to(-L / 2 + 10, sg * 95, -L / 2 + 150, sg * 80, -L / 2 + 175, 0)
            ctx.close_path(); fill_ink(ctx, WHITE, 4, a)
    ctx.restore()


def target(ctx, x, y, r):
    for k, col in enumerate((WHITE, RED, WHITE, RED, YELLOW)):
        circle(ctx, x, y, r * (1 - k * 0.19)); fill_ink(ctx, col, 4)


def tent(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(5):
        ctx.new_path(); ctx.move_to(-200 + k * 80, 0); ctx.line_to(0, -360); ctx.line_to(-120 + k * 80, 0); ctx.close_path()
        fill_ink(ctx, col if k % 2 == 0 else WHITE, 3)
    ctx.new_path(); ctx.move_to(0, -360); ctx.line_to(0, -440); stroke(ctx, INKC, 6)
    ctx.new_path(); ctx.move_to(0, -440); ctx.line_to(70, -415); ctx.line_to(0, -395); ctx.close_path(); fill_ink(ctx, col, 3)
    rrect(ctx, -150, -150, 300, 64, 14); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -118, 34, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1):
    """El chico pega plumas de gallina en una flecha gigante (acción desde el fotograma 0)."""
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    sky(ctx, T, P); ground(ctx, 1150, P)
    target(ctx, 860, 560, 120)
    worker(ctx, 230, 790, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.4 + 0.3 * math.sin(T * 9))
    rrect(ctx, 120, 1000, 840, 50, 12); fill_ink(ctx, WOOD, 5)
    ctx.rectangle(170, 1050, 36, 200); fill_ink(ctx, WOOD, 4); ctx.rectangle(870, 1050, 36, 200); fill_ink(ctx, WOOD, 4)
    draw_arrow(ctx, 560, 950, 0.0, 640, feathers=False)
    n = min(4, int(T / 0.3) + 1) if T >= 0 else 4
    for k in range(n):   # plumas pegadas una a una
        ctx.save(); ctx.translate(260 + 45 * k, 950); ctx.rotate(-0.5 + 0.25 * k); ctx.scale(1.7, 1.7)
        ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(15, -110, 70, -120, 80, -20); ctx.close_path(); fill_ink(ctx, WHITE, 3)
        ctx.restore()
    ctx.restore()


# 0.03 "This guy glued chicken feathers on his arrows on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.24:
        hero(ctx, lt, T, dur, 1.2, 1.1)
    else:   # "feathers" -> corte: flecha con plumas ✓ vs flecha lisa ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.24, [(0, 1.08), (dur - 1.24, 1.0)]), W / 2, 820); sky(ctx, T, P); ctx.restore()
        draw_arrow(ctx, 540, 650, -0.08, 700, feathers=True)
        draw_arrow(ctx, 540, 1000, 0.06, 700, feathers=False, shaft=GOLDA)
        check(ctx, 960, 560, 0.8, pop(lt, 1.4), ok=True)
        check(ctx, 960, 920, 0.8, pop(lt, 1.7), ok=False)
    gancho(ctx, ["WHY DO ARROWS", ("HAVE FEATHERS?", WHITE)], T, t_fin=3.0, size=100)


# 3.20 "See, two archers are racing to win the big archery contest."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 850)
    sky(ctx, T, P); ground(ctx, 1000, P)
    tent(ctx, 270, 1000, 1.0, KID, "THE KID")
    tent(ctx, 810, 1000, 1.0, RIV, "RIVAL")
    draw_arrow(ctx, 270, 1150, -0.1, 300, feathers=True, s=0.9)
    draw_arrow(ctx, 810, 1150, -0.1, 300, feathers=False, s=0.9, shaft=GOLDA)
    ctx.restore()
    label(ctx, "FEATHERS", 270, 300, pop(lt, 0.3), rgb=KID, size=50)
    label(ctx, "NO FEATHERS", 810, 300, pop(lt, 0.6), rgb=RIV, size=48)
    if T > 5.48:
        label(ctx, "BIG ARCHERY CONTEST", W / 2, 420, pop(lt, 5.48 - 3.20), rgb=YELLOW, size=46)


# 6.46 "His boss sees the arrow. Kid, it looks like a chicken."
def e3(ctx, lt, dur, T):
    P = pal(T)
    z = keyframes(lt, [(0, 1.0), (dur, 1.1)])
    blur_layer(ctx, lambda c: (camera(c, z, W / 2, 900), sky(c, T, P), ground(c, 1200, P)))
    ctx.save(); camera(ctx, z, W / 2, 900)
    draw_arrow(ctx, 680, 980, -0.35, 560, feathers=True)
    worker(ctx, 220, 760, 1.0, T, col=(0.55, 0.42, 0.30), boss=True, k=3,
           mood="shock" if T > 8.75 else "normal", tie=RED, hat_kind="none")
    ctx.restore()
    label(ctx, "BOSS", 220, 470, pop(lt, 0.2), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT LOOKS LIKE A CHICKEN!", W / 2, 300, pop(lt, 7.78 - 6.46), size=40)
    if T > 8.75:
        icon(ctx, "🐔", 760, 640, 220, pop(lt, 8.75 - 6.46))


# 9.21 "The other archer uses perfect, bare, polished arrows. Sleek. Fast. Everybody loves them."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 860)
    sky(ctx, T, P); ground(ctx, 1150, P)
    rays(ctx, 480, 880, T, col=WHITE, a=0.06)
    for k in range(3):
        draw_arrow(ctx, 380 + k * 110, 880, -math.pi / 2, 520, feathers=False, shaft=GOLDA, s=0.9)
    rrect(ctx, 300, 1080, 380, 90, 16); fill_ink(ctx, RED, 4)
    worker(ctx, 880, 880, 0.75, T, col=RIV, k=2, mood="feliz", hat=WHITE)
    ctx.restore()
    label(ctx, "RIVAL: NO FEATHERS", W / 2, 300, pop(lt, 0.3), rgb=RIV, size=48)
    if T > 12.41:
        label(ctx, "SLEEK. FAST.", W / 2, 420, pop(lt, 12.41 - 9.21), rgb=WHITE, size=46)
    if T > 13.72:
        for k in range(3):
            icon(ctx, "❤️", 260 + k * 280, 600 - 30 * math.sin(T * 3 + k), 100, pop(lt, 13.72 - 9.21 + 0.15 * k))


def field(ctx, T, P, z):
    ctx.save(); camera(ctx, z, W / 2, 860)
    sky(ctx, T, P); ground(ctx, 1000, P)
    ctx.restore()


# 14.52 "Then the contest."
def e5(ctx, lt, dur, T):
    P = pal(T)
    field(ctx, T, P, keyframes(lt, [(0, 1.0), (dur, 1.06)]))
    target(ctx, 880, 860, 130)
    ctx.rectangle(870, 990, 20, 200); fill_ink(ctx, WOOD, 3)
    worker(ctx, 200, 760, 0.8, T, col=RIV, k=2, mood="feliz", hat=WHITE, arm=0.8)
    worker(ctx, 420, 760, 0.8, T, col=KID, k=1, mood="normal", hat=YELLOW)
    label(ctx, "THE CONTEST", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=58)


# 15.64 "The bare arrow leaves the bow and starts wobbling. It flips sideways and misses the whole target."
def e6(ctx, lt, dur, T):
    P = pal(T)
    field(ctx, T, P, 1.0)
    target(ctx, 900, 820, 130)
    ctx.rectangle(890, 950, 20, 250); fill_ink(ctx, WOOD, 3)
    p = clamp((T - 16.1) / 3.6)
    x = 80 + 900 * p
    y = 820 - 380 * math.sin(p * math.pi * 0.9) * (0.4 + p)
    wob = 0.0
    if T > 17.29:
        wob = 0.5 * math.sin((T - 17.29) * 14) * min(1, (T - 17.29) / 0.7)
    if T > 18.11:
        wob = (T - 18.11) * 9.0
    draw_arrow(ctx, x, y, wob, 300, feathers=False, shaft=GOLDA)
    label(ctx, "RIVAL'S ARROW", W / 2, 260, pop(lt, 0.2), rgb=RIV, size=48)
    if T > 17.50:
        label(ctx, "WOBBLING", W / 2, 380, pop(lt, 17.50 - 15.64), rgb=WHITE, size=46)
    if T > 19.11:
        stamp(ctx, "MISS", W / 2, 1240, (T - 19.11) / 0.25, size=120)


# 20.27 "The kid's arrow flies straight into the bullseye."
def e7(ctx, lt, dur, T):
    P = pal(T)
    field(ctx, T, P, keyframes(lt, [(0, 1.0), (dur, 1.12)]))
    target(ctx, 820, 820, 160)
    ctx.rectangle(810, 980, 20, 250); fill_ink(ctx, WOOD, 3)
    p = ease(clamp((T - 20.5) / 1.6))
    x = 100 + (820 - 100 - 210) * p
    draw_arrow(ctx, x, 820, 0.0, 420, feathers=True)
    label(ctx, "THE KID'S ARROW", W / 2, 260, pop(lt, 0.2), rgb=KID, size=48)
    if T > 22.17:
        stamp(ctx, "BULLSEYE", W / 2, 1240, (T - 22.17) / 0.25, col=OKG, size=100)


# 22.61 "You see, any arrow that turns a little gets hit by the air. The feathers at the back catch that air
#        and push the tail back in line, so the tip always points forward."   (luz azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.06), (dur, 1.0)]), W / 2, 800); sky(ctx, T, P); ctx.restore()
    feathers = T > 25.41
    if not feathers:
        ang = 0.38 * ease(clamp((T - 23.3) / 0.8))
    else:
        ang = 0.38 * (1 - ease(clamp((T - 27.4) / 1.2)))
    draw_arrow(ctx, 540, 820, ang, 760, feathers=feathers, shaft=SHAFT if feathers else GOLDA)
    if T > 24.55:
        for k in range(5):   # el aire
            xx = 1150 - ((T * 600 + k * 170) % 900)
            ctx.new_path(); ctx.move_to(xx, 640 + k * 80); ctx.line_to(xx + 120, 640 + k * 80); stroke(ctx, (0.6, 0.85, 1.0), 8, 0.85)
    if not feathers:
        label(ctx, "TURNS A LITTLE", W / 2, 300, pop(lt, 23.76 - 22.61), rgb=WHITE, size=50)
        if T > 24.55:
            label(ctx, "AIR HITS IT", W / 2, 420, pop(lt, 24.55 - 22.61), rgb=(0.6, 0.85, 1.0), size=50)
    else:
        label(ctx, "FEATHERS CATCH THE AIR", W / 2, 300, pop(lt, 25.5 - 22.61), rgb=OKG, size=44)
        if T > 26.89:
            tx = 540 - 380 * math.cos(ang); ty = 820 - 380 * math.sin(ang)
            arrow(ctx, tx, ty - 260, tx, ty - 90, pop(lt, 26.89 - 22.61), rgb=OKG, w=14)
            label(ctx, "TAIL BACK IN LINE", W / 2, 420, pop(lt, 27.75 - 22.61) if T > 27.75 else 0, rgb=YELLOW, size=44)
        if T > 29.58:
            stamp(ctx, "TIP FORWARD", W / 2, 1220, (T - 29.58) / 0.25, col=OKG, size=86)


# 30.31 "Like a weather vane turning into the wind."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 820); sky(ctx, T, P); ctx.restore()
    house2(ctx, 540, 1300, 1.3)
    ctx.new_path(); ctx.move_to(540, 780); ctx.line_to(540, 780 + 0); ctx.line_to(540, 1300 - 520); stroke(ctx, INKC, 12)
    ctx.new_path(); ctx.move_to(540, 600); ctx.line_to(540, 790); stroke(ctx, INKC, 12)
    ang = 1.7 * (1 - ease(clamp((T - 30.9) / 0.9)))
    draw_arrow(ctx, 540, 600, ang, 420, feathers=True, s=0.9)
    for k in range(5):
        xx = 1150 - ((T * 600 + k * 230) % 1300)
        ctx.new_path(); ctx.move_to(xx, 480 + k * 60); ctx.line_to(xx + 130, 480 + k * 60); stroke(ctx, (0.6, 0.85, 1.0), 8, 0.8)
    label(ctx, "WEATHER VANE", W / 2, 300, pop(lt, 30.67 - 30.31), rgb=YELLOW, size=54)


# 31.99 "In other words, the feathers weren't silly. They were the aim."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.4, end=1.08, dur=dur), W / 2, 820)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    draw_arrow(ctx, 540, 820, -0.1, 760, feathers=True)
    ctx.restore()
    if T > 33.64:
        stamp(ctx, "NOT SILLY", W / 2, 320, (T - 33.64) / 0.25, size=96)
    if T > 34.86:
        stamp(ctx, "THE AIM", W / 2, 1240, (T - 34.86) / 0.25, col=OKG, size=120)


# 35.18 "That's why arrows have feathers on the back."
def e11(ctx, lt, dur, T):
    P = pal(T)
    field(ctx, T, P, keyframes(lt, [(0, 1.0), (dur, 1.1)]))
    target(ctx, 700, 820, 220)
    for k, (dy, a) in enumerate(((-30, 0.05), (40, -0.08), (0, 0.0))):
        if T > 35.4 + 0.25 * k:
            draw_arrow(ctx, 700 - 230, 820 + dy, a, 460, feathers=True, s=0.9)
    label(ctx, "EVERY ARROW", W / 2, 300, pop(lt, 35.60 - 35.18), rgb=YELLOW, size=56)
    if T > 36.10:
        label(ctx, "FEATHERS ON THE BACK", W / 2, 420, pop(lt, 36.10 - 35.18), rgb=OKG, size=46)


# 36.90 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, 0.0, dur, 1.1, 1.2)


ESCENAS = [(0.0, e1), (3.20, e2), (6.46, e3), (9.21, e4), (14.52, e5), (15.64, e6), (20.27, e7), (22.61, e8),
           (30.31, e9), (31.99, e10), (35.18, e11), (36.90, e12)]

SFX = [(0.1, "squish"), (0.35, "pop"), (0.65, "pop"), (0.95, "pop"), (1.24, "whoosh"), (1.4, "ding"), (3.15, "whoosh"),
       (3.5, "pop"), (3.8, "pop"), (5.48, "ding"), (6.4, "whoosh"), (7.78, "drum"), (8.75, "squish"), (9.15, "whoosh"),
       (12.41, "pop"), (13.72, "pop"), (14.45, "whoosh"), (14.8, "rise"), (15.6, "whoosh"), (16.1, "whoosh"),
       (17.5, "tick"), (19.11, "thud"), (20.2, "whoosh"), (20.5, "whoosh"), (22.1, "thud"), (22.17, "ding"),
       (22.55, "whoosh"), (24.55, "rise"), (26.89, "pop"), (29.58, "ding"), (30.25, "whoosh"), (31.95, "whoosh"),
       (33.64, "thud"), (34.86, "thud"), (35.1, "whoosh"), (35.4, "thud"), (35.65, "thud"), (35.9, "thud"),
       (36.85, "whoosh")]


def MINIATURA(ctx):
    T = 0.5
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ground(ctx, 1300, P)
    draw_arrow(ctx, 540, 1000, -0.1, 820, feathers=True, s=1.1)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY DO ARROWS", ("HAVE FEATHERS?", WHITE)], y=260, size=130)
    thumb_circle(ctx, 170, 1030, 200, 200)
