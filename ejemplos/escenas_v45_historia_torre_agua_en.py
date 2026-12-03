"""v45 (EN) formato «historia»: por qué los depósitos de agua están en lo alto de una torre
(la presión del agua sale de la altura: ~0,43 psi por cada pie; cuanto más alto el depósito, más empuja por las tuberías)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.97, 35.95)   # "You see" -> "squirts harder."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TANKC = (0.62, 0.78, 0.92)
TANKD = (0.42, 0.56, 0.74)
WATER = (0.35, 0.70, 1.0)
DIRT = (0.50, 0.36, 0.24)


def tower(ctx, x, yb, s, legs=520, level=1.0, T=0.0, name="", tank_y=None):
    """Depósito sobre patas. (x, yb) = pie de las patas. tank_y: altura del depósito (0..1) mientras sube."""
    ctx.save(); ctx.translate(x, yb); ctx.scale(s, s)
    for sx in (-1, 1):
        ctx.move_to(sx * 150, 0); ctx.line_to(sx * 95, -legs); stroke(ctx, INKC, 22)
        ctx.move_to(sx * 150, 0); ctx.line_to(sx * 95, -legs); stroke(ctx, (0.55, 0.55, 0.62), 14)
    for k in range(1, 4):
        yy = -legs * k / 4
        w = 150 - 55 * k / 4
        ctx.move_to(-w, yy); ctx.line_to(w, yy + legs / 4); stroke(ctx, (0.45, 0.45, 0.52), 6)
        ctx.move_to(w, yy); ctx.line_to(-w, yy + legs / 4); stroke(ctx, (0.45, 0.45, 0.52), 6)
    ty = -legs if tank_y is None else -legs * tank_y
    ctx.translate(0, ty)
    rrect(ctx, -200, -300, 400, 300, 40); fill_ink(ctx, TANKC, 5)
    ctx.save(); rrect(ctx, -200, -300, 400, 300, 40); ctx.clip()
    ctx.rectangle(-200, -300 + 300 * (1 - level), 400, 300 * level); fill(ctx, WATER, 0.35)
    ctx.restore()
    ctx.move_to(-230, -300); ctx.curve_to(-120, -420, 120, -420, 230, -300); ctx.close_path(); fill_ink(ctx, TANKD, 5)
    if name:
        text(ctx, name, 0, -150, 60, INKC, shadow=False)
    ctx.restore()


def buried(ctx, x, y, s, level=1.0):
    """Depósito enterrado (rival): suelo cortado con el depósito dentro."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -210, -130, 420, 260, 50); fill_ink(ctx, (0.80, 0.80, 0.84), 5)
    ctx.save(); rrect(ctx, -210, -130, 420, 260, 50); ctx.clip()
    ctx.rectangle(-210, -130 + 260 * (1 - level), 420, 260 * level); fill(ctx, WATER, 0.45)
    ctx.restore()
    ctx.restore()


def tap(ctx, x, y, s, flow, T, a=1.0):
    """Grifo. flow: 0 nada, 0.15 gotea, 1 chorro fuerte."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, -40, 130, 60, 16); fill_ink(ctx, (0.78, 0.80, 0.86), 5)
    rrect(ctx, 20, -20, 50, 90, 14); fill_ink(ctx, (0.78, 0.80, 0.86), 5)
    rrect(ctx, -50, -90, 40, 55, 10); fill_ink(ctx, RED if flow < 0.3 else OKG, 4)
    if flow >= 0.5:
        w = 14 + 26 * flow
        ctx.rectangle(45 - w / 2, 70, w, 330); fill(ctx, WATER, 0.9)
        for k in range(6):
            ph = (T * 3 + k / 6) % 1.0
            circle(ctx, 45 + 60 * math.sin(k * 2.1) * ph, 400 + 20 * ph, 10 * (1 - ph) + 3); fill(ctx, WATER, 0.8)
    elif flow > 0.05:
        ph = (T * 1.3) % 1.0
        ctx.save(); ctx.translate(45, 90 + 260 * ph * ph); ctx.scale(1, 1.3); circle(ctx, 0, 0, 14); ctx.restore()
        fill(ctx, WATER, 0.9)
    ctx.restore()


def hill(ctx, P, T, y=1150):
    ctx.move_to(-800, y + 200); ctx.curve_to(100, y - 120, 600, y - 260, W + 800, y - 300); ctx.line_to(W + 800, H + 900)
    ctx.line_to(-800, H + 900); ctx.close_path()
    ctx.set_source(vgrad(ctx, 0, y - 300, 0, y + 900, [(0, P["grass"]), (1, P["grass_d"])])); ctx.fill_preserve(); ink(ctx, 4)


def town_on_hill(ctx, P, T, y=1150):
    hill(ctx, P, T, y)
    for k, (hx, hy, hs, col) in enumerate(((140, y + 120, 0.45, (0.92, 0.62, 0.48)), (420, y - 20, 0.45, (0.55, 0.70, 0.88)),
                                          (700, y - 110, 0.45, (0.95, 0.82, 0.48)), (960, y - 170, 0.45, (0.70, 0.86, 0.62)))):
        house2(ctx, hx, hy, hs, col)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico sube el depósito a lo alto de la torre con una cuerda (acción desde el fotograma 0).
    tt = reloj de la animación (en la última escena acaba en 0 para que el bucle empalme con el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    sky(ctx, T, P); ground(ctx, 1300, P)
    up = 0.55 + 0.45 * (1 - abs((T * 0.5) % 2 - 1))   # onda triangular: continua al cerrar el bucle
    tower(ctx, 600, 1300, 1.0, legs=700, level=0.0, T=T, tank_y=up)
    # cuerda + polea
    circle(ctx, 600, 520, 26); fill_ink(ctx, (0.55, 0.55, 0.62), 4)
    ty = 1300 - 700 * up - 300
    ctx.move_to(600, 520); ctx.line_to(600, ty); stroke(ctx, (0.85, 0.72, 0.45), 8)
    ctx.move_to(600, 520); ctx.line_to(250, 1050); stroke(ctx, (0.85, 0.72, 0.45), 8)
    worker(ctx, 230, 990, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.9 + 0.15 * math.sin(T * 8))
    ctx.restore()


# 0.03 "This guy built his water tank on top of a giant tower on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.80:
        hero(ctx, lt, T, dur, 1.18, 1.08)
    else:   # corte: torre = grifo a chorro ✓ / depósito enterrado = gotea ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.8, [(0, 1.08), (dur - 1.8, 1.0)]), W / 2, 820); sky(ctx, T, P)
        ground(ctx, 1100, P); ctx.restore()
        tower(ctx, 280, 1100, 0.55, legs=650, T=T)
        ctx.rectangle(560, 1100, 520, 400); fill(ctx, DIRT)
        buried(ctx, 800, 1250, 0.6)
        tap(ctx, 250, 820, 0.8, 1.0, T)
        tap(ctx, 760, 820, 0.8, 0.15, T)
        check(ctx, 330, 560, 0.8, pop(lt, 1.95), ok=True)
        check(ctx, 820, 560, 0.8, pop(lt, 2.15), ok=False)
    gancho(ctx, ["WHY ARE WATER TANKS", ("UP ON TOWERS?", WHITE)], T, t_fin=3.0, size=96)


# 4.15 "See, two crews are bringing water to a new town."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.0)]), W / 2, 1000)
    sky(ctx, T, P); town_on_hill(ctx, P, T, 1100)
    worker(ctx, 230, 1180, 0.65, T, col=KID, k=1, hat=YELLOW)
    worker(ctx, 850, 1000, 0.65, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95))
    ctx.restore()
    label(ctx, "NEW TOWN", W / 2, 300, pop(lt, 0.3), rgb=YELLOW, size=56)
    label(ctx, "THE KID'S CREW", 250, 1070, pop(lt, 0.5), rgb=(0.35, 0.60, 1.0), size=38)
    label(ctx, "RIVAL CREW", 850, 900, pop(lt, 0.75), rgb=RED, size=38)


# 6.56 "His boss sees him hauling the tank up a hundred feet. Kid, water goes in the ground."
def e3(ctx, lt, dur, T):
    P = pal(T)
    z = keyframes(lt, [(0, 1.0), (dur, 1.1)])
    ctx.save(); camera(ctx, z, W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P)
    up = 0.3 + 0.6 * ease(clamp((T - 7.4) / 2.2))
    tower(ctx, 640, 1300, 0.85, legs=820, level=0.0, T=T, tank_y=up)
    worker(ctx, 860, 990, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.9)
    worker(ctx, 210, 960, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 8.0 else "normal")
    ctx.restore()
    label(ctx, "BOSS", 210, 640, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 8.5:
        cota(ctx, 1000, 1290, 1000, 620, pop(lt, 8.5 - 6.56), "100 FT", rgb=YELLOW, size=46, dy=0)
    bubble(ctx, "KID, WATER GOES IN THE GROUND!", W / 2, 330, pop(lt, 9.26 - 6.56), size=42)


# 11.14 "But the kid keeps climbing."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.25), (dur, 1.1)]), W / 2, 650)
    sky(ctx, T, P); ground(ctx, 1500, P)
    tower(ctx, W / 2, 1500, 1.0, legs=900, level=0.0, T=T)
    cl = ease(clamp((T - 11.3) / 1.0))
    worker(ctx, W / 2 + 230, 900 - 260 * cl, 0.6, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2 + 230, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=44)


# 12.57 "The other crew buries their tank perfectly. Safe, cool and hidden. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1000, P)
    ctx.rectangle(150, 1000, 780, 430); fill_ink(ctx, DIRT, 4)
    dn = ease(clamp((T - 13.1) / 1.2))
    buried(ctx, W / 2, 820 + 380 * dn, 0.9)
    worker(ctx, 120, 700, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz")
    worker(ctx, 960, 700, 0.6, T, col=RIV, k=4, hat=(0.95, 0.95, 0.95), mood="feliz")
    if T > 16.2:
        for k in range(3):
            gent(ctx, 330 + k * 210, 640, 0.42, col=(0.20, 0.20, 0.30), hat=(k == 1))
            icon(ctx, "❤️", 370 + k * 210, 520, 90, pop(lt, 16.3 - 12.57 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    for k, (s, t) in enumerate((("SAFE", 14.76), ("COOL", 15.18), ("HIDDEN", 16.05))):
        label(ctx, s, 250 + k * 290, 1520 - 1100, pop(lt, t - 12.57), rgb=OKG, size=44)


# 17.10 "Then the town turns on the taps. Day one, the top floors drip. Week one, the hill gets nothing. By summer, every shower is dry."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P)
    town_on_hill(ctx, P, T, 1150)
    stage = 0 if T < 18.97 else (1 if T < 20.60 else (2 if T < 22.26 else 3))
    flow = (1.0, 0.15, 0.0, 0.0)[stage]
    ctx.restore()
    rrect(ctx, 240, 560, 600, 560, 40); fill_ink(ctx, (0.93, 0.90, 0.84), 5)   # pared del baño
    tap(ctx, 520, 700, 1.4, flow, T)
    if stage >= 2:
        icon(ctx, "😠", 300, 1000, 120, pop(lt, (20.6 if stage == 2 else 22.3) - 17.10))
    label(ctx, "RIVAL'S TOWN", W / 2, 1300, 1.0, rgb=RED, size=40)
    step = ("TAPS ON", "DAY 1", "WEEK 1", "SUMMER")[stage]
    cal(ctx, W / 2, 330, 0.7, "TIME", step, col=(0.95, 0.55, 0.15) if stage == 3 else RED)


# 24.36 "His boss runs to the kid's town. Every single tap is gushing."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P)
    town_on_hill(ctx, P, T, 1200)
    tower(ctx, 900, 900, 0.5, legs=650, T=T)
    bx = 80 + 260 * ease(clamp((T - 24.6) / 1.2))
    worker(ctx, bx, 1060, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 26 else "normal")
    for k, (hx, hy) in enumerate(((140, 1320), (420, 1180), (700, 1090))):
        tap(ctx, hx + 40, hy - 330, 0.65, 1.0 if T > 26.05 + 0.2 * k else 0.0, T)
    ctx.restore()
    label(ctx, "THE KID'S TOWN", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=44)
    if T > 26.6:
        check(ctx, W / 2, 1290, 1.0, pop(lt, 26.6 - 24.36), ok=True)


# 27.97 "You see, water pressure comes from height. The higher the tank, the harder it pushes through every pipe."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P)
    hi = ease(clamp((T - 30.1) / 0.9))
    legs = 350 + 420 * hi
    tower(ctx, 260, 1300, 0.6, legs=legs, T=T)
    ty = 1300 - legs * 0.6
    ctx.move_to(260, ty); ctx.line_to(260, 1260); ctx.line_to(800, 1260); ctx.line_to(800, 900); stroke(ctx, INKC, 26)
    ctx.move_to(260, ty); ctx.line_to(260, 1260); ctx.line_to(800, 1260); ctx.line_to(800, 900); stroke(ctx, (0.62, 0.66, 0.74), 16)
    # chorro que sale arriba de la tubería: más fuerte cuanto más alto
    hgt = 120 + 360 * hi
    w = 16 + 20 * hi
    ctx.rectangle(800 - w / 2, 900 - hgt, w, hgt); fill(ctx, WATER, 0.9)
    for k in range(5):
        ph = (T * 2.5 + k / 5) % 1.0
        circle(ctx, 800 + 70 * math.sin(k * 1.7) * ph, 900 - hgt - 30 * ph, 12 * (1 - ph) + 4); fill(ctx, WATER, 0.85)
    for k in range(3):   # flechas de empuje dentro de la tubería
        p = (T * 0.8 + k / 3) % 1.0
        arrow(ctx, 260, ty + (1260 - ty) * p, 260, ty + (1260 - ty) * p + 70, 1.0, rgb=YELLOW, w=8)
    ctx.restore()
    label(ctx, "HEIGHT = PUSH", W / 2, 300, pop(lt, 29.59 - 27.97), rgb=YELLOW, size=60)
    if T > 30.1:
        cota(ctx, 90, 1290, 90, ty + 30, hi, "HIGHER", rgb=YELLOW, size=40, dy=0)


# 32.80 "Like a water bottle with a straw. Lift it higher, and it squirts harder."
def bottle(ctx, x, y, s, squirt, T):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -300, 220, 420, 50); fill_ink(ctx, (0.80, 0.92, 1.0), 5)
    ctx.save(); rrect(ctx, -110, -300, 220, 420, 50); ctx.clip(); ctx.rectangle(-110, -150, 220, 270); fill(ctx, WATER, 0.55); ctx.restore()
    rrect(ctx, -60, -350, 120, 60, 14); fill_ink(ctx, (0.30, 0.55, 0.95), 4)
    # pajita que sale por abajo y dobla hacia la derecha
    ctx.move_to(0, 120); ctx.line_to(0, 200); ctx.line_to(160, 200); stroke(ctx, INKC, 24)
    ctx.move_to(0, 120); ctx.line_to(0, 200); ctx.line_to(160, 200); stroke(ctx, (1.0, 0.45, 0.55), 15)
    L = 80 + 420 * squirt
    for k in range(9):
        u = k / 8
        px = 170 + L * u
        py = 200 + (1 - squirt * 0.7) * 260 * u * u
        circle(ctx, px + 6 * math.sin(T * 20 + k), py, 14 - 6 * u); fill(ctx, WATER, 0.9)
    ctx.restore()


def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P)
    ctx.restore()
    up = ease(clamp((T - 34.25) / 0.6))
    bottle(ctx, 300, 1150 - 450 * up, 1.0, 0.15 + 0.85 * up, T)
    worker(ctx, 830, 1000, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.5)
    label(ctx, "LOW = WEAK", 300, 300, pop(lt, 0.3) * (1 - up), rgb=RED, size=50)
    label(ctx, "HIGH = STRONG", 420, 300, up, rgb=OKG, size=54)


# 36.02 "In other words, the tower wasn't holding the water. It was pushing it."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 900)
    sky(ctx, T, P); ground(ctx, 1350, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    tower(ctx, W / 2, 1350, 0.9, legs=720, T=T)
    for k in range(3):
        p = (T * 1.2 + k / 3) % 1.0
        arrow(ctx, W / 2, 800 + 450 * p, W / 2, 870 + 450 * p, 1.0, rgb=YELLOW, w=14)
    ctx.restore()
    stamp(ctx, "PUSHING", W / 2, 300, (T - 39.03) / 0.25, col=OKG, size=110)


# 39.72 "That's why the water tank in your town stands on legs."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P)
    for k, (hx, col) in enumerate(((150, (0.92, 0.62, 0.48)), (420, (0.55, 0.70, 0.88)), (930, (0.95, 0.82, 0.48)))):
        house2(ctx, hx, 1250, 0.5, col)
    tower(ctx, 680, 1250, 0.75, legs=700, T=T, name="TOWN")
    ctx.restore()
    label(ctx, "YOUR TOWN", W / 2, 300, pop(lt, 40.88 - 39.72), rgb=YELLOW, size=56)
    for k, ax in enumerate((560, 800)):
        arrow(ctx, ax + (-150 if k == 0 else 150), 1300, ax + (-10 if k == 0 else 10), 1100, clamp((T - 41.6 - 0.12 * k) / 0.3), rgb=YELLOW, w=12)


# 42.32 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.06, 1.18, tt=lt - dur)


ESCENAS = [(0.0, e1), (4.15, e2), (6.56, e3), (11.14, e4), (12.57, e5), (17.10, e6), (24.36, e7), (27.97, e8),
           (32.80, e9), (36.02, e10), (39.72, e11), (42.32, e12)]

SFX = [(0.1, "tick"), (1.8, "thud"), (1.95, "ding"), (2.15, "pop"), (4.1, "whoosh"), (7.4, "rise"), (9.26, "drum"),
       (11.3, "tick"), (12.5, "whoosh"), (13.1, "thud"), (16.3, "pop"), (17.1, "whoosh"), (18.4, "squish"), (18.97, "tick"),
       (20.6, "tick"), (22.26, "thud"), (24.3, "whoosh"), (26.05, "squish"), (26.6, "ding"), (27.95, "whoosh"),
       (30.1, "rise"), (32.75, "whoosh"), (34.25, "squish"), (35.98, "thud"), (39.03, "thud"), (39.7, "whoosh"),
       (41.6, "pop"), (42.3, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ground(ctx, 1500, P)
    tower(ctx, W / 2, 1500, 1.0, legs=700, T=T)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY IS IT", ("UP THERE?", WHITE)], y=260, size=170)
    thumb_circle(ctx, W / 2, 650, 300, 220)
