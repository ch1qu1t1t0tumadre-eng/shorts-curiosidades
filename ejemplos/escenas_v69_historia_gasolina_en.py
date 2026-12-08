"""v66 (EN) formato «historia»: por qué hay una flechita junto al indicador de gasolina
(el triángulo apunta al lado del coche donde está la tapa del depósito; cada modelo la tiene en un lado)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.82, 37.22)   # "You see" -> "In other words"

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
DASH = (0.20, 0.20, 0.27)
FACE = (0.10, 0.11, 0.16)
NEON = (1.0, 0.62, 0.15)
ASPH = (0.42, 0.43, 0.48)
PUMPC = (0.92, 0.30, 0.30)
MARK = (0.98, 0.80, 0.15)


def dash_bg(ctx):
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, DASH)
    for k in range(6):
        ctx.rectangle(-300, 300 + k * 260, W + 600, 6); fill(ctx, mix(DASH, WHITE, 0.06))


def pump_icon(ctx, x, y, s, col=NEON):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -30, -40, 50, 80, 8); fill(ctx, col)
    rrect(ctx, -22, -32, 34, 24, 4); fill(ctx, FACE)
    ctx.move_to(20, -20); ctx.line_to(38, -6); ctx.line_to(38, 28); stroke(ctx, col, 8)
    ctx.restore()


def gauge(ctx, x, y, r, needle=0.6, arrow=1.0, arrow_glow=0.0, draw_p=1.0, asz=0.12):
    """Indicador de gasolina. arrow: opacidad del triángulo (apunta a la derecha). draw_p: trazo a medio dibujar."""
    circle(ctx, x, y, r + 26); fill_ink(ctx, mix(DASH, WHITE, 0.15), 6)
    circle(ctx, x, y, r); fill(ctx, FACE)
    a0, a1 = math.pi * 1.15, math.pi * 1.85
    for k in range(9):
        a = a0 + (a1 - a0) * k / 8
        r0 = r * (0.72 if k % 2 == 0 else 0.80)
        ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a)); ctx.line_to(x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a))
        stroke(ctx, RED if k == 0 else WHITE, r * 0.03)
    text(ctx, "E", x + r * 0.62 * math.cos(a0), y + r * 0.62 * math.sin(a0) + r * 0.05, r * 0.18, RED, shadow=False)
    text(ctx, "F", x + r * 0.62 * math.cos(a1), y + r * 0.62 * math.sin(a1) + r * 0.05, r * 0.18, WHITE, shadow=False)
    a = a0 + (a1 - a0) * needle
    ctx.move_to(x, y); ctx.line_to(x + r * 0.82 * math.cos(a), y + r * 0.82 * math.sin(a)); stroke(ctx, NEON, r * 0.045)
    circle(ctx, x, y, r * 0.08); fill(ctx, mix(FACE, WHITE, 0.3))
    pump_icon(ctx, x - r * 0.12, y + r * 0.42, r / 260)
    if arrow > 0.01 or draw_p < 1.0:
        tx, ty, s = x + r * (0.06 + asz), y + r * 0.42, r * asz
        if arrow_glow > 0.01:
            circle(ctx, tx + s * 0.2, ty, s * 1.6); fill(ctx, NEON, 0.35 * arrow_glow)
        ctx.move_to(tx - s * 0.5, ty - s * 0.6); ctx.line_to(tx + s * 0.8, ty); ctx.line_to(tx - s * 0.5, ty + s * 0.6); ctx.close_path()
        if draw_p >= 1.0:
            fill(ctx, NEON, arrow)
        else:
            fill(ctx, NEON, 0.15 + 0.85 * draw_p)


def marker(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-18, -40); ctx.line_to(18, -40); ctx.close_path(); fill_ink(ctx, NEON, 4)
    rrect(ctx, -30, -280, 60, 240, 16); fill_ink(ctx, MARK, 4)
    rrect(ctx, -30, -300, 60, 60, 16); fill_ink(ctx, NEON, 4)
    ctx.restore()


def car_top(ctx, x, y, s, col, cap=1, rot=0.0, cap_glow=0.0):
    """Coche visto desde arriba, morro hacia arriba. cap = -1 tapa a la izquierda, 1 a la derecha."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rrect(ctx, sx * 105 - 22, sy * 130 - 40, 44, 80, 12); fill(ctx, INKC)
    rrect(ctx, -110, -230, 220, 460, 70); fill_ink(ctx, col, 6)
    rrect(ctx, -85, -120, 170, 80, 20); fill_ink(ctx, (0.70, 0.85, 1.0), 4)
    rrect(ctx, -80, 90, 160, 60, 20); fill_ink(ctx, (0.70, 0.85, 1.0), 4)
    rrect(ctx, -80, -40, 160, 130, 20); fill(ctx, mix(col, WHITE, 0.2))
    if cap_glow > 0.01:
        circle(ctx, cap * 112, 120, 48); fill(ctx, YELLOW, 0.5 * cap_glow)
    circle(ctx, cap * 112, 120, 24); fill_ink(ctx, (0.25, 0.25, 0.30), 4)
    ctx.restore()


def pump(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -120, 140, 240, 20); fill_ink(ctx, PUMPC, 5)
    rrect(ctx, -45, -90, 90, 60, 8); fill_ink(ctx, FACE, 3)
    ctx.restore()


def hose(ctx, x0, y0, x1, y1, a=1.0, sag=60):
    ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0) * 0.3, y0 + sag, x0 + (x1 - x0) * 0.7, y1 + sag, x1, y1)
    stroke(ctx, INKC, 18 * a)


def station(ctx, wall=(0.98, 0.93, 0.80)):
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, ASPH)
    for k in range(8):
        ctx.rectangle(W / 2 - 10, -200 + k * 300, 20, 150); fill(ctx, WHITE, 0.6)
    rrect(ctx, -100, 210, W + 200, 120, 10); fill_ink(ctx, wall, 5)
    text(ctx, "GAS", W / 2, 270, 70, RED, shadow=False)


def company(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210, -560, 420, 560); fill_ink(ctx, (0.92, 0.90, 0.95), 5)
    for c in range(3):
        rrect(ctx, -170 + c * 120, -470, 90, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -110, -200, 220, 200, 8); fill_ink(ctx, (0.60, 0.62, 0.70), 4)
    rrect(ctx, -200, -330, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -295, 38, WHITE, shadow=False)
    ctx.restore()
    car_top(ctx, x, y - 700 * s, 0.4 * s, col, cap=1, rot=math.pi / 2)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico dibuja una flecha junto a un indicador de gasolina GIGANTE (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    dash_bg(ctx)
    p = clamp(0.25 + T / 1.6)
    gx, gy, r = 470, 860, 390
    gauge(ctx, gx, gy, r, needle=0.25, arrow=0.0, draw_p=p, asz=0.2)
    ph = 1 - abs((T * 2.6) % 2 - 1)
    tx, ty = gx + r * 0.26 + r * 0.2 * 0.8 + 25, gy + r * 0.42 - r * 0.2 * 0.6 * (1 - ph) + r * 0.12 * ph
    ctx.move_to(900, 700); ctx.line_to(tx + 120, ty - 200); stroke(ctx, INKC, 16)
    marker(ctx, tx, ty, 1.0, rot=0.5)
    worker(ctx, 930, 520, 1.1, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="cap")
    ctx.restore()


# 0.03 "This guy drew a tiny arrow on his gas gauge on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con flecha → lado correcto ✓ / sin flecha → manguera estirada ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.06), (dur - 1.7, 1.0)]), W / 2, 950)
        station(ctx)
        pump(ctx, W / 2, 900, 0.9)
        car_top(ctx, 290, 900, 0.85, KID, cap=1)
        hose(ctx, W / 2 - 50, 880, 290 + 95, 1000, sag=30)
        car_top(ctx, 790, 900, 0.85, RIV, cap=1)
        hose(ctx, W / 2 + 50, 860, 790 + 95, 1000, sag=-260)
        ctx.restore()
        check(ctx, 290, 560, 1.5, pop(lt, 1.85), ok=True)
        check(ctx, 790, 560, 1.5, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY IS THERE AN ARROW", ("ON YOUR GAS GAUGE?", WHITE)], T, t_fin=2.9, size=80)


# 3.45 "See, two companies are racing to build the best car."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    company(ctx, 280, 1250, 0.9, KID, "KID'S CARS")
    company(ctx, 800, 1250, 0.9, RIV, "RIVAL CARS")
    ctx.restore()
    label(ctx, "BEST CAR", W / 2, 300, pop(lt, 5.69 - 3.45), rgb=YELLOW, size=56)


# 6.29 "His boss sees the arrow. Kid, nobody needs that."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    dash_bg(ctx)
    gauge(ctx, 640, 900, 300, needle=0.3)
    worker(ctx, 150, 760, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.25 else "normal", look=1)
    if T > 7.25:
        thumb_circle(ctx, 640 + 300 * 0.2, 900 + 300 * 0.42, 70, 60)
    ctx.restore()
    label(ctx, "BOSS", 150, 520, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOBODY NEEDS THAT!", W / 2, 330, pop(lt, 7.64 - 6.29), size=46)


# 9.14 "But the kid keeps drawing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    dash_bg(ctx)
    n = 1 + int(clamp((T - 9.2) / 0.9) * 2)
    for k in range(3):
        gauge(ctx, 220 + k * 320, 900, 140, needle=0.2 + 0.3 * k, arrow=1.0 if k < n else 0.0)
    marker(ctx, 220 + min(n, 2) * 320 + 60, 960, 0.6, rot=0.5 + 0.15 * math.sin(T * 12))
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.52 "The other company makes a clean, perfect dashboard. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    dash_bg(ctx)
    gauge(ctx, W / 2, 900, 340, needle=0.8, arrow=0.0)
    ctx.restore()
    if T > 13.31:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1250, 100, pop(lt, 13.31 - 10.52 + 0.15 * k))
    label(ctx, "RIVAL CARS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "CLEAN DASHBOARD", W / 2, 420, pop(lt, 11.93 - 10.52), rgb=YELLOW, size=48)


# 14.44 "Then people drive to the gas station. Driver one, wrong side. Driver ten, stretching the hose over the trunk.
#        By Friday, every station has a line of drivers backing up and turning around."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 16.19 else (1 if T < 17.45 else (2 if T < 19.87 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    station(ctx)
    pump(ctx, 420, 900, 0.9)
    if stage == 0:
        yy = 1500 - 600 * ease(clamp((T - 14.6) / 1.3))
        car_top(ctx, 640, yy, 0.85, RIV, cap=1)
    elif stage == 1:
        car_top(ctx, 640, 900, 0.85, RIV, cap=1, cap_glow=1.0)
        check(ctx, 640 + 95, 1000, 0.8, pop(lt, 16.79 - 14.44), ok=False)
    elif stage == 2:
        car_top(ctx, 640, 900, 0.85, RIV, cap=1)
        hose(ctx, 470, 880, 640 + 95, 1000, sag=-380)
    else:
        for k in range(4):
            car_top(ctx, 640 + (k % 2) * 40, 900 + k * 330, 0.6, RIV, cap=1, rot=(0.25 if k % 2 else -0.15) * math.sin(T * 2 + k))
        for k in range(2):
            arrow(ctx, 900, 1050 + k * 330, 900, 900 + k * 330, 1.0, rgb=WHITE, w=12)
    ctx.restore()
    if stage == 1:
        label(ctx, "WRONG SIDE", W / 2, 1220, pop(lt, 16.79 - 14.44), rgb=RED, size=54)
    if stage == 2:
        label(ctx, "OVER THE TRUNK", W / 2, 1220, pop(lt, 19.32 - 14.44), rgb=RED, size=50)
    if stage == 3:
        label(ctx, "BACKING UP", 300, 1250, pop(lt, 22.63 - 14.44), rgb=RED, size=50)
    step = ("GAS STATION", "DRIVER 1", "DRIVER 10", "FRIDAY")[stage]
    cal(ctx, W / 2, 480, 0.65, "RIVAL CARS", step, col=RED)


# 24.11 "His boss gets in the kid's car. He pulls up on the right side, first try."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    station(ctx)
    pump(ctx, 640, 900, 0.9)
    yy = 1500 - 600 * ease(clamp((T - 25.6) / 1.0))
    car_top(ctx, 420, yy, 0.85, KID, cap=1, cap_glow=1.0 if T > 26.5 else 0.0)
    if T > 26.6:
        hose(ctx, 590, 880, 420 + 95, yy + 100, sag=20)
    ctx.restore()
    label(ctx, "THE KID'S CAR", W / 2, 480, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 26.49:
        label(ctx, "RIGHT SIDE", W / 2, 600, pop(lt, 26.49 - 24.11), rgb=OKG, size=52)
    if T > 27.15:
        check(ctx, 860, 1150, 1.0, pop(lt, 27.15 - 24.11), ok=True)


# 27.82 "You see, the gas cap is on different sides in different cars."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    station(ctx)
    car_top(ctx, 300, 950, 0.9, (0.55, 0.35, 0.80), cap=-1, cap_glow=1.0 if T > 29.4 else 0.0)
    car_top(ctx, 780, 950, 0.9, (0.25, 0.70, 0.55), cap=1, cap_glow=1.0 if T > 29.4 else 0.0)
    ctx.restore()
    label(ctx, "GAS CAP", W / 2, 520, pop(lt, 28.49 - 27.82), rgb=YELLOW, size=56)
    if T > 29.42:
        label(ctx, "LEFT", 200, 1290, pop(lt, 29.42 - 27.82), rgb=WHITE, size=50)
        label(ctx, "RIGHT", 880, 1290, pop(lt, 29.74 - 27.82 + 0.4), rgb=WHITE, size=50)


# 30.99 "That little triangle points to the side your cap is on, so you never have to guess."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 900)
    dash_bg(ctx)
    glow = 0.5 + 0.5 * math.sin(T * 8) if T > 31.6 else 0.0
    gauge(ctx, 380, 720, 260, needle=0.15, arrow=1.0, arrow_glow=glow)
    car_top(ctx, 820, 1050, 0.75, KID, cap=1, cap_glow=1.0 if T > 32.9 else 0.0)
    p = clamp((T - 32.02) / 0.8)
    if p > 0:
        arrow(ctx, 380 + 260 * 0.35, 720 + 260 * 0.42, 820 + 0.75 * 112, 1050 + 0.75 * 120 - 50, p, rgb=NEON, w=14)
    ctx.restore()
    label(ctx, "THE TRIANGLE", W / 2, 320, pop(lt, 31.64 - 30.99), rgb=YELLOW, size=56)
    if T > 34.1:
        label(ctx, "NO GUESSING", W / 2, 1250, pop(lt, 34.10 - 30.99), rgb=OKG, size=54)


# 34.96 "Like a sign at the mall that says you are here."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    rrect(ctx, 140, 480, 800, 760, 24); fill_ink(ctx, PAPER, 6)
    cols = [(0.55, 0.75, 0.95), (0.95, 0.75, 0.55), (0.70, 0.90, 0.65), (0.95, 0.65, 0.75)]
    for i in range(2):
        for j in range(2):
            rrect(ctx, 200 + i * 360, 560 + j * 320, 320, 270, 16); fill_ink(ctx, cols[i * 2 + j], 4)
    if T > 36.4:
        a = pop(lt, 36.58 - 34.96)
        circle(ctx, 540, 860, 40 * a + 1); fill_ink(ctx, RED, 5)
    ctx.restore()
    label(ctx, "YOU ARE HERE", W / 2, 360, pop(lt, 36.58 - 34.96), rgb=YELLOW, size=62)


# 37.22 "In other words, the arrow wasn't clutter. It was directions."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), 450, 950)
    dash_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    gauge(ctx, 450, 900, 380, needle=0.2, arrow=1.0, arrow_glow=1.0 if T > 39.6 else 0.0)
    ctx.restore()
    if T < 39.5:
        stamp(ctx, "CLUTTER?", W / 2, 330, (T - 39.01) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "DIRECTIONS", W / 2, 330, (T - 39.75) / 0.25, col=OKG, size=100)


# 40.60 "That's why there's a tiny arrow next to your gas gauge."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    dash_bg(ctx)
    gauge(ctx, W / 2, 900, 360, needle=0.35, arrow=1.0)
    if T > 41.8:
        thumb_circle(ctx, W / 2 + 360 * 0.2, 900 + 360 * 0.42, 80, 70)
    ctx.restore()
    label(ctx, "YOUR GAS GAUGE", W / 2, 320, pop(lt, 40.91 - 40.60), rgb=YELLOW, size=54)


# 43.69 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.45, e2), (6.29, e3), (9.14, e4), (10.52, e5), (14.44, e6), (24.11, e7), (27.82, e8),
           (30.99, e9), (34.96, e10), (37.22, e11), (40.60, e12), (43.69, e13)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.2, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.4, "whoosh"),
       (5.69, "pop"), (7.25, "tick"), (7.64, "drum"), (9.5, "squish"), (10.0, "squish"), (10.5, "whoosh"), (11.93, "pop"),
       (13.31, "pop"), (14.4, "whoosh"), (16.79, "thud"), (19.32, "crack"), (20.34, "tick"), (22.63, "thud"),
       (24.05, "whoosh"), (26.49, "ding"), (27.15, "ding"), (27.75, "whoosh"), (29.42, "pop"), (30.95, "whoosh"),
       (31.64, "rise"), (32.95, "ding"), (34.10, "pop"), (34.9, "whoosh"), (36.58, "pop"), (37.15, "thud"),
       (39.01, "thud"), (39.75, "thud"), (40.55, "whoosh"), (41.83, "pop"), (43.6, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 960)
    dash_bg(ctx)
    gauge(ctx, W / 2, 1050, 470, needle=0.12, arrow=1.0, arrow_glow=0.8)
    thumb_circle(ctx, W / 2 + 470 * 0.2, 1050 + 470 * 0.42, 110, 95)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHAT DOES", ("THIS MEAN?", WHITE)], y=260, size=160)
