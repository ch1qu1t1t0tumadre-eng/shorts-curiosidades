"""v71 (EN) formato «historia»: por qué el tubo bajo el fregadero tiene forma de U (sifón / P-trap)
(la curva siempre retiene un poco de agua abajo; ese tapón de agua bloquea el gas de la alcantarilla
y el fregadero sigue desaguando; un tubo recto sería un camino abierto para el mal olor)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.96, 36.51)   # "You see" -> "...cork made of water."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
WALLC = (0.97, 0.93, 0.84)      # pared crema
TILEC = (0.70, 0.88, 0.80)      # azulejo menta
FLOORC = (0.78, 0.60, 0.42)     # suelo de madera
CAB = (0.92, 0.80, 0.62)        # mueble del fregadero
COUNTER = (0.55, 0.58, 0.64)
PIPE = (0.86, 0.87, 0.90)       # tubo PVC blanco-gris
WATER = (0.35, 0.65, 1.0)
GAS = (0.45, 0.78, 0.25)
SEWER = (0.42, 0.33, 0.25)
CORK = (0.80, 0.62, 0.40)


def kitchen(ctx, floor_y=1300, wall=WALLC):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(380, 700, 80):   # franja de azulejos menta
        for x in range(-240, W + 300, 80):
            rrect(ctx, x + 4, y + 4, 72, 72, 8); fill(ctx, TILEC)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, FLOORC, 5)
    for x in range(-300, W + 300, 160):
        ctx.move_to(x, floor_y); ctx.line_to(x - 100, floor_y + 600); stroke(ctx, mix(FLOORC, INKC, 0.2), 3)


def pipe_path(ctx, pts):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        if len(p) == 6:
            ctx.curve_to(*p)
        else:
            ctx.line_to(*p)


def draw_pipe(ctx, pts, w):
    pipe_path(ctx, pts); ctx.set_line_cap(1); ctx.set_line_join(1); stroke(ctx, INKC, w + 14)
    pipe_path(ctx, pts); stroke(ctx, PIPE, w)
    pipe_path(ctx, pts); stroke(ctx, WHITE, w * 0.18, 0.55)


def u_pipe(ctx, x, y, depth, width, w, water=1.0, out=True, wall_x=None):
    """Tubo en U: baja desde (x, y), curva y sube por x+width; luego va a la pared. Devuelve el punto más bajo."""
    r = width / 2
    yb = y + depth
    pts = [(x, y), (x, yb), (x, yb + r * 1.33, x + width, yb + r * 1.33, x + width, yb), (x + width, yb - depth * 0.35)]
    if out:
        pts.append((wall_x if wall_x else x + width + 260, yb - depth * 0.35))
    draw_pipe(ctx, pts, w)
    if water > 0:   # agua atrapada en el fondo de la U
        ctx.new_path(); ctx.move_to(x, yb - 10); ctx.curve_to(x, yb + r * 1.33, x + width, yb + r * 1.33, x + width, yb - 10)
        ctx.set_line_cap(0); stroke(ctx, WATER, w * 0.72, water)
    return (x + width / 2, yb + r)


def straight_pipe(ctx, x, y, y1, w):
    draw_pipe(ctx, [(x, y), (x, y1)], w)


def gas(ctx, x, y, T, a=1.0, n=6, rise=320, spread=120, size=55):
    for j in range(n):
        ph = (T * 0.55 + j / n) % 1.0
        xx = x + spread * math.sin(j * 2.3 + T * 0.8) * (0.4 + ph)
        circle(ctx, xx, y - rise * ph, size * (0.6 + ph)); fill(ctx, GAS, a * 0.55 * (1 - ph))


def stink_lines(ctx, x, y, T, a=1.0):
    for k in range(3):
        ctx.new_path(); xx = x - 50 + 50 * k
        ctx.move_to(xx, y)
        for j in range(4):
            ctx.curve_to(xx + 18, y - 25 - 50 * j, xx - 18, y - 45 - 50 * j, xx, y - 50 * (j + 1))
        stroke(ctx, GAS, 8, a * (0.6 + 0.4 * math.sin(T * 6 + k)))


def sink_cabinet(ctx, x, floor_y, w=620, h=560, kind="u", T=0.0, water=1.0, gas_a=0.0, scale_pipe=1.0):
    """Mueble del fregadero con puertas abiertas y el desagüe a la vista. kind: 'u' | 'straight'."""
    top = floor_y - h
    rrect(ctx, x - w / 2 - 30, top - 50, w + 60, 50, 10); fill_ink(ctx, COUNTER, 5)          # encimera
    ctx.rectangle(x - w / 2, top, w, h); fill_ink(ctx, CAB, 5)
    ctx.rectangle(x - w / 2 + 25, top + 20, w - 50, h - 40); fill(ctx, (0.22, 0.18, 0.16))    # interior oscuro
    # puertas abiertas (en perspectiva)
    for sx in (-1, 1):
        ctx.move_to(x + sx * (w / 2), top + 10); ctx.line_to(x + sx * (w / 2 + 120), top - 30)
        ctx.line_to(x + sx * (w / 2 + 120), floor_y + 10); ctx.line_to(x + sx * (w / 2), floor_y - 10); ctx.close_path()
        fill_ink(ctx, mix(CAB, WHITE, 0.15), 5)
    # grifo
    ctx.move_to(x + 60, top - 50); ctx.line_to(x + 60, top - 160); ctx.curve_to(x + 60, top - 210, x - 20, top - 210, x - 20, top - 160)
    stroke(ctx, INKC, 26); ctx.move_to(x + 60, top - 50); ctx.line_to(x + 60, top - 160); ctx.curve_to(x + 60, top - 210, x - 20, top - 210, x - 20, top - 160)
    stroke(ctx, (0.80, 0.82, 0.88), 16)
    # desagüe
    s = scale_pipe
    px = x - 70 * s
    pw = 46 * s
    ctx.rectangle(px - 40 * s, top + 18, 80 * s, 26); fill_ink(ctx, (0.70, 0.72, 0.78), 3)
    if kind == "u":
        u_pipe(ctx, px, top + 40, 200 * s, 150 * s, pw, water=water, wall_x=x + w / 2 - 25)
    else:
        straight_pipe(ctx, px, top + 40, floor_y + 5, pw)
        if gas_a > 0:
            gas(ctx, px, top + 10, T, a=gas_a, n=7, rise=380, spread=110)


def u_center(x, floor_y, h, s):
    """Centro del fondo de la U dentro de sink_cabinet."""
    return (x - 70 * s + 75 * s, floor_y - h + 40 + 200 * s + 55 * s)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico dobla con las dos manos un tubo de desagüe GIGANTE en forma de U (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    kitchen(ctx)
    ph = 0.5 + 0.5 * math.sin(T * 5.0)
    depth = 330 + 90 * ph
    bottom = u_pipe(ctx, 230, 360, depth, 340, 120, water=0.0, out=False)
    # flechas de "doblar"
    for sx in (-1, 1):
        cx = 400 + sx * 260
        ctx.new_path(); ctx.move_to(cx, 560); ctx.curve_to(cx + sx * 40, 660, cx + sx * 20, 760, cx - sx * 40, 820)
        stroke(ctx, YELLOW, 12)
        ctx.move_to(cx - sx * 40 - 22, 800); ctx.line_to(cx - sx * 40, 830); ctx.line_to(cx - sx * 40 + 22 * (-sx) * -1, 800); stroke(ctx, YELLOW, 10)
    # el chico tira de la curva con las dos manos
    worker(ctx, 860, 860, 1.05, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="helmet")
    hx, hy = bottom[0] + 60, bottom[1] - 30
    for dy in (-35, 35):
        ctx.move_to(800, 1000 + dy); ctx.line_to(hx + 40, hy + dy); stroke(ctx, INKC, 16)
        circle(ctx, hx + 40, hy + dy, 20); fill_ink(ctx, (0.96, 0.78, 0.62), 3)
    ctx.restore()


# 0.03 "This guy bent the pipe under his sink on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: U con agua bloquea el olor ✓ / tubo recto, el olor sube a la cocina ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 950)
        kitchen(ctx)
        sink_cabinet(ctx, 275, 1300, w=380, h=480, kind="u", T=T, scale_pipe=0.75)
        sink_cabinet(ctx, 815, 1300, w=380, h=480, kind="straight", T=T, gas_a=1.0, scale_pipe=0.75)
        ctx.restore()
        check(ctx, 275, 600, 1.5, pop(lt, 1.85), ok=True)
        check(ctx, 815, 600, 1.5, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY IS THIS PIPE", ("SHAPED LIKE A U?", WHITE)], T, t_fin=2.8, size=88)


# 3.04 "See, two plumbers race on one street."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for k in range(2):
        house2(ctx, 160 + k * 230, 1250, 0.62, col=(0.55, 0.70, 0.95))
        house2(ctx, 690 + k * 230, 1250, 0.62, col=(0.95, 0.62, 0.55))
    worker(ctx, 270, 1060, 0.6, T, col=KID, k=1, mood="feliz", hat=YELLOW)
    worker(ctx, 800, 1060, 0.6, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95), hat_kind="cap")
    ctx.restore()
    label(ctx, "KID", 270, 520, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=50)
    label(ctx, "RIVAL", 800, 520, pop(lt, 0.4), rgb=RED, size=50)
    label(ctx, "SAME STREET", W / 2, 300, pop(lt, 4.68 - 3.04), rgb=YELLOW, size=56)


# 5.20 "His boss sees the curve. Kid, the water's gonna get stuck in there."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen(ctx)
    sink_cabinet(ctx, 650, 1300, w=480, h=560, kind="u", T=T, water=0.0, scale_pipe=0.95)
    worker(ctx, 170, 880, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.29 else "normal", look=1)
    if T > 6.29:
        cx, cy = u_center(650, 1300, 560, 0.95); thumb_circle(ctx, cx, cy, 150, 95)
    ctx.restore()
    label(ctx, "BOSS", 170, 640, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THE WATER'S GONNA GET STUCK!", W / 2, 330, pop(lt, 6.69 - 5.20), size=40)


# 8.60 "But the kid keeps bending."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    kitchen(ctx)
    n = 1 + int(clamp((T - 8.7) / 0.8) * 2)
    for k in range(n):
        u_pipe(ctx, 90 + k * 250, 760, 260, 130, 50, water=0.0, out=False)
    worker(ctx, 920, 860, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.05 "The other plumber puts in perfect straight pipes. Fast. Simple. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen(ctx)
    sink_cabinet(ctx, 470, 1300, w=520, h=560, kind="straight", T=T)
    worker(ctx, 930, 1000, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="cap")
    if T > 13.74:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1230, 100, pop(lt, 13.75 - 10.05 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL: STRAIGHT PIPE", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    if T > 12.62:
        label(ctx, "FAST" if T < 13.19 else "FAST · SIMPLE", W / 2, 420, pop(lt, 12.62 - 10.05), rgb=YELLOW, size=50)


# 14.63 "Then the families move in. Day one, a weird smell. Week one, the whole kitchen stinks. By month one, nobody can even cook."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 15.84 else (1 if T < 17.38 else (2 if T < 19.41 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen(ctx)
    sink_cabinet(ctx, 330, 1300, w=440, h=520, kind="straight", T=T, gas_a=(0.0, 0.5, 1.0, 1.0)[stage], scale_pipe=0.85)
    if stage >= 2:
        gas(ctx, 640, 900, T, a=0.8, n=8, rise=500, spread=320, size=70)
    mood = "normal" if stage == 0 else "shock"
    worker(ctx, 760, 840, 0.75, T, col=(0.75, 0.45, 0.80), k=5, mood=mood, hat_kind="none", look=-1)
    worker(ctx, 930, 960, 0.5, T, col=(0.95, 0.70, 0.30), k=6, mood=mood, hat_kind="none", look=-1)
    if stage >= 1:   # se tapan la nariz
        for (x, y, s) in ((760, 840, 0.75), (930, 960, 0.5)):
            circle(ctx, x - 6 * s, y + 18 * s, 22 * s); fill_ink(ctx, (0.96, 0.78, 0.62), 3)
        stink_lines(ctx, 330, 700, T, a=0.9)
    if stage == 3:   # olla abandonada
        ellipse(ctx, 330, 735, 110, 26); fill_ink(ctx, (0.30, 0.30, 0.34), 4)
        check(ctx, 330, 650, 1.0, pop(lt, 21.15 - 14.63), ok=False)
    ctx.restore()
    if stage == 3:
        label(ctx, "NOBODY COOKS", W / 2, 1180, pop(lt, 20.21 - 14.63), rgb=RED, size=50)
    step = ("MOVE IN", "DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S HOUSES", step, col=RED)


# 21.47 "His boss checks the kid's houses. Fresh air. Every single one."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for k in range(3):
        house2(ctx, 200 + k * 340, 1250, 0.72, col=(0.55, 0.70, 0.95))
        if T > 23.82:
            check(ctx, 200 + k * 340, 760, 1.0, pop(lt, 23.82 - 21.47 + 0.2 * k), ok=True)
    worker(ctx, 920, 1000, 0.5, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 23.15 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S HOUSES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "FRESH AIR", W / 2, 430, pop(lt, 23.15 - 21.47), rgb=OKG, size=60)


def section_bg(ctx):
    ctx.rectangle(-300, -300, W + 600, 2600); fill(ctx, (0.80, 0.84, 0.92))
    ctx.rectangle(-300, 1080, W + 600, 1600); fill_ink(ctx, (0.55, 0.45, 0.35), 5)        # tierra
    rrect(ctx, -100, 1180, W + 200, 160, 40); fill_ink(ctx, SEWER, 5)                         # alcantarilla
    text(ctx, "SEWER", W / 2, 1300, 40, (0.95, 0.90, 0.80), shadow=False)
    ctx.rectangle(-300, 560, W + 600, 30); fill_ink(ctx, COUNTER, 4)                          # suelo de la cocina


# 24.96 "You see, the sewer is full of nasty gas, and a straight pipe is an open road for it, right into your kitchen."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    section_bg(ctx)
    a = pop(lt, 26.61 - 24.96)
    gas(ctx, W / 2, 1300, T, a=a, n=9, rise=90, spread=420, size=40)
    straight_pipe(ctx, W / 2, 480, 1200, 80)
    if T > 27.85:
        gas(ctx, W / 2, 1180, T * 1.6, a=1.0, n=8, rise=800, spread=30, size=48)
    if T > 29.6:
        icon(ctx, "🍳", W / 2 + 260, 470, 140, pop(lt, 30.12 - 24.96))
    ctx.restore()
    label(ctx, "NASTY GAS", W / 2, 1460 - 140, a, rgb=GAS, size=50)
    if T > 28.9:
        label(ctx, "OPEN ROAD", W / 2, 300, pop(lt, 28.90 - 24.96), rgb=RED, size=60)
        check(ctx, 860, 820, 1.3, pop(lt, 29.4 - 24.96), ok=False)


# 30.92 "That curve always keeps a little water trapped at the bottom, and the gas can't get past it."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    section_bg(ctx)
    gas(ctx, W / 2, 1300, T, a=1.0, n=9, rise=90, spread=420, size=40)
    w_a = ease(clamp((T - 32.42) / 0.6))
    # U grande: baja desde el fregadero, U, sube y baja hasta la alcantarilla
    x0, x1 = 360, 720
    pts = [(x0, 420), (x0, 760), (x0, 1000, x1, 1000, x1, 760), (x1, 700), (x1 + 120, 700), (x1 + 120, 1200)]
    draw_pipe(ctx, pts, 90)
    ctx.new_path(); ctx.move_to(x0, 740); ctx.curve_to(x0, 1000, x1, 1000, x1, 740); ctx.set_line_cap(0); stroke(ctx, WATER, 66, w_a)
    if T > 33.92:   # el gas sube por la bajante y choca con el agua
        ph = (T * 1.2) % 1.0
        y = 1150 - 380 * ph
        circle(ctx, x1 + 120, max(y, 760), 40); fill(ctx, GAS, 0.8)
        if y < 800:
            text(ctx, "BONK", x1 + 220, 760, 44, RED)
    ctx.restore()
    label(ctx, "WATER TRAPPED", W / 2, 300, pop(lt, 32.42 - 30.92), rgb=WATER, size=56)
    if T > 34.3:
        label(ctx, "GAS BLOCKED", W / 2, 420, pop(lt, 34.30 - 30.92), rgb=OKG, size=54)
        check(ctx, 200, 860, 1.2, pop(lt, 34.5 - 30.92), ok=True)


# 35.17 "Like a cork made of water."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    ctx.rectangle(-300, -300, W + 600, 2600); fill(ctx, (0.80, 0.84, 0.92))
    ctx.restore()
    # botella con corcho que se convierte en agua
    ctx.save(); ctx.translate(W / 2, 950); ctx.scale(1.45, 1.45); ctx.translate(-W / 2, -900)
    x, y = W / 2, 900
    rrect(ctx, x - 150, y - 100, 300, 520, 60); fill_ink(ctx, (0.75, 0.90, 0.85), 6)
    rrect(ctx, x - 60, y - 260, 120, 180, 20); fill_ink(ctx, (0.75, 0.90, 0.85), 6)
    m = ease(clamp((T - 35.85) / 0.5))
    rrect(ctx, x - 52, y - 330, 104, 130, 18); fill_ink(ctx, mix(CORK, WATER, m), 5)
    if m < 0.5:
        for k in range(5):
            circle(ctx, x - 25 + 14 * k, y - 290 + 22 * (k % 2), 6); fill(ctx, mix(CORK, INKC, 0.3), 1 - 2 * m)
    else:
        ctx.move_to(x - 30, y - 300); ctx.line_to(x, y - 320); stroke(ctx, WHITE, 8, m)
    ctx.restore()
    label(ctx, "CORK", W / 2, 300, 1 - m, rgb=CORK, size=60)
    if m > 0:
        label(ctx, "WATER CORK", W / 2, 300, m, rgb=WATER, size=60)


# 36.51 "In other words, the bend wasn't a mistake. It was a door."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 1000)
    kitchen(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    sink_cabinet(ctx, W / 2, 1300, w=560, h=600, kind="u", T=T, scale_pipe=1.1)
    if T > 39.7:   # el agua es una puerta cerrada
        rrect(ctx, 400, 1000, 120, 150, 14); fill_ink(ctx, WATER, 4)
        circle(ctx, 495, 1080, 10); fill(ctx, GOLD)
    ctx.restore()
    if T < 39.3:
        stamp(ctx, "MISTAKE?", W / 2, 330, (T - 38.22) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A DOOR", W / 2, 330, (T - 39.70) / 0.25, col=OKG, size=120)


# 39.74 "That's why the pipe under your sink is shaped like a U."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    kitchen(ctx)
    sink_cabinet(ctx, W / 2, 1300, w=560, h=600, kind="u", T=T, scale_pipe=1.1)
    if T > 41.0:
        cx, cy = u_center(W / 2, 1300, 600, 1.1); thumb_circle(ctx, cx, cy, 165, 105)
    ctx.restore()
    label(ctx, "YOUR SINK", W / 2, 300, pop(lt, 40.98 - 39.74), rgb=YELLOW, size=60)


# 42.18 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.04, e2), (5.20, e3), (8.60, e4), (10.05, e5), (14.63, e6), (21.47, e7), (24.96, e8),
           (30.92, e9), (35.17, e10), (36.51, e11), (39.74, e12), (42.18, e13)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.0, "whoosh"),
       (4.68, "pop"), (6.29, "tick"), (6.69, "drum"), (8.8, "squish"), (9.6, "squish"), (10.0, "whoosh"), (12.62, "pop"),
       (13.75, "pop"), (14.6, "whoosh"), (15.84, "rise"), (17.38, "squish"), (19.41, "thud"), (21.4, "whoosh"),
       (23.15, "ding"), (23.82, "ding"), (24.9, "whoosh"), (26.61, "rise"), (29.4, "thud"), (30.9, "whoosh"),
       (32.42, "pop"), (34.3, "ding"), (35.1, "whoosh"), (35.85, "pop"), (36.5, "thud"), (38.22, "thud"),
       (39.70, "thud"), (39.7, "whoosh"), (41.0, "pop"), (42.15, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen(ctx, floor_y=1550)
    sink_cabinet(ctx, W / 2, 1550, w=760, h=820, kind="u", scale_pipe=1.6)
    cx, cy = u_center(W / 2, 1550, 820, 1.6); thumb_circle(ctx, cx, cy, 230, 150)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THIS", ("U?", WHITE)], y=260, size=185)
