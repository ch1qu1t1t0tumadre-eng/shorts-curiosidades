"""v74 (EN) formato «historia»: por qué el tubo de muchos bolígrafos tiene un agujerito en el lateral.
El boli es casi hermético: al salir la tinta, si no entra aire detrás, baja la presión dentro y la tinta deja de salir.
El agujero iguala la presión de dentro y de fuera (BIC citado en nowiknow.com; Snopes). No confundir con el agujero
del capuchón (seguridad contra atragantamientos)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(23.23, 35.11)   # "You see" -> "...top of a straw."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
INKB = (0.15, 0.30, 0.85)
BARREL = (0.85, 0.93, 1.0)
WALLP = (0.92, 0.88, 0.96)
DESK = (0.80, 0.62, 0.42)


def room_bg(ctx, wall=WALLP, floor_y=1300):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-260, W + 300, 150):
        ctx.rectangle(x, -300, 6, floor_y + 300); fill(ctx, mix(wall, INKC, 0.06))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.50, 0.60), 5)


def pen(ctx, x, y, s, rot=0.0, hole=True, lvl=0.8, gap=0.0, air=0.0, T=0.0, body=BARREL, fat=1.0):
    """Boli tumbado (punta a la derecha). lvl = cuánto del tubo tiene tinta (desde la punta).
    gap = hueco vacío entre la tinta y el tapón trasero (se ve como vacío). air = flechas de aire entrando."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s * fat)
    soft_shadow(ctx, 0, 70, 420, 18, 0.22)
    # tubo de tinta
    rrect(ctx, -380, -16, 700, 32, 14); fill(ctx, (0.96, 0.96, 0.98))
    L = 700 * lvl
    rrect(ctx, 320 - L, -16, L, 32, 14); fill(ctx, INKB)
    if gap > 0:
        ctx.rectangle(320 - L - 120 * gap, -16, 120 * gap, 32); fill(ctx, (0.95, 0.30, 0.30), 0.35)
    # cuerpo transparente hexagonal
    ctx.move_to(-420, -50); ctx.line_to(330, -50); ctx.line_to(330, 50); ctx.line_to(-420, 50); ctx.close_path()
    fill(ctx, body, 0.45); ctx.move_to(-420, -50); ctx.line_to(330, -50); ctx.line_to(330, 50); ctx.line_to(-420, 50); ctx.close_path(); ink(ctx, 5)
    ctx.move_to(-420, -18); ctx.line_to(330, -18); stroke(ctx, WHITE, 6, 0.6)
    rrect(ctx, -470, -42, 60, 84, 12); fill_ink(ctx, INKB, 4)          # tapón trasero
    ctx.move_to(330, -50); ctx.line_to(450, -10); ctx.line_to(450, 10); ctx.line_to(330, 50); ctx.close_path()
    fill_ink(ctx, (0.92, 0.92, 0.95), 5)                                # cono
    ctx.move_to(450, -8); ctx.line_to(500, -3); ctx.line_to(500, 3); ctx.line_to(450, 8); ctx.close_path(); fill_ink(ctx, (0.70, 0.72, 0.78), 3)
    circle(ctx, 503, 0, 6); fill(ctx, INKC)
    if hole:
        circle(ctx, -40, -36, 10); fill_ink(ctx, INKC, 3)
    if air > 0:
        for j in range(3):
            q = (T * 1.6 + j / 3) % 1.0
            circle(ctx, -40 - 10 * j, -140 + 100 * q, 10); fill(ctx, WHITE, air * (1 - q))
        arrow(ctx, -40, -190, -40, -60, air, rgb=(0.6, 0.9, 1.0), w=10)
    ctx.restore()


def hole_xy(x, y, s, rot, fat=1.0):
    px, py = -40 * s, -36 * s * fat
    return x + px * math.cos(rot) - py * math.sin(rot), y + px * math.sin(rot) + py * math.cos(rot)


def pin(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-5, 0); ctx.line_to(0, 40); ctx.line_to(5, 0); ctx.line_to(5, -200); ctx.line_to(-5, -200); ctx.close_path()
    fill_ink(ctx, (0.80, 0.82, 0.86), 3)
    circle(ctx, 0, -215, 26); fill_ink(ctx, RED, 4)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    ctx.rectangle(120, -760, 70, 220); fill_ink(ctx, (0.70, 0.68, 0.66), 4)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pincha un agujerito en un boli gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    room_bg(ctx)
    worker(ctx, 820, 470, 0.9, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.9, hat_kind="none")
    pen(ctx, 515, 1000, 1.08, rot=-0.22, hole=True, fat=1.9)
    ph = 0.5 + 0.5 * math.sin(T * 10)
    hx, hy = hole_xy(515, 1000, 1.08, -0.22, 1.9)
    pin(ctx, hx, hy - 30 * ph - 10, 1.8, rot=0.15)
    ctx.restore()


# 0.03 "This guy poked a tiny hole in every pen on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con agujero escribe ✓ / sellado, la línea se apaga ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.08), (dur - 1.65, 1.0)]), W / 2, 900)
        room_bg(ctx)
        g = clamp((T - 1.7) / 1.3)
        for k, (yy, ok) in enumerate(((640, True), (1080, False))):
            rrect(ctx, 80, yy - 150, 720, 300, 16); fill_ink(ctx, WHITE, 4)
            ctx.move_to(120, yy + 60)
            for i in range(40):
                xx = 120 + 600 * g * i / 39
                ctx.line_to(xx, yy + 60 + 18 * math.sin(i * 0.9))
            stroke(ctx, INKB, 10, 1.0 if ok else max(0.05, 1 - 1.2 * g))
            pen(ctx, 120 + 600 * g, yy - 40, 0.45, rot=-0.9 + math.pi, hole=ok)
        ctx.restore()
        check(ctx, 920, 640, 1.5, pop(lt, 1.80), ok=True)
        check(ctx, 920, 1080, 1.5, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THIS", ("TINY HOLE?", WHITE)], T, t_fin=2.8, size=92)


# 3.53 "See, two pen companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S PENS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL PENS")
    ctx.restore()
    label(ctx, "BEST PEN", W / 2, 300, pop(lt, 4.21 - 3.53), rgb=YELLOW, size=58)


# 5.27 "His boss sees the hole. Kid, the ink will leak out."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    room_bg(ctx)
    pen(ctx, 600, 1050, 0.85, hole=True)
    worker(ctx, 190, 640, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.29 else "normal", look=1)
    if T > 6.29:
        thumb_circle(ctx, 600 - 0.85 * 40, 1050 - 0.85 * 36, 70, 60)
    ctx.restore()
    label(ctx, "BOSS", 190, 440, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THE INK WILL LEAK!", W / 2, 330, pop(lt, 6.61 - 5.27), size=50)


# 8.12 "But the kid keeps poking."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    room_bg(ctx)
    for k in range(3):
        pen(ctx, 370, 620 + k * 250, 0.5, hole=T > 8.42 + 0.3 * k)
    worker(ctx, 860, 760, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.53 "The other company makes perfect, sealed pens. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room_bg(ctx, wall=(0.96, 0.86, 0.86))
    for k in range(3):
        pen(ctx, 370, 620 + k * 250, 0.5, hole=False, body=(1.0, 0.85, 0.85))
        tw = 0.5 + 0.5 * math.sin(T * 6 + k * 2)
        icon(ctx, "✨", 600, 560 + k * 250, 60 + 20 * tw, 1.0)
    worker(ctx, 880, 760, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.04:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1250, 100, pop(lt, 12.04 - 9.53 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL PENS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECTLY SEALED", W / 2, 420, pop(lt, 11.30 - 9.53), rgb=YELLOW, size=48)


def desk_student(ctx, x, y, s, T, col, mood="normal", k=0, paper=1.0, sweat=0.0, hand=0.0):
    worker(ctx, x, y, s, T, col=col, k=k, mood=mood, hat_kind="none", arm=hand)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -200, 140, 400, 60, 10); fill_ink(ctx, DESK, 4)
    ctx.rectangle(-170, 200, 24, 200); fill_ink(ctx, mix(DESK, INKC, 0.3), 3)
    ctx.rectangle(146, 200, 24, 200); fill_ink(ctx, mix(DESK, INKC, 0.3), 3)
    rrect(ctx, -110, 100, 220, 50, 6); fill_ink(ctx, WHITE, 3)
    if sweat > 0:
        for j in range(3):
            q = (T * 1.5 + j / 3) % 1.0
            ellipse(ctx, 70 + 15 * j, -40 + 60 * q, 9, 13); fill(ctx, (0.55, 0.80, 1.0), sweat * (1 - q))
    ctx.restore()


# 13.14 "Then the exams start."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room_bg(ctx, wall=(0.80, 0.88, 0.82))
    rrect(ctx, 160, 260, 760, 300, 14); fill_ink(ctx, (0.18, 0.32, 0.26), 6)
    text(ctx, "FINAL EXAM", W / 2, 410, 84, WHITE, shadow=False)
    for k in range(3):
        desk_student(ctx, 200 + k * 340, 800, 0.62, T, RIV if k != 1 else KID, k=k)
    ctx.restore()
    digital_clock(ctx, "60:00", W / 2, 640, 0.8, pop(lt, 13.52 - 13.14))


def paper_line(ctx, x, y, w, a, wob=1.0):
    ctx.move_to(x, y)
    for i in range(30):
        ctx.line_to(x + w * i / 29, y + 14 * math.sin(i * 1.1) * wob)
    stroke(ctx, INKB, 9, a)


# 14.41 "Page one, smooth. Page five, the lines get faint. By page ten, their pens are dead, still half full of ink."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.58 else (1 if T < 17.48 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    room_bg(ctx, wall=(0.80, 0.88, 0.82))
    if stage < 2:
        rrect(ctx, 140, 560, 800, 640, 18); fill_ink(ctx, WHITE, 5)
        for i in range(6):
            ctx.move_to(180, 640 + i * 90); ctx.line_to(900, 640 + i * 90); stroke(ctx, (0.75, 0.85, 1.0), 3)
        a = 1.0 if stage == 0 else 0.25
        n = 4 if stage == 0 else 3
        for i in range(n):
            paper_line(ctx, 200, 620 + i * 90, 640 if i < n - 1 else 640 * clamp((T - lt + 0.5) / 2), a)
        pen(ctx, 760, 820 + (n - 1) * 90 - 60, 0.5, rot=-0.9 + math.pi, hole=False, body=(1.0, 0.85, 0.85))
    else:
        desk_student(ctx, W / 2, 640, 1.05, T, RIV, mood="shock", sweat=1.0, hand=1.0)
        pen(ctx, W / 2, 1180, 0.6, hole=False, lvl=0.5, body=(1.0, 0.85, 0.85))
    ctx.restore()
    step = ("PAGE 1", "PAGE 5", "PAGE 10")[stage]
    cal(ctx, W / 2, 360, 0.7, "RIVAL'S PENS", step, col=RED)
    if stage == 0:
        label(ctx, "SMOOTH", W / 2, 1290, pop(lt, 15.00 - 14.41), rgb=OKG, size=56)
    if stage == 1:
        label(ctx, "FAINT", W / 2, 1290, pop(lt, 17.03 - 14.41), rgb=RED, size=58)
    if stage == 2:
        label(ctx, "DEAD", 220, 1060, pop(lt, 19.11 - 14.41), rgb=RED, size=54)
        label(ctx, "HALF FULL", W / 2, 1300, pop(lt, 19.82 - 14.41), rgb=YELLOW, size=54)


# 20.66 "His boss checks the kid's pens. Still writing."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    room_bg(ctx, wall=(0.80, 0.88, 0.82))
    desk_student(ctx, 330, 700, 0.95, T, KID, mood="feliz", k=1)
    worker(ctx, 820, 640, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 21.83 else "normal", look=-1)
    pen(ctx, 330, 1180, 0.55, hole=True)
    ctx.restore()
    label(ctx, "THE KID'S PENS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "STILL WRITING", W / 2, 1300, pop(lt, 22.38 - 20.66), rgb=OKG, size=56)


# 23.23 "You see, as ink flows out of a sealed pen, nothing fills the space behind it. The pressure inside drops,
#        and the ink gets stuck."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bg_dark(ctx, T)
    flow = clamp((T - 23.8) / 3.5)
    stuck = T > 29.31
    ink_l = 0.8 - 0.25 * flow
    pen(ctx, 525, 900, 1.05, hole=False, lvl=ink_l, gap=flow, body=(1.0, 0.85, 0.85), fat=1.9)
    if not stuck:
        for j in range(4):   # gotas saliendo por la punta
            q = (T * 1.8 + j / 4) % 1.0
            circle(ctx, 525 + 1.05 * 505 + 20 * q, 900 + 80 * q, 11); fill(ctx, INKB, 1 - q)
    ctx.restore()
    label(ctx, "SEALED PEN", W / 2, 330, pop(lt, 0.2), rgb=RED, size=54)
    gx = 525 + 1.05 * (320 - 700 * ink_l - 60)
    if T > 26.24:
        label(ctx, "EMPTY SPACE", max(260, gx), 700, pop(lt, 26.24 - 23.23), rgb=YELLOW, size=46)
    if T > 27.43:
        label(ctx, "PRESSURE ↓", W / 2, 1120, pop(lt, 27.43 - 23.23), rgb=RED, size=54)
    if stuck:
        stamp(ctx, "STUCK", W / 2, 1270, (T - 29.31) / 0.25, col=RED, size=90)


# 29.98 "The tiny hole lets air sneak in behind the ink, so it keeps flowing."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    pen(ctx, 525, 950, 1.05, hole=True, lvl=0.6, air=pop(lt, 31.11 - 29.98), T=T, fat=1.9)
    if T > 32.6:
        for j in range(4):
            q = (T * 1.8 + j / 4) % 1.0
            circle(ctx, 525 + 1.05 * 505 + 20 * q, 950 + 80 * q, 11); fill(ctx, INKB, 1 - q)
    ctx.restore()
    label(ctx, "TINY HOLE", W / 2, 330, pop(lt, 30.50 - 29.98), rgb=YELLOW, size=56)
    if T > 31.11:
        label(ctx, "AIR IN", 510, 640, pop(lt, 31.11 - 29.98), rgb=(0.6, 0.9, 1.0), size=52)
    if T > 32.76:
        label(ctx, "INK FLOWS", W / 2, 1270, pop(lt, 32.76 - 29.98), rgb=OKG, size=56)


# 33.54 "Like a finger on top of a straw."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, 380, 860, 320, 420, 40); fill_ink(ctx, (0.75, 0.88, 0.95), 5)        # vaso
    rrect(ctx, 400, 1000, 280, 260, 30); fill(ctx, (0.95, 0.55, 0.20))
    lifted = clamp((T - 33.9) / 0.5)
    sy = -160 * lifted
    rrect(ctx, 520, 420 + sy, 40, 760, 12); fill(ctx, (0.95, 0.95, 1.0), 0.6)
    rrect(ctx, 522, 900 + sy, 36, 270, 10); fill(ctx, (0.95, 0.55, 0.20))
    rrect(ctx, 520, 420 + sy, 40, 760, 12); ink(ctx, 4)
    ellipse(ctx, 540, 405 + sy, 60, 34); fill_ink(ctx, (0.98, 0.84, 0.70), 4)         # dedo
    ctx.restore()
    label(ctx, "FINGER ON TOP", W / 2, 300, pop(lt, 33.96 - 33.54), rgb=YELLOW, size=52)


# 35.11 "In other words, the hole wasn't a leak. It was a breath."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    room_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    pen(ctx, 515, 1000, 1.08, rot=-0.22, hole=True, air=1.0 if T > 37.86 else 0.0, T=T, fat=1.9)
    ctx.restore()
    if T < 37.33:
        stamp(ctx, "A LEAK?", W / 2, 330, (T - 36.46) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A BREATH", W / 2, 330, (T - 37.71) / 0.25, col=OKG, size=110)


# 38.33 "That's why the pen on your desk has a tiny hole in its side."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, DESK)
    for y in range(-300, H + 300, 120):
        ctx.move_to(-300, y); ctx.curve_to(300, y + 30, 700, y - 30, W + 300, y); stroke(ctx, mix(DESK, INKC, 0.15), 3)
    rrect(ctx, 120, 560, 640, 820, 10); fill_ink(ctx, WHITE, 4)
    pen(ctx, 520, 1000, 0.9, rot=-0.35, hole=True)
    if T > 40.33:
        hx = 520 + 0.9 * (-40 * math.cos(-0.35) + 36 * math.sin(-0.35))
        hy = 1000 + 0.9 * (-40 * math.sin(-0.35) - 36 * math.cos(-0.35))
        thumb_circle(ctx, hx, hy, 75, 65)
    ctx.restore()
    label(ctx, "YOUR PEN", W / 2, 300, pop(lt, 38.93 - 38.33), rgb=YELLOW, size=58)


# 41.09 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.53, e2), (5.27, e3), (8.12, e4), (9.53, e5), (13.14, e6), (14.41, e7), (20.66, e8),
           (23.23, e9), (29.98, e10), (33.54, e11), (35.11, e12), (38.33, e13), (41.09, e14)]

SFX = [(0.3, "tick"), (0.9, "tick"), (1.5, "tick"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.5, "whoosh"), (4.21, "pop"), (5.25, "whoosh"), (6.29, "tick"), (6.61, "drum"), (8.1, "whoosh"),
       (8.42, "tick"), (8.72, "tick"), (9.02, "tick"), (9.5, "whoosh"), (11.30, "pop"), (12.04, "pop"),
       (13.1, "whoosh"), (13.52, "bell"), (14.4, "whoosh"), (15.00, "ding"), (15.58, "tick"), (17.03, "squish"),
       (17.48, "tick"), (19.11, "thud"), (20.6, "whoosh"), (22.38, "ding"), (23.2, "whoosh"), (27.43, "rise"),
       (29.31, "thud"), (29.95, "whoosh"), (31.11, "pop"), (32.76, "ding"), (33.5, "whoosh"), (33.9, "squish"),
       (36.46, "thud"), (37.71, "thud"), (38.3, "whoosh"), (40.33, "pop"), (41.05, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    room_bg(ctx, floor_y=1500)
    pen(ctx, 515, 1050, 1.08, rot=-0.22, hole=True, fat=1.9)
    hx, hy = hole_xy(515, 1050, 1.08, -0.22, 1.9)
    thumb_circle(ctx, hx, hy, 110, 95)
    thumb_arrow(ctx, 160, 640, hx - 80, hy - 80)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THIS", ("TINY HOLE?", WHITE)], y=260, size=165)
