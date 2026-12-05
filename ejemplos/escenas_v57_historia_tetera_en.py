"""v57 (EN) formato «historia»: por qué silban las teteras
(el vapor sale por un primer agujerito y choca contra el segundo; el aire se arremolina y vibra cientos de veces
por segundo y esa vibración es el sonido; como soplar por encima de una botella)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.52, 38.39)   # "You see" -> "...top of a bottle."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
KET = (0.20, 0.62, 0.60)       # tetera del chico (verde azulado)
KETR = (0.85, 0.30, 0.28)      # tetera del rival
STEAM = (0.95, 0.96, 1.0)
KITCH = (0.96, 0.90, 0.78)
COUNTER = (0.55, 0.40, 0.30)
DRILLC = (0.95, 0.60, 0.15)


def kitchen(ctx, counter_y=1250):
    ctx.rectangle(-300, -300, W + 600, counter_y + 300); fill(ctx, KITCH)
    for y in range(140, counter_y, 140):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(KITCH, INKC, 0.08), 3)
    ctx.rectangle(-300, counter_y, W + 600, 1200); fill_ink(ctx, COUNTER, 5)


def stove(ctx, x, y, s, on=True, T=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -260, 0, 520, 60, 12); fill_ink(ctx, (0.25, 0.25, 0.30), 5)
    if on:
        for k in range(6):
            fl = 26 + 10 * math.sin(T * 12 + k)
            ctx.move_to(-150 + k * 60 - 18, 0); ctx.line_to(-150 + k * 60, -fl); ctx.line_to(-150 + k * 60 + 18, 0); ctx.close_path()
            fill(ctx, (0.30, 0.55, 1.0))
    ctx.restore()


def kettle(ctx, x, y, s, col=KET, holes=True, burnt=0.0, rot=0.0):
    """Tetera. (x, y) = centro de la base. Pitorro hacia la derecha con tapón-silbato."""
    c = mix(col, (0.12, 0.10, 0.10), burnt)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 200, 22, 0.3)
    ctx.move_to(170, -150); ctx.line_to(330, -300); ctx.line_to(360, -270); ctx.line_to(210, -100); ctx.close_path(); fill_ink(ctx, c, 5)
    rrect(ctx, 325, -335, 70, 60, 14); fill_ink(ctx, (0.80, 0.82, 0.88), 4)        # tapón silbato
    if holes:
        circle(ctx, 360, -320, 8); fill(ctx, INKC)
        circle(ctx, 360, -292, 8); fill(ctx, INKC)
    ctx.move_to(-200, 0); ctx.curve_to(-230, -200, -150, -330, 0, -330); ctx.curve_to(150, -330, 230, -200, 200, 0); ctx.close_path()
    fill_ink(ctx, c, 6)
    ellipse(ctx, -80, -220, 40, 70); fill(ctx, WHITE, 0.25)
    ctx.arc(0, -330, 140, math.pi, 2 * math.pi); stroke(ctx, INKC, 22); ctx.arc(0, -330, 140, math.pi, 2 * math.pi); stroke(ctx, (0.30, 0.28, 0.30), 14)
    circle(ctx, 0, -345, 26); fill_ink(ctx, (0.30, 0.28, 0.30), 4)
    ctx.restore()


def spout_tip(s, x, y):
    return x + 360 * s, y - 305 * s


def steam_jet(ctx, x, y, T, a=1.0, n=7, dx=1.0, length=320):
    for j in range(n):
        ph = (T * 1.3 + j / n) % 1.0
        circle(ctx, x + dx * length * ph * 0.7, y - length * ph, 18 + 40 * ph); fill(ctx, STEAM, a * 0.8 * (1 - ph))


def waves(ctx, x, y, T, a=1.0, n=3, r0=60, col=YELLOW):
    for k in range(n):
        ph = (T * 2.2 + k / n) % 1.0
        r = r0 + 160 * ph
        ctx.arc(x, y, r, -1.1, 0.3); stroke(ctx, col, 10 * a * (1 - ph) + 1)


def drill(ctx, x, y, s, rot=0.0):
    """Taladro de mano. (x, y) = punta de la broca."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(0, -6, 90, 12); fill_ink(ctx, (0.75, 0.77, 0.82), 3)
    rrect(ctx, 80, -45, 200, 90, 26); fill_ink(ctx, DRILLC, 5)
    rrect(ctx, 200, 30, 60, 140, 20); fill_ink(ctx, (0.25, 0.25, 0.30), 5)
    ctx.restore()


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 38, WHITE, shadow=False)
    ctx.restore()
    kettle(ctx, x - 90 * s, y - 130 * s, 0.33 * s, col=KET if col == KID else KETR, holes=(col == KID))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico taladra el tapón del pitorro de una tetera gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    kitchen(ctx)
    kettle(ctx, 290, 1250, 1.15, holes=True)
    sx, sy = spout_tip(1.15, 290, 1250)
    steam_jet(ctx, sx - 20, sy - 50, T, a=0.8, n=5, dx=-0.2, length=260)
    ph = 1 - abs((T * 2.2) % 2 - 1)
    for j in range(5):   # virutas de metal
        q = (T * 3 + j / 5) % 1.0
        circle(ctx, sx + 40 + 120 * q * math.cos(j * 1.3), sy - 60 * q + 160 * q * q, 7); fill(ctx, (0.85, 0.87, 0.92), 1 - q)
    worker(ctx, 920, 800, 1.05, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(850, 960); ctx.line_to(sx + 60 + 25 * ph + 230, sy + 70); stroke(ctx, INKC, 14)
    drill(ctx, sx + 60 + 25 * ph, sy, 1.0, rot=0.0)
    ctx.restore()


# 0.03 "This guy drilled two tiny holes in the spout of his kettle on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con silbato avisa ✓ / sin silbato, se quema en silencio ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        kitchen(ctx)
        stove(ctx, 270, 1250, 0.8, T=T); stove(ctx, 810, 1250, 0.8, T=T)
        kettle(ctx, 230, 1240, 0.75, holes=True)
        sx, sy = spout_tip(0.75, 230, 1240)
        steam_jet(ctx, sx, sy - 20, T, n=5, dx=0.3, length=220)
        waves(ctx, sx + 20, sy - 10, T)
        kettle(ctx, 770, 1240, 0.75, col=KETR, holes=False, burnt=0.7)
        for j in range(6):
            ph = (T * 0.6 + j / 6) % 1.0
            circle(ctx, 770 + 40 * math.sin(j * 2 + T), 960 - 380 * ph, 30 + 50 * ph); fill(ctx, (0.25, 0.25, 0.28), 0.7 * (1 - ph))
        ctx.restore()
        check(ctx, 270, 470, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 810, 470, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO KETTLES", ("WHISTLE?", WHITE)], T, t_fin=2.8, size=104)


# 3.97 "See, two shops are racing to sell the best kettle in town."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    shop(ctx, 280, 1200, 0.95, KID, "KID'S KETTLES")
    shop(ctx, 800, 1200, 0.95, RIV, "RIVAL KETTLES")
    ctx.restore()
    label(ctx, "BEST KETTLE", W / 2, 300, pop(lt, 5.96 - 3.97), rgb=YELLOW, size=56)


# 6.93 "His boss sees the holes. Kid, now it leaks steam."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen(ctx)
    kettle(ctx, 520, 1250, 1.0, holes=True)
    sx, sy = spout_tip(1.0, 520, 1250)
    worker(ctx, 170, 840, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.9 else "normal", look=1)
    if T > 7.9:
        thumb_circle(ctx, sx, sy, 75, 75)
    ctx.restore()
    label(ctx, "BOSS", 170, 600, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOW IT LEAKS STEAM!", W / 2, 330, pop(lt, 8.25 - 6.93), size=46)


# 9.86 "But the kid keeps drilling."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    kitchen(ctx)
    n = 1 + int(clamp((T - 9.9) / 1.0) * 2)
    for k in range(n):
        kettle(ctx, 150 + k * 260, 1250, 0.5, holes=True)
    worker(ctx, 920, 820, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.26 "The other shop makes a perfect kettle with a smooth, quiet spout. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen(ctx)
    kettle(ctx, 450, 1250, 1.1, col=KETR, holes=False)
    worker(ctx, 940, 740, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 14.62:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 600, 100, pop(lt, 14.7 - 11.26 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL SHOP", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "QUIET SPOUT", W / 2, 430, pop(lt, 13.78 - 11.26), rgb=YELLOW, size=50)


# 15.76 "Then people take them home. Day one, someone forgets the stove. Day five, a kettle boils dry.
#        By Sunday, every quiet kitchen smells like burnt metal."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 16.96 else (1 if T < 18.79 else (2 if T < 20.86 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen(ctx)
    stove(ctx, 440, 1250, 1.0, on=stage > 0, T=T)
    kettle(ctx, 440, 1240, 0.95, col=KETR, holes=False, burnt=(0, 0, 0.5, 1.0)[stage])
    if stage == 1:
        q = clamp((T - 17.0) / 1.5)
        worker(ctx, 820 + 250 * q, 820, 0.8, T, col=(0.55, 0.75, 0.45), k=5, mood="feliz", hat_kind="none")
    if stage >= 2:
        for j in range(7):
            ph = (T * 0.6 + j / 7) % 1.0
            circle(ctx, 440 + 60 * math.sin(j * 2 + T), 900 - 600 * ph, 40 + 70 * ph); fill(ctx, (0.25, 0.25, 0.28), (0.5 if stage == 2 else 0.8) * (1 - ph))
    if stage == 3:
        for k in range(3):
            y = 700 + 60 * k
            ctx.move_to(780, y)
            for i in range(6):
                ctx.line_to(800 + i * 30, y + 14 * math.sin(T * 6 + i))
            stroke(ctx, (0.35, 0.30, 0.25), 7)
    ctx.restore()
    if stage == 3:
        label(ctx, "BURNT", 440, 560, pop(lt, 23.0 - 15.76), rgb=RED, size=54)
    step = ("HOME", "DAY 1", "DAY 5", "SUN")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S KETTLE", step, col=RED)


# 23.70 "His boss checks the kid's kitchens. One loud whistle. Every kettle saved."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen(ctx)
    stove(ctx, 560, 1250, 1.0, T=T)
    kettle(ctx, 560, 1240, 0.95, holes=True)
    sx, sy = spout_tip(0.95, 560, 1240)
    if T > 25.42:
        steam_jet(ctx, sx, sy - 20, T, n=6, dx=0.3, length=260)
        waves(ctx, sx + 20, sy - 10, T, r0=70)
        text(ctx, "WHEEE!", sx - 60, sy - 260, 80, YELLOW)
    worker(ctx, 150, 840, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 25.4 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S KETTLE", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 26.44:
        label(ctx, "SAVED", 560, 1150 - 30, pop(lt, 26.44 - 23.70), rgb=OKG, size=56)


# 27.52 "You see, when water boils, steam rushes out through the first tiny hole and slams into the second.
#        The air swirls and shakes hundreds of times a second, and that shaking is the sound."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    # corte del silbato: dos placas horizontales con agujero, vapor entrando desde abajo
    rrect(ctx, 240, 640, 600, 620, 40); fill_ink(ctx, (0.80, 0.82, 0.88), 6)
    rrect(ctx, 280, 680, 520, 540, 30); fill(ctx, (0.18, 0.20, 0.30))
    for yy in (1080, 820):
        ctx.rectangle(280, yy, 210, 34); fill_ink(ctx, (0.80, 0.82, 0.88), 4)
        ctx.rectangle(590, yy, 210, 34); fill_ink(ctx, (0.80, 0.82, 0.88), 4)
    label(ctx, "HOLE 1", 935, 1097, pop(lt, 30.93 - 27.52), rgb=YELLOW, size=40)
    label(ctx, "HOLE 2", 935, 837, pop(lt, 32.14 - 27.52), rgb=YELLOW, size=40)
    go = T > 28.99
    if go:
        n = 10
        for j in range(n):
            ph = (T * 1.6 + j / n) % 1.0
            y = 1250 - 700 * ph
            x = 540 + (0 if y > 1080 else (50 * math.sin(T * 25 + j) if y > 850 else 30 * math.sin(T * 20 + j)))
            circle(ctx, x, y, 16); fill(ctx, STEAM, 0.9)
    if T > 32.98:   # remolinos entre las placas
        for k in range(2):
            cx = 450 + 180 * k
            for i in range(3):
                a0 = T * 12 * (1 if k else -1) + i * 2.1
                ctx.arc(cx, 960, 40 + 18 * i, a0, a0 + 2.0); stroke(ctx, (0.55, 0.85, 1.0), 7)
    if T > 33.62:
        waves(ctx, 820, 640, T, r0=50)
        label(ctx, "SOUND", W / 2, 320, pop(lt, 36.66 - 27.52), rgb=YELLOW, size=64)
    elif go:
        label(ctx, "STEAM", W / 2, 320, pop(lt, 29.0 - 27.52), rgb=WHITE, size=60)


# 36.80 "Like blowing across the top of a bottle."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    bx, by = 560, 1250
    ctx.move_to(bx - 130, by); ctx.line_to(bx - 130, by - 400); ctx.curve_to(bx - 130, by - 520, bx - 50, by - 560, bx - 50, by - 640)
    ctx.line_to(bx - 50, by - 760); ctx.line_to(bx + 50, by - 760); ctx.line_to(bx + 50, by - 640)
    ctx.curve_to(bx + 50, by - 560, bx + 130, by - 520, bx + 130, by - 400); ctx.line_to(bx + 130, by); ctx.close_path()
    fill_ink(ctx, (0.45, 0.75, 0.55), 6, 0.85)
    for j in range(6):   # soplido por encima de la boca
        ph = (T * 2 + j / 6) % 1.0
        circle(ctx, 200 + 500 * ph, by - 790 + 6 * math.sin(T * 30 + j), 12); fill(ctx, (0.75, 0.90, 1.0), 0.9)
    arrow(ctx, 180, by - 790, 380, by - 790, 1.0, rgb=(0.75, 0.90, 1.0), w=14)
    waves(ctx, bx + 80, by - 800, T, r0=50)
    label(ctx, "BLOW ACROSS", W / 2, 320, pop(lt, 0.2), rgb=YELLOW, size=56)


# 38.39 "In other words, the holes weren't a leak. They were a voice."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    kitchen(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    kettle(ctx, 360, 1300, 1.45, holes=True)
    sx, sy = spout_tip(1.45, 360, 1300)
    if T > 40.6:
        waves(ctx, sx + 20, sy, T, r0=70)
    ctx.restore()
    if T < 40.5:
        stamp(ctx, "LEAK?", W / 2, 330, (T - 39.94) / 0.25, col=RED, size=130)
    else:
        stamp(ctx, "A VOICE", W / 2, 330, (T - 40.74) / 0.25, col=OKG, size=130)


# 41.29 "That's why the kettle on your stove whistles."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    kitchen(ctx)
    stove(ctx, 480, 1250, 1.05, T=T)
    kettle(ctx, 480, 1240, 1.0, holes=True)
    sx, sy = spout_tip(1.0, 480, 1240)
    if T > 42.58:
        steam_jet(ctx, sx, sy - 20, T, n=6, dx=0.3, length=260)
        waves(ctx, sx + 20, sy - 10, T, r0=70)
        text(ctx, "WHEEE!", sx - 60, sy - 250, 80, YELLOW)
    ctx.restore()
    label(ctx, "YOUR STOVE", W / 2, 300, pop(lt, 42.29 - 41.29), rgb=YELLOW, size=54)


# 43.10 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.97, e2), (6.93, e3), (9.86, e4), (11.26, e5), (15.76, e6), (23.70, e7), (27.52, e8),
           (36.80, e9), (38.39, e10), (41.29, e11), (43.10, e12)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.2, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.9, "whoosh"),
       (5.96, "pop"), (7.9, "tick"), (8.25, "drum"), (10.1, "pop"), (10.6, "pop"), (11.2, "whoosh"), (13.78, "pop"),
       (14.7, "pop"), (15.7, "whoosh"), (17.0, "tick"), (18.79, "squish"), (20.86, "crack"), (23.65, "whoosh"),
       (25.42, "rise"), (26.44, "ding"), (27.45, "whoosh"), (29.0, "rise"), (30.93, "pop"), (32.14, "pop"),
       (33.62, "rise"), (36.75, "whoosh"), (37.3, "rise"), (38.35, "thud"), (39.94, "thud"), (40.74, "thud"),
       (41.25, "whoosh"), (42.58, "rise"), (43.05, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen(ctx, counter_y=1500)
    kettle(ctx, 330, 1500, 1.5, holes=True)
    sx, sy = spout_tip(1.5, 330, 1500)
    steam_jet(ctx, sx, sy - 30, 0.4, n=5, dx=0.2, length=240)
    thumb_circle(ctx, sx, sy, 90, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY DOES IT", ("WHISTLE?", WHITE)], y=260, size=160)
