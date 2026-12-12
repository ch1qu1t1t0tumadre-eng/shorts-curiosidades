"""v81 (EN) formato «historia»: por qué algunos cepillos de dientes tienen cerdas azules.
Son cerdas indicadoras: el tinte se borra con el uso y avisa de cambiar el cepillo (cada 3-4 meses según la ADA);
las cerdas gastadas se doblan y limpian peor la placa. Fuentes: Oral-B «Indicator bristles», ADA, Cleveland Clinic."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.14, 36.43)   # "You see" -> "...tread on a tire."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
BLUE = (0.15, 0.45, 0.95)
BRISTLE = (0.98, 0.98, 0.96)
HANDLE = (0.30, 0.75, 0.85)
PLAQUE = (0.93, 0.80, 0.35)
TOOTH = (0.99, 0.98, 0.94)
TILE = (0.80, 0.90, 0.95)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


def factory_bg(ctx, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, (0.78, 0.80, 0.84))
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, -300, 18, floor_y + 300); fill(ctx, (0.70, 0.72, 0.76))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.56, 0.60), 5)


def toothbrush(ctx, x, y, s, blue=1.0, splay=0.0, has_blue=True, rot=0.0, handle=HANDLE):
    """Cepillo de lado: cabezal a la izquierda con 9 penachos hacia arriba, mango a la derecha.
    blue 0..1 = cuánto queda del tinte azul (arriba de los penachos centrales); splay 0..1 = cerdas abiertas."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, 120, -10, 620, 70, 35); fill_ink(ctx, handle, 5)
    rrect(ctx, -170, -14, 340, 64, 24); fill_ink(ctx, handle, 5)
    n = 9
    for i in range(n):
        c = (i - (n - 1) / 2)
        px = c * 34
        ang = splay * c * 0.16
        ctx.save(); ctx.translate(px, -10); ctx.rotate(ang)
        h = 150 - 25 * splay
        wtop = 26 + 18 * splay
        ctx.move_to(-12, 0); ctx.line_to(-wtop / 2, -h); ctx.line_to(wtop / 2, -h); ctx.line_to(12, 0); ctx.close_path()
        fill_ink(ctx, BRISTLE, 3)
        if has_blue and 1 <= i <= n - 2 and blue > 0.02:
            bh = 75 * blue
            ctx.move_to(-wtop / 2, -h); ctx.line_to(wtop / 2, -h)
            ctx.line_to(wtop / 2 - (wtop / 2 - 12) * bh / h, -h + bh); ctx.line_to(-wtop / 2 + (wtop / 2 - 12) * bh / h, -h + bh)
            ctx.close_path(); fill(ctx, BLUE)
        for k in range(3):
            ctx.move_to(-6 + 6 * k, -8); ctx.line_to((-6 + 6 * k) * (1 + splay), -h + 8); stroke(ctx, mix(BRISTLE, INKC, 0.2), 1.5)
        ctx.restore()
    ctx.restore()


def tooth(ctx, x, y, s, plaque=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, -120); ctx.curve_to(-170, -230, -60, -230, 0, -180); ctx.curve_to(60, -230, 170, -230, 150, -120)
    ctx.curve_to(150, 0, 110, 40, 100, 120); ctx.curve_to(90, 230, 40, 240, 30, 120); ctx.line_to(-30, 120)
    ctx.curve_to(-40, 240, -90, 230, -100, 120); ctx.curve_to(-110, 40, -150, 0, -150, -120); ctx.close_path()
    fill_ink(ctx, TOOTH, 6)
    ellipse(ctx, -70, -120, 30, 50); fill(ctx, WHITE, 0.8)
    if plaque > 0:
        for k in range(9):
            px = -110 + (k * 53 % 220); py = -170 + (k * 41 % 200)
            circle(ctx, px, py, 26 * plaque * (0.7 + 0.3 * (k % 3) / 2)); fill_ink(ctx, PLAQUE, 3)
    ctx.restore()


def dye_vat(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -160, -40, 320, 200, 20); fill_ink(ctx, (0.55, 0.57, 0.62), 5)
    ellipse(ctx, 0, -40, 160, 34); fill_ink(ctx, BLUE, 4)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico tiñe de azul las cerdas de un cepillo gigante con un rodillo (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    factory_bg(ctx)
    ph = math.sin(T * 5)
    toothbrush(ctx, 330, 900, 1.6, blue=1.0)
    # rodillo de tinte sobre las puntas
    rx = 330 + 1.6 * 110 * ph
    ry = 900 - 1.6 * 160 - 50
    rrect(ctx, rx - 90, ry - 40, 180, 80, 36); fill_ink(ctx, BLUE, 5)
    ctx.move_to(rx, ry - 40); ctx.line_to(rx + 60, ry - 170); ctx.line_to(rx + 200, ry - 170); stroke(ctx, INKC, 14)
    rrect(ctx, rx + 180, ry - 200, 130, 60, 20); fill_ink(ctx, (0.95, 0.55, 0.20), 4)
    for j in range(3):
        q = (T * 1.8 + j / 3) % 1.0
        circle(ctx, rx - 60 + 60 * j, ry + 50 + 120 * q, 10); fill(ctx, BLUE, 1 - q)
    worker(ctx, 880, 820, 0.85, T, col=KID, k=1, mood="feliz", arm=0.8 + 0.2 * ph, hat_kind="none")
    ctx.restore()


# 0.03 "This guy dyed his toothbrush bristles blue on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: azul medio borrado = "cámbiame" ✓ / blanco abierto que nadie nota ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        toothbrush(ctx, 250, 800, 0.95, blue=1.0, rot=-1.5708 + 0.0)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        toothbrush(ctx, 790, 800, 0.95, has_blue=False, splay=0.9, rot=-1.5708)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1240, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1240, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY ARE THEY", ("BLUE?", WHITE)], T, t_fin=2.8, size=100)


# 3.16 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S BRUSHES"), (800, RIV, "RIVAL BRUSHES")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
        for c in range(3):
            rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -620, 40, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST TOOTHBRUSH", W / 2, 300, pop(lt, 3.54 - 3.16), rgb=YELLOW, size=54)


# 4.62 "His boss sees the blue. Kid, nobody cares about the color."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    toothbrush(ctx, 560, 900, 1.0, blue=1.0)
    worker(ctx, 170, 1000, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.66 else "normal", look=1)
    if T > 5.66:
        thumb_circle(ctx, 560, 800, 200, 120)
    ctx.restore()
    label(ctx, "BOSS", 170, 800, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOBODY CARES ABOUT THE COLOR!", W / 2, 330, pop(lt, 5.86 - 4.62), size=46)


# 7.69 "But the kid keeps dyeing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    factory_bg(ctx)
    for k in range(3):
        toothbrush(ctx, 250, 620 + k * 260, 0.55, blue=1.0 if T > 7.95 + 0.3 * k else 0.0)
    dye_vat(ctx, 860, 1180, 0.8)
    worker(ctx, 860, 760, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.04 "The other company makes pure white brushes. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    toothbrush(ctx, 330, 860, 1.0, has_blue=False, handle=(0.95, 0.95, 0.97))
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 360, 560, 90 + 30 * tw, 1.0)
    worker(ctx, 920, 900, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 11.17:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 11.17 - 9.04 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL BRUSHES", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PURE WHITE", W / 2, 420, pop(lt, 10.37 - 9.04), rgb=YELLOW, size=52)


# 12.11 "Then people start brushing."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    rrect(ctx, 200, 280, 680, 520, 30); fill_ink(ctx, (0.80, 0.92, 0.98), 6)   # espejo
    worker(ctx, W / 2, 620, 1.1, T, col=(0.45, 0.70, 0.45), k=4, mood="feliz", hat_kind="none")
    bx = W / 2 + 70 + 30 * math.sin(T * 14)
    toothbrush(ctx, bx, 700, 0.30, has_blue=False, handle=(0.95, 0.95, 0.97), rot=0.1)
    ctx.restore()
    label(ctx, "BRUSHING", W / 2, 1290, pop(lt, 13.08 - 12.11), rgb=YELLOW, size=58)


# 13.48 "Month one, perfect. Month three, the bristles bend and splay out. By month six, the dentist finds plaque
#        everywhere, and nobody knows why."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 14.54 else (1 if T < 16.84 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    if stage == 0:
        toothbrush(ctx, 380, 880, 1.15, has_blue=False, handle=(0.95, 0.95, 0.97))
    elif stage == 1:
        sp = clamp((T - 15.72) / 0.8)
        toothbrush(ctx, 380, 880, 1.15, has_blue=False, splay=0.3 + 0.7 * sp, handle=(0.95, 0.95, 0.97))
        if T > 16.26:
            thumb_circle(ctx, 380, 720, 260, 170)
    else:
        tooth(ctx, 400, 930, 1.15, plaque=clamp((T - 18.4) / 0.6))
        worker(ctx, 880, 830, 0.8, T, col=(0.45, 0.70, 0.45), k=5, mood="shock" if T > 18.56 else "normal",
               hat_kind="none", look=-1)
        if T > 19.75:
            icon(ctx, "❓", 880, 650, 130, pop(lt, 19.75 - 13.48))
    ctx.restore()
    step = ("MONTH 1", "MONTH 3", "MONTH 6")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S BRUSHES", step, col=RED)
    if stage == 0 and T > 14.23:
        label(ctx, "PERFECT", W / 2, 1290, pop(lt, 14.23 - 13.48), rgb=OKG, size=58)
    if stage == 1 and T > 16.26:
        label(ctx, "SPLAYED", W / 2, 1290, pop(lt, 16.26 - 13.48), rgb=RED, size=58)
    if stage == 2 and T > 18.56:
        label(ctx, "PLAQUE EVERYWHERE", W / 2, 1290, pop(lt, 18.56 - 13.48), rgb=RED, size=58)


# 20.59 "His boss checks his own brush. The blue faded halfway. Time for a new one."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    toothbrush(ctx, 380, 900, 1.15, blue=1.0 - 0.5 * clamp((T - 22.3) / 0.6), splay=0.25)
    worker(ctx, 930, 850, 0.65, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 22.47 else "normal", look=-1)
    if T > 22.47:
        thumb_circle(ctx, 380, 720, 250, 140)
    ctx.restore()
    label(ctx, "THE KID'S BRUSH", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 22.90:
        label(ctx, "HALF FADED", W / 2, 420, pop(lt, 22.90 - 20.59), rgb=YELLOW, size=52)
    if T > 23.34:
        label(ctx, "TIME FOR A NEW ONE", W / 2, 1290, pop(lt, 23.34 - 20.59), rgb=OKG, size=58)


# 24.14 "You see, worn bristles bend over and stop scooping away plaque."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    # superficie del diente con placa, cerdas en primer plano
    rrect(ctx, 80, 980, 920, 200, 40); fill_ink(ctx, TOOTH, 5)
    bend = clamp((T - 25.32) / 0.7)
    for k in range(6):
        circle(ctx, 160 + 150 * k, 985, 26); fill_ink(ctx, PLAQUE, 3)
    for k in range(7):
        x0 = 140 + 130 * k
        ctx.move_to(x0, 520); ctx.curve_to(x0, 700, x0 + 160 * bend, 860 - 60 * bend, x0 + 220 * bend, 960 - 30 * bend)
        stroke(ctx, INKC, 34);
        ctx.move_to(x0, 520); ctx.curve_to(x0, 700, x0 + 160 * bend, 860 - 60 * bend, x0 + 220 * bend, 960 - 30 * bend)
        stroke(ctx, BRISTLE, 24)
    ctx.restore()
    label(ctx, "WORN BRISTLES", W / 2, 330, pop(lt, 24.57 - 24.14), rgb=YELLOW, size=56)
    if T > 26.07:
        label(ctx, "PLAQUE STAYS", W / 2, 1290, pop(lt, 26.07 - 24.14), rgb=RED, size=58)


# 27.40 "But it happens so slowly, you never notice."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    q = clamp((T - 27.5) / 2.0)
    toothbrush(ctx, 380, 900, 1.15, has_blue=False, splay=0.1 + 0.7 * q, handle=(0.95, 0.95, 0.97))
    day = int(1 + 89 * q)
    ctx.restore()
    label(ctx, f"DAY {day}", W / 2, 330, pop(lt, 0.2), rgb=YELLOW, size=70)
    if T > 28.97:
        label(ctx, "YOU NEVER NOTICE", W / 2, 1290, pop(lt, 28.97 - 27.40), rgb=RED, size=58)


# 29.62 "Dentists say to swap your brush every three to four months."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    worker(ctx, 260, 820, 1.0, T, col=(0.96, 0.96, 0.98), k=5, mood="feliz", hat_kind="none", arm=0.6)
    ctx.restore()
    label(ctx, "DENTISTS SAY", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=52)
    if T > 30.45:
        cal(ctx, 720, 760, 1.2, "MONTHS", "3-4", col=OKG)
    if T > 31.41:
        label(ctx, "SWAP EVERY 3-4 MONTHS", W / 2, 1290, pop(lt, 31.41 - 29.62), rgb=OKG, size=54)


# 32.27 "The blue dye wears off as you brush, so the brush tells you itself."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.06), (dur, 1.0)]), W / 2, 950)
    bath_bg(ctx)
    b = 1.0 - clamp((T - 32.8) / 1.4)
    toothbrush(ctx, 380, 900, 1.25, blue=b, splay=0.4 * (1 - b))
    ctx.restore()
    label(ctx, "BLUE WEARS OFF", W / 2, 300, pop(lt, 32.91 - 32.27), rgb=(0.40, 0.65, 1.0), size=56)
    if T > 34.65:
        label(ctx, "THE BRUSH TELLS YOU", W / 2, 1290, pop(lt, 34.65 - 32.27), rgb=OKG, size=56)


# 35.42 "Like the tread on a tire."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    circle(ctx, W / 2, 950, 400); fill_ink(ctx, (0.15, 0.15, 0.17), 6)
    circle(ctx, W / 2, 950, 200); fill_ink(ctx, (0.75, 0.76, 0.80), 5)
    wear = clamp((T - 35.6) / 0.6)
    for k in range(16):
        a = k * 2 * math.pi / 16 + T * 0.3
        ctx.save(); ctx.translate(W / 2 + 400 * math.cos(a), 950 + 400 * math.sin(a)); ctx.rotate(a)
        rrect(ctx, -10, -40, 60 * (1 - 0.7 * wear), 80, 8); fill_ink(ctx, (0.22, 0.22, 0.25), 3)
        ctx.restore()
    ctx.restore()
    label(ctx, "TIRE TREAD", W / 2, 330, pop(lt, 35.67 - 35.42), rgb=YELLOW, size=56)


# 36.43 "In other words, the blue wasn't decoration. It was a timer."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    toothbrush(ctx, 380, 1000, 1.3, blue=1.0)
    ctx.restore()
    if T < 38.61:
        stamp(ctx, "DECORATION?", W / 2, 360, (T - 37.99) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "A TIMER", W / 2, 360, (T - 39.45) / 0.25, col=OKG, size=120)
        if T > 39.45:
            icon(ctx, "⏳", 860, 650, 150, pop(lt, 39.45 - 36.43))


# 39.58 "That's why some toothbrushes have blue bristles."
def e15(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    toothbrush(ctx, 380, 900, 1.25, blue=1.0)
    if T > 40.95:
        thumb_circle(ctx, 380, 720, 260, 150)
    ctx.restore()
    label(ctx, "YOUR TOOTHBRUSH", W / 2, 300, pop(lt, 40.16 - 39.58), rgb=YELLOW, size=58)


# 41.60 "Because, just like" -> bucle
def e16(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.16, e2), (4.62, e3), (7.69, e4), (9.04, e5), (12.11, e6), (13.48, e7), (20.59, e8),
           (24.14, e9), (27.40, e10), (29.62, e11), (32.27, e12), (35.42, e13), (36.43, e14), (39.58, e15), (41.60, e16)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.5, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.1, "whoosh"), (3.54, "pop"), (4.58, "whoosh"), (5.66, "tick"), (5.86, "drum"), (7.65, "whoosh"),
       (7.95, "pop"), (8.25, "pop"), (8.55, "pop"), (9.0, "whoosh"), (10.37, "pop"), (11.17, "pop"),
       (12.07, "whoosh"), (13.08, "pop"), (13.45, "whoosh"), (14.23, "ding"), (14.54, "tick"), (16.26, "thud"),
       (16.84, "tick"), (18.56, "drum"), (20.55, "whoosh"), (22.47, "tick"), (23.34, "ding"), (24.1, "whoosh"),
       (25.32, "squish"), (26.07, "thud"), (27.36, "whoosh"), (28.97, "thud"), (29.58, "whoosh"), (30.45, "pop"),
       (32.23, "whoosh"), (34.65, "ding"), (35.38, "whoosh"), (37.99, "thud"), (39.45, "thud"), (39.54, "whoosh"),
       (40.95, "pop"), (41.56, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    toothbrush(ctx, 400, 1150, 1.7, blue=1.0)
    thumb_circle(ctx, 400, 920, 340, 200)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY ARE THEY", ("BLUE?", WHITE)], y=260, size=160)
