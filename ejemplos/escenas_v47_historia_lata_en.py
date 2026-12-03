"""v47 (EN) formato «historia»: por qué el fondo de las latas de refresco es curvo hacia dentro
(la cúpula reparte la presión del gas, ~90 psi, como un arco o la cáscara de un huevo; un fondo plano se abomba y la lata cojea)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.62, 36.0)   # "You see" -> "in your hand."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ALU = (0.80, 0.82, 0.88)
ALUD = (0.58, 0.60, 0.68)
CANK = (0.20, 0.55, 0.95)
CANR = (0.92, 0.28, 0.28)
SHELF = (0.62, 0.42, 0.26)


def can(ctx, x, y, s, dome=True, bulge=0.0, rot=0.0, col=CANK, upside=False, txt="FIZZ"):
    """Lata de pie. (x, y) = centro del fondo. dome: fondo curvo hacia dentro. bulge 0..1: fondo plano abombado."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s * (-1 if upside else 1))
    # cuerpo
    ctx.move_to(-110, -40); ctx.line_to(-110, -330); ctx.line_to(-90, -360); ctx.line_to(90, -360); ctx.line_to(110, -330)
    ctx.line_to(110, -40)
    if dome:
        ctx.line_to(80, 0); ctx.line_to(-80, 0)
    else:
        ctx.curve_to(110, 0 + 40 * bulge, -110, 0 + 40 * bulge, -110, -40) if bulge > 0 else (ctx.line_to(110, 0), ctx.line_to(-110, 0))
    ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.rectangle(-110, -300, 220, 70); fill(ctx, WHITE, 0.9)
    if not upside:
        text(ctx, txt, 0, -265, 44, col, shadow=False)
    ctx.move_to(-75, -320); ctx.line_to(-75, -60); stroke(ctx, WHITE, 10, 0.35)
    rrect(ctx, -92, -372, 184, 20, 8); fill_ink(ctx, ALU, 4)
    if dome:   # cúpula vista por dentro (línea discontinua)
        ctx.set_dash([10, 8]); ctx.new_path(); ctx.move_to(-80, 0); ctx.curve_to(-60, -70, 60, -70, 80, 0); stroke(ctx, INKC, 4); ctx.set_dash([])
    ctx.restore()


def can_bottom_view(ctx, x, y, s, dome=True, T=0.0):
    """Fondo de la lata visto desde abajo: anillo + cúpula."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    circle(ctx, 0, 0, 200); fill_ink(ctx, ALU, 6)
    circle(ctx, 0, 0, 160); fill_ink(ctx, ALUD if dome else ALU, 4)
    if dome:
        ctx.set_source(vgrad(ctx, 0, -150, 0, 150, [(0, (0.92, 0.93, 0.96)), (1, (0.45, 0.47, 0.55))])); circle(ctx, 0, 0, 150); ctx.fill()
        circle(ctx, -40, -50, 40); fill(ctx, WHITE, 0.5)
    ctx.restore()


def hammer(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-10, 0, 20, 200); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -60, -30, 120, 50, 10); fill_ink(ctx, (0.45, 0.47, 0.55), 4)
    ctx.restore()


def factory_bg(ctx, T, P):
    sky(ctx, T, P); ground(ctx, 1250, P, col=mix((0.62, 0.62, 0.68), (0.20, 0.22, 0.38), luz(T)))
    ctx.rectangle(-800, 1250, W + 1600, 30); fill(ctx, INKC, 0.25)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico martillea una cúpula en el fondo de una lata gigante boca abajo (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    factory_bg(ctx, T, P)
    can(ctx, 470, 760, 1.6, dome=True, upside=True, col=CANK)
    ph = (T * 2.2) % 1.0
    rot = -0.9 + 1.1 * (ph if ph < 0.7 else (1 - ph) / 0.3 * 0.7)
    worker(ctx, 860, 850, 0.9, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8)
    hammer(ctx, 690, 720, 1.1, -rot - 1.2)
    if ph > 0.66 and ph < 0.8:
        for k in range(6):
            a = k * math.pi / 3
            ctx.move_to(560 + 40 * math.cos(a), 760 + 40 * math.sin(a)); ctx.line_to(560 + 80 * math.cos(a), 760 + 80 * math.sin(a))
            stroke(ctx, YELLOW, 8)
    ctx.restore()


# 0.03 "This guy dented the bottom of every soda can on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: cúpula = de pie ✓ / plano = abombada y cojea ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); factory_bg(ctx, T, P); ctx.restore()
        can(ctx, 300, 1250, 1.3, dome=True, col=CANK)
        can(ctx, 780, 1250, 1.3, dome=False, bulge=1.0, rot=0.18 * math.sin(T * 7), col=CANR)
        check(ctx, 300, 640, 0.85, pop(lt, 1.85), ok=True)
        check(ctx, 780, 640, 0.85, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY IS YOUR SODA CAN", ("CURVED UNDERNEATH?", WHITE)], T, t_fin=3.0, size=90)


# 3.42 "See, two factories are racing to make the first soda can."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1150, P)
    for fx, col in ((280, KID), (800, RIV)):
        ctx.rectangle(fx - 200, 750, 400, 400); fill_ink(ctx, (0.80, 0.74, 0.66), 5)
        for k in range(3):
            ctx.move_to(fx - 200 + k * 133, 750); ctx.line_to(fx - 133 + k * 133, 650); ctx.line_to(fx - 67 + k * 133, 750); fill_ink(ctx, (0.65, 0.58, 0.52), 4)
        ctx.rectangle(fx + 110, 540, 50, 140); fill_ink(ctx, (0.55, 0.48, 0.45), 4)
        for k in range(3):
            circle(ctx, fx + 135 + 20 * math.sin(T + k), 500 - k * 50 - 20 * ((T * 0.6) % 1), 26 + k * 6); fill(ctx, WHITE, 0.6)
        worker(ctx, fx, 1000, 0.5, T, col=col, k=int(fx), hat=YELLOW if col == KID else (0.95, 0.95, 0.95))
    ctx.restore()
    label(ctx, "THE KID'S FACTORY", 280, 1290, pop(lt, 0.3), rgb=(0.35, 0.60, 1.0), size=34)
    label(ctx, "RIVAL FACTORY", 800, 1290, pop(lt, 0.55), rgb=RED, size=34)
    label(ctx, "FIRST SODA CAN", W / 2, 300, pop(lt, 5.49 - 3.42), rgb=YELLOW, size=56)


# 6.26 "His boss sees him hammering a dome into the bottom. Kid, you're wasting space."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx, T, P)
    can(ctx, 560, 820, 1.25, dome=True, upside=True, col=CANK)
    ph = (T * 2.2) % 1.0
    worker(ctx, 900, 900, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8)
    hammer(ctx, 740, 790, 1.0, -1.6 + 0.6 * math.sin(ph * math.pi * 2))
    worker(ctx, 170, 930, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.2 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 170, 620, pop(lt, 0.3), rgb=GOLD, size=42)
    label(ctx, "DOME", 560, 1020, pop(lt, 7.64 - 6.26), rgb=YELLOW, size=50)
    bubble(ctx, "KID, YOU'RE WASTING SPACE!", W / 2, 330, pop(lt, 8.74 - 6.26), size=44)


# 10.29 "But the kid keeps going."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    factory_bg(ctx, T, P)
    n = 1 + int(clamp((T - 10.3) / 1.2) * 4)
    for k in range(n):
        can(ctx, 170 + k * 190, 1250, 0.8, dome=True, col=CANK)
    worker(ctx, 940, 880, 0.75, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.62 "The other factory makes theirs perfectly flat. Neat and full to the top. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx, T, P)
    for k in range(4):
        can(ctx, 170 + k * 230, 1250, 0.9, dome=False, col=CANR, txt="POP")
    worker(ctx, 930, 600, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz")
    if T > 15.36:
        for k in range(3):
            icon(ctx, "❤️", 300 + k * 240, 560, 100, pop(lt, 15.4 - 11.62 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL FACTORY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECTLY FLAT", W / 2, 1320, pop(lt, 13.14 - 11.62), rgb=YELLOW, size=50)
    if T > 14.6:
        label(ctx, "FULL TO THE TOP", W / 2, 440, pop(lt, 14.64 - 11.62), rgb=OKG, size=44)


# 16.49 "Then the trucks hit the road. Mile one, the flat bottoms bulge. Mile ten, the cans start rocking.
#        By the store, they're popping open on the shelf."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 17.81 else (1 if T < 19.81 else (2 if T < 21.86 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    if stage < 3:
        sky(ctx, T, P); ground(ctx, 1200, P, col=(0.36, 0.36, 0.42))
        for k in range(5):
            xx = (k * 300 - T * 500) % 1500 - 200
            ctx.rectangle(xx, 1300, 120, 20); fill(ctx, YELLOW)
        bump = 8 * math.sin(T * 25)
        ctx.save(); ctx.translate(0, bump)
        rrect(ctx, 80, 820, 700, 360, 20); fill_ink(ctx, WHITE, 5)
        rrect(ctx, 780, 920, 220, 260, 30); fill_ink(ctx, CANR, 5)
        rrect(ctx, 830, 950, 120, 90, 14); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
        for k in range(4):
            can(ctx, 170 + k * 170, 1150, 0.75, dome=False, bulge=(0.0, 0.6, 1.0)[stage],
                rot=(0.16 * math.sin(T * 9 + k) if stage == 2 else 0.0), col=CANR, txt="POP")
        ctx.restore()
        for wx in (220, 640, 900):
            circle(ctx, wx, 1200, 60); fill_ink(ctx, INKC, 4); circle(ctx, wx, 1200, 25); fill(ctx, ALU)
    else:
        sky(ctx, T, P, sun=False)
        ctx.rectangle(-800, 0, W + 1600, H); fill(ctx, (0.92, 0.88, 0.80))
        for sy in (900, 1300):
            ctx.rectangle(40, sy, 1000, 40); fill_ink(ctx, SHELF, 4)
        for k in range(4):
            open_ = T > 22.77 + 0.2 * k
            can(ctx, 180 + k * 240, 900, 0.85, dome=False, bulge=1.0, rot=0.2 * math.sin(T * 8 + k), col=CANR, txt="POP")
            if open_:
                for j in range(6):
                    ph = (T * 2 + j / 6 + k * 0.3) % 1.0
                    circle(ctx, 180 + k * 240 + 50 * math.sin(j * 2.3) * ph, 560 - 260 * ph, 16 * (1 - ph) + 4); fill(ctx, (0.75, 0.50, 0.25), 0.8)
    ctx.restore()
    step = ("ON THE ROAD", "MILE 1", "MILE 10", "THE STORE")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S CANS", step, col=RED)


# 24.11 "His boss checks the kid's cans. Every single one is standing."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.rectangle(-800, 0, W + 1600, H); fill(ctx, (0.92, 0.88, 0.80))
    ctx.rectangle(40, 1100, 1000, 40); fill_ink(ctx, SHELF, 4)
    for k in range(4):
        can(ctx, 340 + k * 200, 1100, 0.8, dome=True, col=CANK)
    worker(ctx, 120, 830, 0.75, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 25.5 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S CANS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 27.0:
        check(ctx, 640, 560, 1.0, pop(lt, 27.1 - 24.11), ok=True)


# 27.62 "You see, the gas pushes on every inch of the can. A flat bottom bends, but a dome spreads the push around, like an arch."
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    if T < 30.34:   # lata en corte con flechas de presión
        ctx.save(); ctx.translate(W / 2, 1150); ctx.scale(1.6, 1.6)
        ctx.rectangle(-150, -480, 300, 480); fill_ink(ctx, (0.55, 0.35, 0.20), 6)
        rng = np.random.default_rng(2)
        for k in range(30):
            circle(ctx, rng.uniform(-130, 130), -((rng.uniform(0, 1) + T * 0.3) % 1.0) * 470, 8); fill(ctx, WHITE, 0.6)
        ctx.restore()
        a = pop(lt, 28.61 - 27.62)
        for ang in range(0, 360, 45):
            r = math.radians(ang)
            cx, cy = W / 2, 770
            arrow(ctx, cx + 80 * math.cos(r), cy + 80 * math.sin(r), cx + 300 * math.cos(r), cy + 300 * math.sin(r), a, rgb=YELLOW, w=10)
        label(ctx, "GAS PUSHES", W / 2, 300, pop(lt, 28.16 - 27.62), rgb=YELLOW, size=58)
    else:
        # izquierda: fondo plano que se dobla; derecha: cúpula que reparte
        bend = ease(clamp((T - 30.9) / 0.5))
        ctx.move_to(100, 900); ctx.line_to(100, 700); ctx.move_to(460, 900); ctx.line_to(460, 700); stroke(ctx, INKC, 14)
        ctx.move_to(100, 900); ctx.curve_to(200, 900 + 110 * bend, 360, 900 + 110 * bend, 460, 900); stroke(ctx, CANR, 16)
        for k in range(4):
            arrow(ctx, 150 + k * 90, 760, 150 + k * 90, 880 + 60 * bend, 1.0, rgb=YELLOW, w=8)
        check(ctx, 280, 1180, 0.7, pop(lt, 31.05 - 27.62), ok=False)
        label(ctx, "FLAT", 280, 560, 1.0, rgb=RED, size=48)
        if T > 31.76:
            a = pop(lt, 31.86 - 27.62)
            ctx.move_to(620, 700); ctx.line_to(620, 900); ctx.move_to(980, 700); ctx.line_to(980, 900); stroke(ctx, INKC, 14, a)
            ctx.move_to(620, 900); ctx.curve_to(700, 760, 900, 760, 980, 900); stroke(ctx, CANK, 16, a)
            sp = clamp((T - 32.24) / 0.6)
            for k in range(4):
                u = 0.15 + 0.23 * k
                px = 620 + 360 * u
                py = 900 - 4 * 105 * u * (1 - u)
                arrow(ctx, px, py - 130, px, py - 20, a, rgb=YELLOW, w=8)
            if sp > 0:
                arrow(ctx, 800, 800, 640, 890, sp, rgb=OKG, w=10); arrow(ctx, 800, 800, 960, 890, sp, rgb=OKG, w=10)
            check(ctx, 800, 1180, 0.7, pop(lt, 32.73 - 27.62), ok=True)
            label(ctx, "DOME", 800, 560, a, rgb=OKG, size=48)
        if T > 33.48:   # arco de piedra
            a = pop(lt, 33.6 - 27.62)
            ctx.save(); ctx.translate(W / 2, 330); ctx.scale(0.55 * a, 0.55 * a)
            ctx.new_path(); ctx.arc(0, 120, 220, math.pi, 0); ctx.arc_negative(0, 120, 130, 0, math.pi); ctx.close_path(); fill_ink(ctx, STONE, 6)
            ctx.restore()


# 34.10 "Like an egg you can't crush in your hand."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    sq = 0.5 + 0.5 * math.sin(T * 6)
    # mano (palma + dedos) apretando un huevo
    ctx.save(); ctx.translate(W / 2, 900)
    for k in range(4):
        rrect(ctx, -330 + 12 * sq, -170 + k * 90, 190, 76, 36); fill_ink(ctx, (0.98, 0.80, 0.66), 5)
        rrect(ctx, 140 - 12 * sq, -170 + k * 90, 190, 76, 36); fill_ink(ctx, (0.98, 0.80, 0.66), 5)
    ctx.save(); ctx.scale(1, 1.3); circle(ctx, 0, 0, 160); ctx.restore(); fill_ink(ctx, (1.0, 0.97, 0.90), 6)
    circle(ctx, -50, -80, 35); fill(ctx, WHITE, 0.8)
    ctx.restore()
    for k in range(2):
        arrow(ctx, 60 if k == 0 else 1020, 900, 300 if k == 0 else 780, 900, 1.0, rgb=RED, w=12)
    label(ctx, "SQUEEZE", W / 2, 300, pop(lt, 34.85 - 34.10), rgb=RED, size=56)
    check(ctx, W / 2, 1270, 0.9, pop(lt, 35.4 - 34.10), ok=True)


# 36.10 "In other words, the dent wasn't a mistake. It was armor."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    can_bottom_view(ctx, W / 2, 950, 1.9, dome=True, T=T)
    ctx.restore()
    stamp(ctx, "ARMOR", W / 2, 320, (T - 38.81) / 0.25, col=OKG, size=130)


# 39.31 "That's why the bottom of your soda can curves in."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P)
    can(ctx, W / 2, 700, 1.4, dome=True, upside=True, col=CANK)
    ctx.restore()
    label(ctx, "YOUR SODA CAN", W / 2, 300, pop(lt, 40.11 - 39.31), rgb=YELLOW, size=54)
    if T > 40.86:
        arrow(ctx, 200, 950, 420, 740, clamp((T - 40.86) / 0.3), rgb=YELLOW, w=12)
        arrow(ctx, 880, 950, 660, 740, clamp((T - 40.95) / 0.3), rgb=YELLOW, w=12)


# 41.45 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.42, e2), (6.26, e3), (10.29, e4), (11.62, e5), (16.49, e6), (24.11, e7), (27.62, e8),
           (34.10, e9), (36.10, e10), (39.31, e11), (41.45, e12)]

SFX = [(0.25, "tick"), (0.7, "tick"), (1.7, "thud"), (1.85, "ding"), (2.05, "crack"), (3.4, "whoosh"), (7.2, "tick"),
       (8.74, "drum"), (10.5, "pop"), (11.0, "pop"), (11.6, "whoosh"), (13.6, "ding"), (15.4, "pop"), (16.45, "whoosh"),
       (18.85, "squish"), (20.1, "thud"), (22.77, "pop"), (23.0, "pop"), (23.3, "pop"), (24.1, "whoosh"), (27.1, "ding"),
       (27.6, "whoosh"), (30.9, "crack"), (32.3, "ding"), (33.6, "thud"), (34.1, "whoosh"), (35.4, "ding"), (36.05, "thud"),
       (38.81, "thud"), (39.3, "whoosh"), (40.9, "pop"), (41.4, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P)
    can(ctx, W / 2, 1000, 1.8, dome=True, upside=True, col=CANK)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY IS IT", ("CURVED IN?", WHITE)], y=260, size=170)
    thumb_circle(ctx, W / 2, 1000, 260, 160)
