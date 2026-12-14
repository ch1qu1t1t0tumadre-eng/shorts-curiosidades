"""v89 (EN) formato «historia»: por qué el suelo de la ducha lleva azulejos pequeñitos (mosaico).
Las juntas de lechada dan tracción con el suelo mojado y jabonoso (y las piezas pequeñas se adaptan a la pendiente
hacia el desagüe). Fuentes: Fireclay Tile «Why mosaic shower floor tile is the perfect choice» (1x1 = lo más
antideslizante por la cantidad de juntas); Houzz «What to use for the shower floor» (juntas = tracción; piezas ≤ 6")."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.13, 35.31)   # "You see" -> "...tread on your sneakers."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILEK = (0.55, 0.80, 0.85)     # mosaico del chico (turquesa)
SLAB = (0.93, 0.93, 0.96)      # losa del rival (blanca brillante)
GROUT = (0.42, 0.45, 0.50)
WATER = (0.45, 0.70, 1.0)
WALL = (0.86, 0.92, 0.95)
GRAND = (0.62, 0.62, 0.66)


def bath_bg(ctx, wall=WALL, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 140):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.10), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.80, 0.84, 0.88), 5)


def tile_floor(ctx, x, y, w, h, cell=None, col=TILEK, prog=1.0, wet=0.0, T=0.0, drain=True):
    """Suelo de ducha visto desde arriba. cell=None -> losa lisa. prog 0..1 = cuántas juntas ya cortadas (de izq. a der.)."""
    ctx.save()
    rrect(ctx, x, y, w, h, 18); fill_ink(ctx, col if cell else SLAB, 6)
    rrect(ctx, x, y, w, h, 18); ctx.clip()
    if cell:
        xc = x + w * prog
        gx = x + cell
        while gx < xc:
            ctx.rectangle(gx - 4, y, 8, h); fill(ctx, GROUT); gx += cell
        gy = y + cell
        while gy < y + h:
            ctx.rectangle(x, gy - 4, xc - x, 8); fill(ctx, GROUT); gy += cell
    else:
        ctx.move_to(x + 60, y + h - 80); ctx.line_to(x + w * 0.45, y + 60); stroke(ctx, WHITE, 30, 0.6)
    if wet > 0:
        for k in range(7):
            ellipse(ctx, x + 80 + (k * 137) % (w - 160), y + 80 + (k * 211) % (h - 160), 50, 22); fill(ctx, WATER, 0.45 * wet)
    if drain:
        circle(ctx, x + w / 2, y + h / 2, 46); fill_ink(ctx, (0.70, 0.72, 0.76), 4)
        for k in range(-2, 3):
            ctx.rectangle(x + w / 2 + 14 * k - 3, y + h / 2 - 26, 6, 52); fill(ctx, INKC, 0.7)
    ctx.restore()


def person(ctx, x, y, s, T, col, mood="normal", fall=0.0, slide=0.0, k=4):
    """worker apoyado en (x, y) = pies; fall 0..1 lo tumba hacia atrás, slide desplaza los pies."""
    ctx.save(); ctx.translate(x + slide, y); ctx.rotate(-1.45 * fall)
    worker(ctx, 0, -300 * s, s, T, col=col, k=k, mood=mood, hat_kind="none")
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico empuja un rodillo cortador por una losa gigante y va dejando una cuadrícula de azulejos diminutos."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx, floor_y=1500)
    q = 0.5 + 0.5 * math.sin(T * 2.2)
    tile_floor(ctx, 70, 520, 940, 760, cell=78, prog=0.25 + 0.4 * q, T=T, drain=False)
    rx = 70 + 940 * (0.25 + 0.4 * q)
    rrect(ctx, rx - 34, 500, 68, 800, 30); fill_ink(ctx, (0.95, 0.55, 0.20), 6)        # rodillo
    for j in range(6):
        ctx.rectangle(rx - 34, 540 + 130 * j, 68, 10); fill(ctx, INKC, 0.6)
    ctx.move_to(rx, 900); ctx.line_to(rx + 140, 820); stroke(ctx, INKC, 18)
    worker(ctx, rx + 200, 640, 0.85, T, col=KID, k=1, mood="feliz", arm=0.8, hat_kind="none")
    for j in range(3):
        qq = (T * 2 + j / 3) % 1.0
        circle(ctx, rx - 20 - 60 * qq, 520 + 260 * j, 9 * (1 - qq) + 2); fill(ctx, WHITE, 1 - qq)
    ctx.restore()


# 0.03 "This guy cut his shower floor into tiny squares on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: pie firme sobre mosaico ✓ / pie resbalando sobre losa lisa ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        tile_floor(ctx, 20, 760, 500, 480, cell=70, wet=1.0, drain=False)
        person(ctx, 270, 1080, 0.8, T, (0.45, 0.70, 0.45), mood="feliz")
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        tile_floor(ctx, 560, 760, 500, 480, cell=None, wet=1.0, drain=False)
        f = clamp((T - 1.9) / 0.5)
        person(ctx, 800, 1080, 0.8, T, GRAND, mood="shock", fall=0.7 * f, slide=90 * f)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1270, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1270, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY SO MANY", ("TINY TILES?", WHITE)], T, t_fin=2.8, size=100)


# 3.81 "See, two crews are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.68, 0.45))
    for bx, col, name in ((280, KID, "KID'S CREW"), (800, RIV, "RIVAL CREW")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.move_to(-240, -420); ctx.line_to(0, -620); ctx.line_to(240, -420); ctx.close_path(); fill_ink(ctx, mix(col, INKC, 0.2), 5)
        ctx.rectangle(-210, -420, 420, 420); fill_ink(ctx, (0.95, 0.92, 0.86), 5)
        rrect(ctx, -60, -170, 120, 170, 8); fill_ink(ctx, (0.55, 0.40, 0.30), 4)
        rrect(ctx, -170, -340, 100, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, 70, -340, 100, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -180, -760, 360, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -720, 42, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST SHOWER", W / 2, 300, pop(lt, 4.29 - 3.81), rgb=YELLOW, size=56)


# 5.27 "His boss sees the tiles. Kid, that's a thousand lines to clean."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx, floor_y=1500)
    tile_floor(ctx, 380, 700, 620, 600, cell=62)
    worker(ctx, 190, 900, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.2 else "normal", look=1)
    if T > 8.01:
        text(ctx, "1,000", 690, 1000, 150, RED)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THAT'S A THOUSAND LINES TO CLEAN!", W / 2, 330, pop(lt, 6.86 - 5.27), size=44)


# 8.83 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    bath_bg(ctx, floor_y=1500)
    pr = 0.15 + 0.85 * clamp((T - 8.9) / 1.3)
    tile_floor(ctx, 70, 600, 700, 680, cell=70, prog=pr, drain=False)
    rx = 70 + 700 * pr
    rrect(ctx, rx - 30, 580, 60, 720, 28); fill_ink(ctx, (0.95, 0.55, 0.20), 5)
    worker(ctx, 880, 700, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.21 "The other crew lays one giant, smooth slab. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.96, 0.88, 0.88), floor_y=1500)
    tile_floor(ctx, 70, 640, 680, 640, cell=None, drain=False)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 300, 800, 90 + 30 * tw, pop(lt, 12.43 - 10.21))
    worker(ctx, 900, 760, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 13.15:
        for k in range(3):
            icon(ctx, "❤️", 250 + k * 200, 560, 100, pop(lt, 13.15 - 10.21 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "ONE SMOOTH SLAB", W / 2, 420, pop(lt, 12.23 - 10.21), rgb=YELLOW, size=52)


# 13.99 "Then the families move in."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.68, 0.45))
    ctx.move_to(160, 700); ctx.line_to(540, 420); ctx.line_to(920, 700); ctx.close_path(); fill_ink(ctx, (0.70, 0.30, 0.28), 5)
    ctx.rectangle(200, 700, 680, 550); fill_ink(ctx, (0.95, 0.92, 0.86), 5)
    rrect(ctx, 480, 1030, 120, 220, 8); fill_ink(ctx, (0.55, 0.40, 0.30), 4)
    for i, c in enumerate(((0.45, 0.70, 0.45), (0.85, 0.55, 0.75), GRAND)):
        if T > 14.3 + 0.25 * i:
            person(ctx, 300 + 220 * i - 30 * (T - 14.0), 1250, 0.55 if i != 1 else 0.45, T, c, mood="feliz", k=i)
    ctx.restore()
    label(ctx, "MOVE-IN DAY", W / 2, 300, pop(lt, 14.55 - 13.99), rgb=YELLOW, size=58)


# 15.42 "Day one, perfect. Week one, a little slide on the soap. By month one, grandpa steps in,
#        his foot shoots out, and he hits the floor."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.45 else (1 if T < 18.47 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.96, 0.88, 0.88), floor_y=1500)
    tile_floor(ctx, 90, 1000, 900, 340, cell=None, wet=1.0 if stage else 0.4, drain=False)
    for k in range(10):
        q = (T * 1.5 + k / 10) % 1.0
        ctx.move_to(200 + 75 * k, 450 + 500 * q); ctx.line_to(200 + 75 * k, 480 + 500 * q); stroke(ctx, WATER, 6, 0.7)
    circle(ctx, 540, 420, 50); fill_ink(ctx, (0.75, 0.77, 0.80), 4)
    if stage == 0:
        person(ctx, 540, 1180, 0.85, T, (0.45, 0.70, 0.45), mood="feliz")
    elif stage == 1:
        sl = 50 * math.sin(clamp((T - 17.66) / 0.5) * math.pi)
        rrect(ctx, 380, 1200, 90, 44, 18); fill_ink(ctx, (0.98, 0.80, 0.90), 3)
        person(ctx, 540, 1180, 0.85, T, (0.85, 0.55, 0.75), mood="shock" if T > 17.66 else "feliz", slide=sl, k=2)
    else:
        f = clamp((T - 20.8) / 0.5)
        hit = clamp((T - 21.56) / 0.2)
        person(ctx, 540, 1180 + 60 * hit, 0.85, T, GRAND, mood="shock" if T > 20.8 else "normal", fall=1.0 * f, slide=160 * f, k=3)
        if T > 21.75:
            icon(ctx, "💥", 420, 1160, 150, pop(lt, 21.75 - 15.42))
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S SHOWER", step, col=RED)
    if stage == 0 and T > 16.12:
        label(ctx, "PERFECT", W / 2, 620, pop(lt, 16.12 - 15.42), rgb=OKG, size=58)
    if stage == 1 and T > 17.66:
        label(ctx, "SLIDE!", W / 2, 620, pop(lt, 17.66 - 15.42), rgb=RED, size=58)
    if stage == 2:
        label(ctx, "GRANDPA", W / 2, 620, pop(lt, 19.34 - 15.42), rgb=YELLOW, size=56)


# 22.18 "In the kid's shower, nobody slips."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx, floor_y=1500)
    tile_floor(ctx, 90, 1000, 900, 340, cell=56, wet=1.0, drain=False)
    for k in range(10):
        q = (T * 1.5 + k / 10) % 1.0
        ctx.move_to(200 + 75 * k, 450 + 500 * q); ctx.line_to(200 + 75 * k, 480 + 500 * q); stroke(ctx, WATER, 6, 0.7)
    person(ctx, 540, 1180, 0.85, T, GRAND, mood="feliz", k=3)
    ctx.restore()
    label(ctx, "THE KID'S SHOWER", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=50)
    if T > 23.18:
        label(ctx, "NOBODY SLIPS", W / 2, 420, pop(lt, 23.18 - 22.18), rgb=OKG, size=58)


def sole(ctx, x, y, s, edges=False):
    """Suela de un pie (vista de lado) en (x, y) = parte de abajo."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-260, 0); ctx.curve_to(-280, -120, -200, -200, -60, -200); ctx.line_to(200, -220)
    ctx.curve_to(290, -220, 300, -60, 260, 0); ctx.close_path(); fill_ink(ctx, (0.96, 0.78, 0.66), 6)
    ctx.restore()


# 24.13 "You see, soapy water makes a thin film between your foot and a smooth tile, and you glide like a puck on ice."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    glide = 0 if T < 28.08 else 160 * clamp((T - 28.08) / 0.8)
    if T < 28.85:
        rrect(ctx, 60, 1000, 960, 160, 16); fill_ink(ctx, SLAB, 6)
        film = clamp((T - 25.59) / 0.5)
        ctx.rectangle(60, 972, 960, 28 * film); fill(ctx, WATER, 0.85)
        sole(ctx, 520 + glide, 972 - 4, 1.0)
        if T > 28.08:
            arrow(ctx, 380 + glide, 760, 700 + glide, 760, 1.0, rgb=YELLOW, w=16)
    else:   # disco de hockey sobre hielo
        rrect(ctx, 60, 1000, 960, 160, 16); fill_ink(ctx, (0.85, 0.95, 1.0), 6)
        px = 200 + 500 * clamp((T - 28.92) / 0.8)
        ellipse(ctx, px, 975, 110, 34); fill_ink(ctx, (0.12, 0.12, 0.14), 5)
        arrow(ctx, px - 300, 880, px - 120, 880, 1.0, rgb=YELLOW, w=14)
    ctx.restore()
    if T < 28.85:
        label(ctx, "THIN WATER FILM", W / 2, 300, pop(lt, 25.59 - 24.13), rgb=(0.50, 0.75, 1.0), size=56)
        if T > 28.08:
            label(ctx, "GLIDE", W / 2, 1290, pop(lt, 28.08 - 24.13), rgb=RED, size=60)
    else:
        label(ctx, "PUCK ON ICE", W / 2, 300, pop(lt, 28.92 - 24.13), rgb=YELLOW, size=58)


# 29.79 "Every grout line is a groove. It breaks that film and gives your foot an edge to grip."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    for k in range(6):
        rrect(ctx, 60 + 165 * k, 1000, 145, 160, 10); fill_ink(ctx, TILEK, 5)
        if k < 5:
            ctx.rectangle(205 + 165 * k, 1030, 20, 130); fill(ctx, GROUT)
    br = clamp((T - 31.70) / 0.5)
    for k in range(6):
        ctx.rectangle(60 + 165 * k + 15 * br, 975, 145 - 30 * br, 25); fill(ctx, WATER, 0.85 * (1 - 0.6 * br))
    sole(ctx, 520, 970, 1.0)
    if T > 30.38:
        for k in range(5):
            arrow(ctx, 215 + 165 * k, 880, 215 + 165 * k, 1010, pop(lt, 30.38 - 29.79 + 0.08 * k), rgb=YELLOW, w=10)
    ctx.restore()
    label(ctx, "GROUT = GROOVES", W / 2, 300, pop(lt, 30.12 - 29.79), rgb=YELLOW, size=56)
    if T > 33.36:
        label(ctx, "GRIP", W / 2, 1290, pop(lt, 33.36 - 29.79), rgb=OKG, size=64)


# 34.00 "Like the tread on your sneakers."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.save(); ctx.translate(W / 2, 950); ctx.rotate(0.15 * math.sin(T * 2))
    rrect(ctx, -170, -420, 340, 840, 170); fill_ink(ctx, (0.95, 0.95, 0.97), 7)
    for k in range(9):
        rrect(ctx, -130, -360 + 85 * k, 260, 34, 14); fill_ink(ctx, (0.25, 0.27, 0.32), 3)
    ctx.restore()
    ctx.restore()
    label(ctx, "SNEAKER TREAD", W / 2, 300, pop(lt, 34.26 - 34.00), rgb=YELLOW, size=56)


# 35.31 "In other words, the lines weren't a mess. They were brakes."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx, floor_y=1500)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    tile_floor(ctx, 120, 620, 840, 680, cell=70, wet=0.6)
    ctx.restore()
    if T < 37.51:
        stamp(ctx, "A MESS?", W / 2, 400, (T - 37.0) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "BRAKES", W / 2, 400, (T - 37.85) / 0.25, col=OKG, size=130)


# 38.44 "That's why your shower floor has tiny tiles."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, floor_y=1500)
    tile_floor(ctx, 120, 620, 840, 680, cell=70, wet=0.6)
    if T > 39.92:
        thumb_circle(ctx, 400, 860, 200, 140)
    ctx.restore()
    label(ctx, "YOUR SHOWER FLOOR", W / 2, 300, pop(lt, 39.04 - 38.44), rgb=YELLOW, size=56)


# 41.01 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.81, e2), (5.27, e3), (8.83, e4), (10.21, e5), (13.99, e6), (15.42, e7), (22.18, e8),
           (24.13, e9), (29.79, e10), (34.00, e11), (35.31, e12), (38.44, e13), (41.01, e14)]

SFX = [(0.3, "squish"), (1.0, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.1, "thud"),
       (3.77, "whoosh"), (4.29, "pop"), (5.23, "whoosh"), (6.2, "tick"), (6.86, "drum"), (8.01, "thud"), (8.79, "whoosh"),
       (9.5, "squish"), (10.17, "whoosh"), (12.43, "pop"), (13.15, "pop"), (13.95, "whoosh"), (14.55, "pop"),
       (15.38, "whoosh"), (16.12, "ding"), (16.45, "tick"), (17.66, "squish"), (18.47, "tick"), (20.8, "squish"),
       (21.56, "thud"), (22.14, "whoosh"), (23.18, "ding"), (24.09, "whoosh"), (25.59, "squish"), (28.08, "rise"),
       (28.92, "whoosh"), (29.75, "whoosh"), (30.38, "pop"), (31.70, "crack"), (33.36, "ding"), (33.96, "whoosh"),
       (37.0, "thud"), (37.85, "thud"), (38.40, "whoosh"), (39.92, "pop"), (40.97, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1700)
    tile_floor(ctx, 80, 640, 920, 1000, cell=76, wet=0.6)
    thumb_circle(ctx, 360, 900, 220, 160)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY SO MANY", ("TINY TILES?", WHITE)], y=260, size=150)
