"""v37 (EN) formato «historia» (como v27 aceras, el más visto): por qué los coches de carreras llevan alerón
(un ala del revés empuja el coche hacia abajo = más agarre en las curvas)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.44, 34.37)   # "You see" -> "won't slide."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
WINGC = (0.16, 0.16, 0.20)
TIRE = (0.12, 0.11, 0.14)
OKG = (0.30, 0.78, 0.40)


def airfoil(ctx, x, y, s, flip=False, a=1.0, col=WINGC):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, -s if flip else s)
    ctx.new_path(); ctx.move_to(-130, 10)
    ctx.curve_to(-100, -45, 60, -40, 130, 5); ctx.curve_to(60, 5, -75, 20, -130, 10); ctx.close_path()
    ctx.restore()
    fill_ink(ctx, col, 4, a)


def car(ctx, x, y, s, col, wing=False, T=0.0, spin=0.0, wing_drop=0.0):
    """Coche de carreras de lado. (x, y) = suelo bajo el centro."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 230, 18, 0.35)
    ctx.new_path(); ctx.move_to(-250, -40); ctx.line_to(-250, -105); ctx.curve_to(-180, -120, -100, -125, -60, -125)
    ctx.curve_to(-30, -185, 60, -185, 90, -125); ctx.line_to(200, -110); ctx.curve_to(250, -100, 262, -70, 262, -40)
    ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.new_path(); ctx.move_to(-20, -128); ctx.curve_to(0, -170, 55, -170, 75, -128); ctx.close_path()
    fill_ink(ctx, (0.75, 0.90, 1.0), 4)
    rrect(ctx, -200, -95, 120, 26, 10); fill(ctx, WHITE, 0.85)
    for wx in (-160, 170):
        circle(ctx, wx, -40, 52); fill_ink(ctx, TIRE, 5)
        circle(ctx, wx, -40, 22); fill(ctx, (0.75, 0.75, 0.80))
        ctx.new_path(); ctx.move_to(wx, -40); ctx.line_to(wx + 22 * math.cos(spin), -40 + 22 * math.sin(spin)); stroke(ctx, TIRE, 5)
    if wing:
        wy = -250 - wing_drop
        for sx in (-215, -165):
            ctx.new_path(); ctx.move_to(sx, -110); ctx.line_to(sx, wy + 10); stroke(ctx, INKC, 10)
        airfoil(ctx, -190, wy, 1.0, flip=True)
    ctx.restore()


def car_top(ctx, x, y, ang, s, col, wing=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for (wx, wy) in ((-60, -45), (-60, 45), (60, -45), (60, 45)):
        rrect(ctx, wx - 22, wy - 12, 44, 24, 6); fill(ctx, TIRE)
    rrect(ctx, -90, -38, 180, 76, 30); fill_ink(ctx, col, 4)
    ellipse(ctx, 10, 0, 28, 22); fill(ctx, (0.75, 0.90, 1.0))
    if wing:
        rrect(ctx, -105, -50, 22, 100, 6); fill_ink(ctx, WINGC, 3)
    ctx.restore()


def garage(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210, -330, 420, 330); fill_ink(ctx, mix(col, (1, 1, 1), 0.5), 4)
    ctx.new_path(); ctx.move_to(-230, -330); ctx.line_to(230, -330); ctx.line_to(200, -380); ctx.line_to(-200, -380); ctx.close_path()
    fill_ink(ctx, col, 4)
    rrect(ctx, -150, -230, 300, 230, 6); fill_ink(ctx, (0.30, 0.30, 0.36), 4)
    for k in range(5):
        ctx.new_path(); ctx.move_to(-150, -200 + k * 42); ctx.line_to(150, -200 + k * 42); stroke(ctx, (0.42, 0.42, 0.48), 4)
    rrect(ctx, -170, -320, 340, 70, 14); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -285, 36, WHITE, shadow=False)
    ctx.restore()


def track_bg(ctx, T, P, z, cy=860):
    ctx.save(); camera(ctx, z, W / 2, cy)
    sky(ctx, T, P)
    ground(ctx, 1000, P)
    ctx.rectangle(-400, 1000, W + 800, 260); fill_ink(ctx, P["road"], 4)
    for k in range(8):
        xx = (k * 240 - T * 900) % 1900 - 400
        ctx.rectangle(xx, 1120, 120, 14); fill(ctx, WHITE, 0.8)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1):
    """El chico atornilla un ala de avión del revés encima del coche (acción desde el fotograma 0)."""
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    sky(ctx, T, P)
    ground(ctx, 1100, P, col=P["conc"])
    drop = 60 * (1 - ease(clamp(T / 1.0))) if T < 1.0 else 0.0
    car(ctx, 600, 1120, 1.25, KID, wing=True, T=T, wing_drop=drop)
    for k in range(2):  # chispas de la llave
        if (T * 3 + k) % 1 < 0.5:
            icon(ctx, "✨", 300 + 40 * k, 720 - 30 * k, 90, 1.0)
    worker(ctx, 230, 760, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.95)
    ctx.restore()


# 0.03 "This guy bolted an airplane wing upside down on his race car on purpose."
def e1(ctx, lt, dur, T):
    if T < 2.00:
        hero(ctx, lt, T, dur, 1.2, 1.1)
    else:   # "upside down" -> corte: ala de avión normal ✈️ vs ala del coche, al revés
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 2.0, [(0, 1.08), (dur - 2.0, 1.0)]), W / 2, 820); sky(ctx, T, P); ctx.restore()
        icon(ctx, "✈️", 300, 640, 220, 1.0)
        airfoil(ctx, 300, 900, 1.3)
        label(ctx, "PLANE", 300, 1060, 1.0, rgb=WHITE, size=44)
        f = ease(clamp((T - 2.2) / 0.6))
        airfoil(ctx, 780, 900, 1.3, flip=f > 0.5)
        label(ctx, "RACE CAR", 780, 1060, 1.0, rgb=KID, size=44)
        if T > 2.45:
            stamp(ctx, "UPSIDE DOWN", 780, 1220, (T - 2.45) / 0.25, size=70)
    gancho(ctx, ["WHY DO RACE CARS", ("HAVE WINGS?", WHITE)], T, t_fin=3.3, size=100)


# 4.57 "See, two teams are racing to build the fastest car on the track."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 850)
    sky(ctx, T, P); ground(ctx, 1000, P, col=P["conc"])
    garage(ctx, 270, 1000, 1.0, KID, "KID'S TEAM")
    garage(ctx, 810, 1000, 1.0, RIV, "RIVAL TEAM")
    car(ctx, 270, 1230, 0.5, KID, wing=True)
    car(ctx, 810, 1230, 0.5, RIV)
    ctx.restore()
    label(ctx, "WING", 270, 300, pop(lt, 0.3), rgb=KID, size=50)
    label(ctx, "NO WING", 810, 300, pop(lt, 0.6), rgb=RIV, size=50)
    if T > 6.61:
        label(ctx, "FASTEST CAR WINS", W / 2, 420, pop(lt, 6.61 - 4.57), rgb=YELLOW, size=46)


# 7.87 "His boss sees the wing. Kid, it's upside down. You'll never fly."
def e3(ctx, lt, dur, T):
    P = pal(T)
    z = keyframes(lt, [(0, 1.0), (dur, 1.1)])
    blur_layer(ctx, lambda c: (camera(c, z, W / 2, 900), sky(c, T, P), ground(c, 1200, P, col=P["conc"])))
    ctx.save(); camera(ctx, z, W / 2, 900)
    car(ctx, 700, 1150, 0.95, KID, wing=True)
    worker(ctx, 220, 760, 1.0, T, col=(0.55, 0.42, 0.30), boss=True, k=3,
           mood="shock" if T > 10.62 else "normal", tie=RED, hat_kind="none")
    ctx.restore()
    label(ctx, "BOSS", 220, 470, pop(lt, 0.2), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT'S UPSIDE DOWN!", W / 2, 300, pop(lt, 9.20 - 7.87), size=44)
    if T > 10.62:
        label(ctx, "YOU'LL NEVER FLY", 700, 560, pop(lt, 10.62 - 7.87), rgb=RED, size=46)


# 11.50 "The other team builds a smooth, perfect car. No wing. Super light. Everybody loves it."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 860)
    sky(ctx, T, P); ground(ctx, 1150, P, col=P["conc"])
    rays(ctx, 520, 900, T, col=WHITE, a=0.06)
    car(ctx, 520, 1170, 1.0, RIV)
    worker(ctx, 880, 880, 0.75, T, col=RIV, k=2, mood="feliz", hat=WHITE)
    ctx.restore()
    label(ctx, "RIVAL: NO WING", W / 2, 300, pop(lt, 0.3), rgb=RIV, size=50)
    if T > 14.67:
        label(ctx, "SUPER LIGHT", W / 2, 420, pop(lt, 14.67 - 11.50), rgb=WHITE, size=46)
    if T > 15.35:
        for k in range(3):
            icon(ctx, "❤️", 260 + k * 280, 600 - 30 * math.sin(T * 3 + k), 100, pop(lt, 15.35 - 11.50 + 0.15 * k))


# 16.52 "Then the race. On the straightaway, they're side by side."
def e5(ctx, lt, dur, T):
    P = pal(T)
    track_bg(ctx, T, P, keyframes(lt, [(0, 1.0), (dur, 1.06)]))
    car(ctx, 330, 1100, 0.7, RIV, spin=T * 20)
    car(ctx, 780, 1240, 0.7, KID, wing=True, spin=T * 20)
    for k in range(6):
        y = 900 + k * 60
        xx = (k * 300 - T * 1500) % 1400 - 200
        ctx.new_path(); ctx.move_to(xx, y); ctx.line_to(xx + 140, y); stroke(ctx, WHITE, 6, 0.5)
    label(ctx, "THE RACE", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=58)
    if T > 18.47:
        label(ctx, "SIDE BY SIDE", W / 2, 420, pop(lt, 18.47 - 16.52), rgb=WHITE, size=48)


def curve_track(ctx, P, cx=540, cy=820, r=330, wdt=170):
    ctx.rectangle(-200, -200, W + 400, H + 400); fill(ctx, P["grass"])
    ctx.new_path(); ctx.arc(cx, cy, r, math.pi * 0.5, math.pi * 1.5)
    ctx.line_to(cx + 600, cy - r); ctx.move_to(cx, cy + r); ctx.line_to(cx + 600, cy + r)
    ctx.set_line_width(wdt); ctx.set_source_rgb(*P["road"]); ctx.stroke()
    ctx.new_path(); ctx.arc(cx, cy, r - wdt / 2, math.pi * 0.5, math.pi * 1.5); stroke(ctx, RED, 10)
    ctx.new_path(); ctx.arc(cx, cy, r + wdt / 2, math.pi * 0.5, math.pi * 1.5); stroke(ctx, WHITE, 10)


# 19.29 "First sharp turn, the light car slides right off the track."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 820)
    curve_track(ctx, P)
    p = clamp((T - 19.5) / 2.4)
    if p < 0.45:
        ang = math.pi * 0.5 + p / 0.45 * math.pi * 0.35
        x, y = 540 + 330 * math.cos(ang) * -1 + 0, 820 + 330 * math.sin(ang)
        x = 540 - 330 * math.sin(p / 0.45 * math.pi * 0.35)
        y = 820 - 330 * math.cos(p / 0.45 * math.pi * 0.35) * -1
        rot = math.pi + p / 0.45 * 0.6
    else:   # se sale por la tangente hacia la grava
        q = (p - 0.45) / 0.55
        x0 = 540 - 330 * math.sin(math.pi * 0.35); y0 = 820 + 330 * math.cos(math.pi * 0.35)
        x, y = x0 - 230 * q, y0 - 60 * q
        rot = math.pi + 0.6 + 2.2 * q
        for k in range(6):
            circle(ctx, x0 - 70 * k * q, y0 - 45 * k * q, 30 + 10 * k); fill(ctx, (0.85, 0.78, 0.66), 0.35)
    car_top(ctx, x, y, rot, 1.3, RIV)
    ctx.restore()
    label(ctx, "SHARP TURN", W / 2, 260, pop(lt, 19.97 - 19.29), rgb=WHITE, size=52)
    if T > 21.02:
        stamp(ctx, "OFF THE TRACK", W / 2, 1290, (T - 21.02) / 0.25, size=84)


# 22.12 "The kid's car sticks to the corner like glue."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 820)
    curve_track(ctx, P)
    p = clamp((T - 22.2) / 1.8)
    th = p * math.pi
    x, y = 540 - 330 * math.sin(th), 820 + 330 * math.cos(th)
    car_top(ctx, x, y, math.pi + th, 1.3, KID, wing=True)
    ctx.restore()
    label(ctx, "THE KID'S CAR", W / 2, 260, pop(lt, 0.2), rgb=KID, size=50)
    check(ctx, 860, 820, 1.0, pop(lt, 23.57 - 22.12), ok=True)
    if T > 24.02:
        stamp(ctx, "LIKE GLUE", W / 2, 1290, (T - 24.02) / 0.25, col=OKG, size=90)


# 24.44 "You see, a normal wing lifts a plane up. Flip it over, and the air pushes the car down instead.
#        More push down means more grip on the tires."   (luz azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.06), (dur, 1.0)]), W / 2, 800); sky(ctx, T, P); ctx.restore()
    if T < 26.67:
        airfoil(ctx, 540, 760, 2.4)
        icon(ctx, "✈️", 540, 470, 200, pop(lt, 0.3))
        if T > 25.72:
            arrow(ctx, 540, 700, 540, 520, pop(lt, 25.72 - 24.44), rgb=OKG, w=16)
            label(ctx, "LIFT UP", W / 2, 300, pop(lt, 25.72 - 24.44), rgb=OKG, size=56)
    else:
        f = ease(clamp((T - 26.67) / 0.5))
        car(ctx, 540, 1250, 0.9, KID, wing=False)
        airfoil(ctx, 540, 640 + 120 * f, 2.4, flip=f > 0.5)
        label(ctx, "FLIP IT OVER", W / 2, 300, pop(lt, 26.67 - 24.44), rgb=YELLOW, size=54)
        if T > 27.96:
            a = pop(lt, 27.96 - 24.44)
            for k in (-1, 0, 1):
                arrow(ctx, 540 + k * 160, 830, 540 + k * 160, 1030, a, rgb=RED, w=14)
            label(ctx, "PUSHES DOWN", W / 2, 420, a, rgb=RED, size=50)
        if T > 30.70:
            for wx in (-160, 170):
                circle(ctx, 540 + wx * 0.9, 1250, 60); stroke(ctx, OKG, 10, pop(lt, 30.70 - 24.44))
            stamp(ctx, "MORE GRIP", W / 2, 560, (T - 30.96) / 0.25 if T > 30.96 else 0, col=OKG, size=80)


# 31.97 "Like pressing your hand on a table so it won't slide."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 820); sky(ctx, T, P); ctx.restore()
    rrect(ctx, 120, 1000, 840, 60, 14); fill_ink(ctx, WOOD, 5)
    ctx.rectangle(180, 1060, 40, 240); fill_ink(ctx, WOOD, 4); ctx.rectangle(860, 1060, 40, 240); fill_ink(ctx, WOOD, 4)
    p = ease(clamp((T - 32.4) / 0.6))
    icon(ctx, "✋", 540, 780 + 120 * p, 300, 1.0)
    arrow(ctx, 760, 560, 760, 820, p, rgb=RED, w=14)
    label(ctx, "PRESS DOWN", W / 2, 300, pop(lt, 32.13 - 31.97), rgb=YELLOW, size=52)
    if T > 33.66:
        label(ctx, "WON'T SLIDE", W / 2, 1250, pop(lt, 33.66 - 31.97), rgb=OKG, size=50)


# 34.37 "In other words, the wing wasn't backwards. It was glue."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.4, end=1.08, dur=dur), W / 2, 900)
    sky(ctx, T, P); ground(ctx, 1150, P, col=P["conc"])
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    car(ctx, 560, 1150, 1.15, KID, wing=True)
    ctx.restore()
    if T > 36.01:
        stamp(ctx, "NOT BACKWARDS", W / 2, 300, (T - 36.01) / 0.25, size=86)
    if T > 37.02:
        stamp(ctx, "GLUE", W / 2, 1290, (T - 37.02) / 0.25, col=OKG, size=120)


# 37.53 "That's why race cars have wings on the back."
def e11(ctx, lt, dur, T):
    P = pal(T)
    track_bg(ctx, T, P, keyframes(lt, [(0, 1.0), (dur, 1.08)]))
    for k, col in enumerate((RIV, KID, (0.95, 0.70, 0.15))):
        car(ctx, 200 + k * 340, 1120 + (k % 2) * 90, 0.55, col, wing=True, spin=T * 20)
    label(ctx, "RACE CARS", W / 2, 300, pop(lt, 38.03 - 37.53), rgb=YELLOW, size=56)
    if T > 38.75:
        label(ctx, "WING ON THE BACK", W / 2, 420, pop(lt, 38.75 - 37.53), rgb=OKG, size=50)


# 39.59 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, 0.0, dur, 1.1, 1.2)


ESCENAS = [(0.0, e1), (4.57, e2), (7.87, e3), (11.50, e4), (16.52, e5), (19.29, e6), (22.12, e7), (24.44, e8),
           (31.97, e9), (34.37, e10), (37.53, e11), (39.59, e12)]

SFX = [(0.1, "squish"), (0.5, "tick"), (1.0, "thud"), (2.0, "whoosh"), (2.45, "thud"), (4.5, "whoosh"), (4.9, "pop"),
       (5.2, "pop"), (6.61, "ding"), (7.8, "whoosh"), (9.2, "drum"), (10.62, "thud"), (11.45, "whoosh"), (14.67, "pop"),
       (15.35, "pop"), (16.45, "whoosh"), (16.8, "rise"), (18.47, "pop"), (19.25, "whoosh"), (21.02, "thud"),
       (22.1, "whoosh"), (23.57, "ding"), (24.02, "ding"), (24.4, "whoosh"), (25.72, "rise"), (26.67, "pop"),
       (27.96, "thud"), (30.96, "ding"), (31.9, "whoosh"), (32.9, "thud"), (33.66, "ding"), (34.3, "whoosh"),
       (36.01, "thud"), (37.02, "thud"), (37.5, "whoosh"), (38.75, "pop"), (39.55, "whoosh")]


def MINIATURA(ctx):
    T = 0.5
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ground(ctx, 1250, P, col=P["conc"])
    car(ctx, 560, 1300, 1.4, KID, wing=True)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY IS HIS WING", ("UPSIDE DOWN?", WHITE)], y=260, size=130)
    thumb_circle(ctx, 300, 900, 260, 160)
