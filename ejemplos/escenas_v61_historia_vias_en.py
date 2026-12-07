"""v61 (EN) formato «historia»: por qué las vías del tren van sobre piedras (balasto)
(las piedras angulosas encajan entre sí y reparten el peso del tren; el agua de lluvia se escurre por los huecos;
sin balasto la vía se hunde en el barro, se tuerce y se llena de hierbas)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.51, 34.03)   # "You see" -> "instead of mud."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ROCK = (0.62, 0.62, 0.66)
ROCK_D = (0.45, 0.45, 0.50)
DIRT = (0.60, 0.45, 0.30)
MUD = (0.38, 0.27, 0.18)
TIE = (0.45, 0.30, 0.18)
RAIL = (0.55, 0.57, 0.62)
GRASS = (0.45, 0.70, 0.35)
WATER = (0.40, 0.65, 1.0)

import random as _r
_g = _r.Random(7)
ROCKS = [(_g.uniform(-1.0, 1.0), _g.uniform(0.0, 5.5), _g.uniform(0.7, 1.3)) for _ in range(170)]
WEEDS = [(_g.uniform(-0.9, 0.9), _g.uniform(0.1, 4.0)) for _ in range(26)]


def P3(t, ybot, ytop):
    """t = profundidad (0 cerca, 6 lejos) -> (escala, y)."""
    s = 1.0 / (1.0 + 0.9 * t)
    return s, ytop + (ybot - ytop) * s


def track(ctx, cx, ybot, ytop, ballast=True, sink=0.0, weeds=0.0, mud=0.0, fill_frac=1.0, hw=520):
    """Vía en perspectiva hacia el horizonte. sink 0..1 = carriles hundidos y torcidos."""
    # lecho
    sb, yb = P3(0, ybot, ytop); sf, yf = P3(6, ybot, ytop)
    bw = hw * 1.55
    ctx.move_to(cx - bw * sb, yb + 40); ctx.line_to(cx + bw * sb, yb + 40); ctx.line_to(cx + bw * sf, yf); ctx.line_to(cx - bw * sf, yf); ctx.close_path()
    fill_ink(ctx, ROCK_D if ballast else DIRT, 5)
    if ballast:
        for u, t, k in ROCKS:
            if t / 5.5 > fill_frac:
                continue
            s, y = P3(t, ybot, ytop)
            ellipse(ctx, cx + u * bw * s, y, 26 * s * k, 16 * s * k); fill_ink(ctx, ROCK if k > 1 else mix(ROCK, WHITE, 0.2), 2.5 * s)
    if mud > 0:
        for i in range(5):
            s, y = P3(0.3 + i * 0.9, ybot, ytop)
            ellipse(ctx, cx + (0.6 if i % 2 else -0.5) * hw * s, y, 170 * s * mud, 45 * s * mud); fill(ctx, MUD)
    # traviesas
    for i in range(14):
        t = i * 0.42
        s, y = P3(t, ybot, ytop)
        dy = sink * 30 * s * math.sin(i * 1.7)
        rrect(ctx, cx - hw * 1.25 * s, y - 22 * s + dy, hw * 2.5 * s, 44 * s, 6 * s); fill_ink(ctx, TIE, 3 * s)
    # carriles
    for side in (-1, 1):
        for i in range(40):
            t0, t1 = i * 0.15, (i + 1) * 0.15
            s0, y0 = P3(t0, ybot, ytop); s1, y1 = P3(t1, ybot, ytop)
            b0 = sink * (60 * math.sin(t0 * 2.2) * s0); b1 = sink * (60 * math.sin(t1 * 2.2) * s1)
            d0 = sink * 30 * s0 * math.sin(t0 * 3.1 + side); d1 = sink * 30 * s1 * math.sin(t1 * 3.1 + side)
            ctx.move_to(cx + side * hw * s0 + b0, y0 + d0); ctx.line_to(cx + side * hw * s1 + b1, y1 + d1)
            stroke(ctx, RAIL, 22 * s0)
    if weeds > 0:
        for u, t in WEEDS:
            s, y = P3(t, ybot, ytop)
            h = 60 * s * weeds
            for j in range(3):
                ctx.move_to(cx + u * hw * 1.4 * s + (j - 1) * 10 * s, y); ctx.line_to(cx + u * hw * 1.4 * s + (j - 1) * 25 * s, y - h)
                stroke(ctx, GRASS, 7 * s)


def barrow(ctx, x, y, s, tilt):
    """Carretilla; tilt 0..1 = volcando hacia la izquierda."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.7 * tilt); ctx.scale(s, s)
    ctx.move_to(-230, -120); ctx.line_to(120, -120); ctx.line_to(80, 30); ctx.line_to(-170, 30); ctx.close_path()
    fill_ink(ctx, (0.85, 0.30, 0.25), 6)
    for k in range(6):
        ellipse(ctx, -180 + k * 55, -135 - 12 * (k % 2), 34, 22); fill_ink(ctx, ROCK, 3)
    ctx.move_to(100, -100); ctx.line_to(300, -40); stroke(ctx, WOOD, 16)
    circle(ctx, -110, 70, 50); fill_ink(ctx, INKC, 5); circle(ctx, -110, 70, 18); fill(ctx, (0.7, 0.7, 0.7))
    ctx.restore()


def sky_scene(ctx, T, P, ybot=1380, ytop=640):
    sky(ctx, T, P)
    ctx.rectangle(-200, ytop - 10, W + 400, 1400); fill(ctx, (0.55, 0.72, 0.42))   # campo
    hills = [(-100, 300), (300, 220), (700, 280), (1100, 240)]
    for hx, hr in hills:
        circle(ctx, hx, ytop + 60, hr); fill(ctx, (0.48, 0.66, 0.40))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico vuelca una carretilla de piedras bajo la vía (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky_scene(ctx, T, P)
    track(ctx, 420, 1380, 640, ballast=True, hw=440)
    ph = 1 - abs((T * 1.6) % 2 - 1)
    barrow(ctx, 760, 1050, 1.15, 0.55 + 0.35 * ph)
    for i in range(10):   # piedras cayendo
        f = (T * 1.4 + i / 10) % 1.0
        x = 560 - 60 * f + 25 * math.sin(i * 2.1)
        y = 930 + 330 * f * f
        ellipse(ctx, x, y, 28, 18); fill_ink(ctx, ROCK, 3)
    worker(ctx, 960, 720, 1.1, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.restore()


# 0.03 "This guy dumped piles of sharp rocks under his train tracks on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con piedras recta ✓ / sobre tierra hundida ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 950); sky(ctx, T, P)
        ctx.rectangle(-200, 640, W + 400, 1400); fill(ctx, (0.55, 0.72, 0.42))
        ctx.restore()
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, 1920); ctx.clip()
        track(ctx, 270, 1350, 700, ballast=True, hw=230); ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, 1920); ctx.clip()
        track(ctx, 810, 1350, 700, ballast=False, sink=1.0, mud=1.0, weeds=1.0, hw=230); ctx.restore()
        ctx.rectangle(W / 2 - 6, 600, 12, 800); fill(ctx, WHITE)
        check(ctx, 270, 560, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 810, 560, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY ARE THERE", ("ROCKS ON TRACKS?", WHITE)], T, t_fin=2.7, size=96)


# 3.79 "See, two crews are racing to build a railroad."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky_scene(ctx, T, P)
    k = clamp((T - 3.8) / 2.2)
    ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, 1920); ctx.clip()
    track(ctx, 270, 1350, 700, ballast=True, hw=230, fill_frac=0.3 + 0.7 * k); ctx.restore()
    ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, 1920); ctx.clip()
    track(ctx, 810, 1350, 700, ballast=False, hw=230); ctx.restore()
    worker(ctx, 150, 960, 0.6, T, col=KID, k=1, mood="feliz", hat=YELLOW, hat_kind="none")
    worker(ctx, 930, 960, 0.6, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95), hat_kind="none")
    ctx.restore()
    label(ctx, "KID'S CREW", 270, 470, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=44)
    label(ctx, "RIVAL CREW", 810, 470, pop(lt, 0.35), rgb=RED, size=44)
    label(ctx, "RACE TO THE CITY", W / 2, 320, pop(lt, 5.60 - 3.79), rgb=YELLOW, size=54)


# 6.01 "His boss sees the rocks. Kid, trains need smooth ground."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky_scene(ctx, T, P)
    track(ctx, 620, 1380, 640, ballast=True, hw=380)
    worker(ctx, 170, 820, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.93 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 170, 620, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 6.93:
        thumb_circle(ctx, 620, 1240, 300, 110)
    bubble(ctx, "KID, TRAINS NEED SMOOTH GROUND!", W / 2, 330, pop(lt, 7.49 - 6.01), size=44)


# 9.35 "But the kid keeps dumping."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky_scene(ctx, T, P)
    track(ctx, 420, 1380, 640, ballast=True, hw=440, fill_frac=0.4 + 0.6 * clamp((T - 9.4) / 1.2))
    ph = 1 - abs((T * 2.2) % 2 - 1)
    barrow(ctx, 760, 1050, 1.0, 0.5 + 0.4 * ph)
    worker(ctx, 960, 740, 1.0, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.67 "The other crew lays its tracks on flat, perfect dirt. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky_scene(ctx, T, P)
    track(ctx, W / 2, 1380, 640, ballast=False, hw=420)
    worker(ctx, 930, 760, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.29:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 560, 100, pop(lt, 13.35 - 10.67 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "FLAT DIRT", W / 2, 440, pop(lt, 12.40 - 10.67), rgb=YELLOW, size=54)


def train(ctx, x, y, s, rock=0.0):
    """Locomotora vista de frente."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rock); ctx.scale(s, s)
    rrect(ctx, -170, -380, 340, 360, 30); fill_ink(ctx, (0.20, 0.30, 0.55), 6)
    rrect(ctx, -130, -340, 260, 120, 16); fill_ink(ctx, (0.75, 0.88, 1.0), 5)
    circle(ctx, 0, -150, 40); fill_ink(ctx, YELLOW, 5)
    rrect(ctx, -200, -40, 400, 50, 10); fill_ink(ctx, (0.25, 0.25, 0.30), 5)
    rrect(ctx, -150, -470, 60, 90, 10); fill_ink(ctx, (0.25, 0.25, 0.30), 5)
    ctx.restore()


# 14.35 "Then the rain comes. Train one, a little wobble. Train ten, the rails start sinking.
#        By spring, the tracks are bent, buried in mud, and covered in weeds."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 15.70 else (1 if T < 17.10 else (2 if T < 18.96 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky_scene(ctx, T, P)
    ctx.set_source_rgba(0.1, 0.15, 0.3, 0.25); ctx.paint()
    sink = (0.0, 0.2, 0.55, 1.0)[stage]
    mud = (0.4, 0.6, 0.8, 1.0)[stage]
    weeds = 0.0 if T < 21.61 else ease(clamp((T - 21.61) / 0.5))
    track(ctx, W / 2, 1380, 640, ballast=False, sink=sink, mud=mud, weeds=weeds, hw=420)
    if stage in (1, 2):
        train(ctx, W / 2, 1000, 0.75, rock=(0.05 if stage == 1 else 0.10) * math.sin(T * 12))
    rain(ctx, T, 0.8)
    ctx.restore()
    if T > 20.20:
        label(ctx, "BENT", 280, 600, pop(lt, 20.20 - 14.35), rgb=RED, size=52)
    if T > 21.14:
        label(ctx, "MUD", 540, 520, pop(lt, 21.14 - 14.35), rgb=RED, size=52)
    if T > 22.07:
        label(ctx, "WEEDS", 800, 600, pop(lt, 22.07 - 14.35), rgb=RED, size=52)
    step = ("RAIN", "TRAIN 1", "TRAIN 10", "SPRING")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S TRACK", step, col=RED)


# 22.54 "His boss checks the kid's railroad. Straight. Dry. Solid."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky_scene(ctx, T, P)
    track(ctx, 600, 1380, 640, ballast=True, hw=380)
    worker(ctx, 150, 820, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 23.9 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S TRACK", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "STRAIGHT", 420, 560, pop(lt, 24.12 - 22.54), rgb=OKG, size=50)
    label(ctx, "DRY", 700, 470, pop(lt, 24.55 - 22.54), rgb=OKG, size=50)
    label(ctx, "SOLID", 860, 600, pop(lt, 25.23 - 22.54), rgb=OKG, size=50)


# 25.51 "You see, a train weighs more than a hundred elephants."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    train(ctx, W / 2, 900 if T < 26.9 else 820, 1.0 if T < 26.9 else 0.7)
    if T > 26.9:
        icon(ctx, "🐘", 330, 1150, 260, pop(lt, 27.05 - 25.51))
        n = int(clamp((T - 27.05) / 0.7) * 100)
        text(ctx, "× %d" % n, 720, 1150, 130, YELLOW)
        label(ctx, "100 ELEPHANTS", W / 2, 330, pop(lt, 27.43 - 25.51), rgb=YELLOW, size=58)
    else:
        label(ctx, "A TRAIN", W / 2, 330, pop(lt, 0.3), rgb=YELLOW, size=58)


def section(ctx, T, gaps_water=0.0, spread=0.0):
    """Corte lateral: carril + traviesa sobre un lecho de piedras."""
    ctx.rectangle(80, 1000, 920, 330); fill_ink(ctx, DIRT, 5)        # suelo
    g = _r.Random(3)
    for j in range(5):
        for i in range(13):
            x = 110 + i * 72 + (36 if j % 2 else 0) + g.uniform(-8, 8)
            y = 780 + j * 52 + g.uniform(-6, 6)
            ctx.save(); ctx.translate(x, y); ctx.rotate(g.uniform(-0.5, 0.5))
            ctx.move_to(-34, 0); ctx.line_to(-10, -26); ctx.line_to(30, -18); ctx.line_to(36, 10); ctx.line_to(-4, 26); ctx.close_path()
            fill_ink(ctx, ROCK if (i + j) % 2 else mix(ROCK, WHITE, 0.2), 3)
            ctx.restore()
    rrect(ctx, 200, 700, 680, 60, 10); fill_ink(ctx, TIE, 5)             # traviesa
    rrect(ctx, 470, 620, 140, 80, 10); fill_ink(ctx, RAIL, 5)           # carril
    if spread > 0:
        a = clamp(spread)
        arrow(ctx, 540, 450, 540, 640, a, rgb=YELLOW, w=18)
        for dx in (-330, -160, 160, 330):
            arrow(ctx, 540, 770, 540 + dx, 1010, a, rgb=YELLOW, w=12)
    if gaps_water > 0:
        for k in range(14):
            f = (T * 0.8 + k / 14) % 1.0
            x = 140 + (k * 67) % 820
            y = 560 + 520 * f
            ctx.move_to(x, y - 16); ctx.curve_to(x + 12, y, x + 12, y + 12, x, y + 12); ctx.curve_to(x - 12, y + 12, x - 12, y, x, y - 16)
            fill(ctx, WATER, 0.9 * gaps_water)


# 28.16 "Sharp rocks lock together and spread that weight out, and rain drains right through the gaps."  (azul)
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.06), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    section(ctx, T, gaps_water=clamp((T - 30.85) / 0.3), spread=clamp((T - 29.57) / 0.4))
    label(ctx, "SHARP ROCKS LOCK", W / 2, 330, pop(lt, 0.2), rgb=YELLOW, size=54)
    if T > 29.57:
        label(ctx, "WEIGHT SPREADS", W / 2, 440, pop(lt, 29.57 - 28.16), rgb=YELLOW, size=50)
    if T > 31.07:
        label(ctx, "RAIN DRAINS", W / 2, 1240, pop(lt, 31.07 - 28.16), rgb=WATER, size=54)


# 32.39 "Like walking on gravel instead of mud."  (azul)
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    rrect(ctx, 80, 900, 440, 300, 20); fill_ink(ctx, ROCK_D, 5)
    g = _r.Random(5)
    for i in range(30):
        ellipse(ctx, 110 + g.uniform(0, 380), 920 + g.uniform(0, 260), 22, 14); fill_ink(ctx, ROCK, 2)
    rrect(ctx, 560, 900, 440, 300, 20); fill_ink(ctx, MUD, 5)
    sinkb = 60 * ease(clamp((T - 33.3) / 0.5))
    icon(ctx, "🥾", 300, 840, 170, 1.0)
    icon(ctx, "🥾", 780, 840 + sinkb, 170, 1.0)
    ctx.rectangle(560, 930, 440, 40); fill(ctx, MUD)
    check(ctx, 300, 600, 1.8, pop(lt, 32.93 - 32.39), ok=True)
    check(ctx, 780, 600, 1.8, pop(lt, 33.74 - 32.39), ok=False)
    label(ctx, "GRAVEL", 300, 1270, pop(lt, 32.93 - 32.39), rgb=OKG, size=50)
    label(ctx, "MUD", 780, 1270, pop(lt, 33.74 - 32.39), rgb=RED, size=50)


# 34.03 "In other words, the rocks weren't a mess. They were the foundation."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky_scene(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    track(ctx, W / 2, 1380, 640, ballast=True, hw=460)
    ctx.restore()
    if T < 35.9:
        stamp(ctx, "A MESS?", W / 2, 330, (T - 35.45) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "FOUNDATION", W / 2, 330, (T - 36.19) / 0.25, col=OKG, size=110)


# 36.95 "That's why every train track sits on a bed of rocks."
def e12(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky_scene(ctx, T, P)
    track(ctx, W / 2, 1380, 640, ballast=True, hw=420)
    train(ctx, W / 2, 760, 0.35)
    ctx.restore()
    label(ctx, "EVERY TRAIN TRACK", W / 2, 300, pop(lt, 37.45 - 36.95), rgb=YELLOW, size=54)
    if T > 38.81:
        arrow(ctx, 980, 600, 860, 1150, clamp((T - 38.81) / 0.25), rgb=YELLOW, w=14)


# 39.47 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.79, e2), (6.01, e3), (9.35, e4), (10.67, e5), (14.35, e6), (22.54, e7), (25.51, e8),
           (28.16, e9), (32.39, e10), (34.03, e11), (36.95, e12), (39.47, e13)]

SFX = [(0.3, "thud"), (0.9, "thud"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "crack"), (3.75, "whoosh"), (5.60, "pop"),
       (6.93, "tick"), (7.49, "drum"), (9.6, "thud"), (10.1, "thud"), (10.6, "whoosh"), (12.40, "pop"), (13.35, "pop"),
       (14.3, "whoosh"), (15.70, "squish"), (17.10, "crack"), (18.96, "thud"), (21.14, "squish"), (22.5, "whoosh"),
       (24.12, "ding"), (24.55, "ding"), (25.23, "ding"), (25.45, "whoosh"), (27.43, "pop"), (28.1, "whoosh"),
       (29.57, "rise"), (30.85, "pop"), (32.35, "whoosh"), (32.93, "ding"), (33.74, "squish"), (34.0, "thud"),
       (36.19, "thud"), (36.9, "whoosh"), (38.81, "pop"), (39.45, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky_scene(ctx, T, P, ybot=1650, ytop=820)
    track(ctx, W / 2, 1650, 820, ballast=True, hw=520)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("ROCKS?", WHITE)], y=260, size=175)
    thumb_circle(ctx, W / 2 - 150, 1450, 170, 90)
