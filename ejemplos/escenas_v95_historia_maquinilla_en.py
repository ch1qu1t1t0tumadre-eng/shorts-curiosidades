"""v95 (EN) formato «historia»: por qué la tira de la cuchilla de afeitar es verde y se vuelve blanca.
La tira lubricante lleva un color que se va disolviendo con cada afeitado; cuando pasa de verde a blanco, la cuchilla
está gastada y conviene cambiarla (indicador de desgaste). Fuentes: Gillette «How often should you change your razor»,
patentes US5388331A (wear indicator for a disposable razor) y US6295733B1 (changeable color shaving aid)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.25, 34.48)   # "You see" -> "...toothbrush."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILE = (0.72, 0.86, 0.92)
CHROME = (0.82, 0.85, 0.90)
GREENS = (0.20, 0.75, 0.45)
SKIN = (0.98, 0.84, 0.70)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


def razor(ctx, x, y, s, rot=0.0, green=1.0, strip=True, handle_col=(0.25, 0.35, 0.60)):
    """Maquinilla vista de frente: (x, y) = centro del cabezal. green 1 = tira verde, 0 = blanca."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -40, 60, 80, 620, 40); fill_ink(ctx, handle_col, 6)
    rrect(ctx, -30, 200, 60, 300, 30); fill(ctx, mix(handle_col, WHITE, 0.25))
    rrect(ctx, -260, -90, 520, 180, 40); fill_ink(ctx, (0.30, 0.32, 0.36), 6)
    for k in range(4):
        rrect(ctx, -230, -20 + 22 * k, 460, 10, 4); fill(ctx, CHROME)
    if strip:
        rrect(ctx, -230, -75, 460, 48, 20); fill_ink(ctx, mix(WHITE, GREENS, green), 4)
    else:
        rrect(ctx, -230, -75, 460, 48, 20); fill_ink(ctx, CHROME, 4)
    ctx.restore()


def brush(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, 0, -14, 260, 28, 12); fill_ink(ctx, (0.85, 0.55, 0.25), 4)
    rrect(ctx, -70, -26, 80, 52, 10); fill_ink(ctx, CHROME, 4)
    ctx.move_to(-70, -22); ctx.curve_to(-120, -20, -130, 20, -70, 22); fill_ink(ctx, GREENS, 4)
    ctx.restore()


def face(ctx, x, y, s, T, foam=0.0, cuts=0.0, mood="normal"):
    worker(ctx, x, y, s, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood=mood)
    if foam > 0:
        for k in range(6):
            circle(ctx, x - 55 * s + 22 * s * k, y + 45 * s, 22 * s * foam); fill_ink(ctx, WHITE, 2)
    if cuts > 0:
        for k in range(4):
            xx = x - 40 * s + 25 * s * k
            ctx.move_to(xx, y + 80 * s); ctx.line_to(xx + 12 * s, y + 100 * s); stroke(ctx, RED, 5 * s, cuts)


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
    """El chico pinta una franja verde en una maquinilla gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    razor(ctx, 480, 700, 1.4, green=1.0)
    ph = math.sin(T * 7)
    brush(ctx, 480 + 1.4 * 140 * ph + 60, 700 - 1.4 * 51 - 20, 1.1, rot=-0.3)
    worker(ctx, 930, 1050, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7 + 0.3 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy painted a green stripe on every razor on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: franja blanca = cámbiala ✓ / toda plateada, no sabes nada ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        razor(ctx, 270, 700, 0.85, green=0.0)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        razor(ctx, 810, 700, 0.85, strip=False)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 520, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 520, 1.2, pop(lt, 2.00), ok=False)
        label(ctx, "TIME FOR A NEW ONE", 270, 1290, pop(lt, 1.80), rgb=OKG, size=38)
        label(ctx, "NO IDEA", 810, 1290, pop(lt, 2.00), rgb=RED, size=50)
    gancho(ctx, ["WHY THE GREEN", ("STRIPE?", WHITE)], T, t_fin=2.8, size=100)


# 3.56 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S RAZORS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL RAZORS")
    ctx.restore()
    label(ctx, "BEST RAZOR", W / 2, 300, pop(lt, 4.16 - 3.56), rgb=YELLOW, size=58)


# 5.11 "His boss sees the stripe. Kid, it looks like a cheap sticker."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    razor(ctx, 650, 720, 0.8, green=1.0)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.17 else "normal", look=1)
    if T > 6.17:
        thumb_circle(ctx, 650, 720 - 0.8 * 51, 210, 60)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT LOOKS LIKE A STICKER!", W / 2, 330, pop(lt, 6.54 - 5.11), size=46)


# 8.38 "But the kid keeps painting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        g = 1.0 if T > 8.7 + 0.3 * k else 0.0
        razor(ctx, 230 + k * 220, 700, 0.42, green=g, strip=g > 0)
    worker(ctx, 900, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.79 "The other company makes clean, all-silver razors. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    razor(ctx, 440, 720, 0.85, strip=False, handle_col=(0.70, 0.72, 0.76))
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 720, 560, 90 + 30 * tw, 1.0)
    worker(ctx, 930, 980, 0.65, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.64:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 12.64 - 9.79 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL RAZORS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "ALL SILVER", W / 2, 420, pop(lt, 11.41 - 9.79), rgb=YELLOW, size=56)


# 13.75 "Then the guys start shaving."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    rrect(ctx, 250, 300, 580, 560, 20); fill_ink(ctx, (0.80, 0.90, 0.98), 6)
    face(ctx, 540, 640, 1.1, T, foam=1.0)
    razor(ctx, 700 + 20 * math.sin(T * 6), 760, 0.3, rot=0.5, strip=False, handle_col=(0.70, 0.72, 0.76))
    ctx.restore()
    label(ctx, "SHAVING TIME", W / 2, 1290, pop(lt, 14.62 - 13.75), rgb=YELLOW, size=58)


# 15.06 "Week one, smooth. Week four, it starts to pull. By month three, a guy is shaving with a dull blade,
#        cuts all over his neck."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.35 else (1 if T < 18.03 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    rrect(ctx, 250, 420, 580, 560, 20); fill_ink(ctx, (0.80, 0.90, 0.98), 6)
    mood = ("feliz", "triste", "shock")[stage]
    face(ctx, 540, 760, 1.1, T, foam=0.6, cuts=clamp((T - 20.66) / 0.4) if stage == 2 else 0.0, mood=mood)
    razor(ctx, 700 + 20 * math.sin(T * (6 if stage == 0 else 2)), 880, 0.3, rot=0.5, strip=False, handle_col=(0.70, 0.72, 0.76))
    ctx.restore()
    step = ("WEEK 1", "WEEK 4", "MONTH 3")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S RAZORS", step, col=RED)
    if stage == 0 and T > 15.50:
        label(ctx, "SMOOTH", W / 2, 1290, pop(lt, 15.50 - 15.06), rgb=OKG, size=58)
    if stage == 1 and T > 17.24:
        label(ctx, "OUCH, IT PULLS", W / 2, 1290, pop(lt, 17.24 - 15.06), rgb=RED, size=56)
    if stage == 2 and T > 20.66:
        label(ctx, "CUTS!", W / 2, 1290, pop(lt, 20.66 - 15.06), rgb=RED, size=64)


# 22.09 "His boss checks the kid's razors. The stripe has faded to white. Time for a new one."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    g = 1.0 - clamp((T - 23.9) / 1.2)
    if T < 25.49:
        razor(ctx, 480, 720, 1.0, green=g)
    else:
        razor(ctx, 300, 720, 0.7, green=0.0)
        q = clamp((T - 25.49) / 0.4)
        razor(ctx, 300 + 380 * q, 720, 0.7, green=1.0)
    worker(ctx, 940, 560, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="feliz" if T > 25.28 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S RAZORS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 25.28 and T < 25.49:
        label(ctx, "WHITE", W / 2, 1290, pop(lt, 25.28 - 22.09), rgb=YELLOW, size=60)
    if T > 25.49:
        label(ctx, "NEW ONE", W / 2, 1290, pop(lt, 25.49 - 22.09), rgb=OKG, size=60)


# 26.25 "You see, every shave rubs a little of the green away, about as fast as the blade goes dull.
#        So the color counts your shaves for you."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    p = clamp((T - 27.4) / 5.0)
    razor(ctx, W / 2, 620, 1.2, green=1.0 - p)
    # filo de la cuchilla: de afilado a romo
    ctx.save(); ctx.translate(W / 2, 1120)
    r = 6 + 60 * p
    ctx.move_to(-300, 60); ctx.line_to(300, 60); ctx.line_to(300, 20)
    ctx.curve_to(100, 20, 40, -40 + r * 0.6, 0, -60 + r)
    ctx.curve_to(-40, -40 + r * 0.6, -100, 20, -300, 20); ctx.close_path(); fill_ink(ctx, CHROME, 5)
    ctx.restore()
    n = int(1 + 29 * p)
    ctx.restore()
    label(ctx, f"SHAVE #{n}", W / 2, 330, 1.0, rgb=YELLOW, size=60)
    if T > 29.43:
        label(ctx, "GREEN FADES = BLADE DULLS", W / 2, 1290, pop(lt, 29.43 - 26.25), rgb=OKG, size=44)


# 32.85 "Like the blue bristles on your toothbrush."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.save(); ctx.translate(W / 2, 900); ctx.rotate(-0.2)
    rrect(ctx, -60, 0, 560, 70, 34); fill_ink(ctx, (0.95, 0.40, 0.40), 5)
    rrect(ctx, -330, -20, 290, 110, 30); fill_ink(ctx, (0.95, 0.40, 0.40), 5)
    for k in range(9):
        col = mix((0.20, 0.45, 0.95), WHITE, clamp((T - 33.4) / 1.0)) if k % 2 == 0 else WHITE
        rrect(ctx, -320 + 30 * k, -150, 22, 140, 8); fill_ink(ctx, col, 3)
    ctx.restore()
    ctx.restore()
    label(ctx, "TOOTHBRUSH", W / 2, 330, pop(lt, 33.20 - 32.85), rgb=YELLOW, size=58)


# 34.48 "In other words, the stripe wasn't a sticker. It was a clock."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    razor(ctx, W / 2, 760, 1.1, green=1.0 - 0.6 * clamp((T - 37.0) / 0.8))
    if T > 37.77:
        icon(ctx, "⏰", W / 2, 1180, 150, pop(lt, 37.77 - 34.48))
    ctx.restore()
    if T < 36.88:
        stamp(ctx, "A STICKER?", W / 2, 330, (T - 36.44) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "A CLOCK", W / 2, 330, (T - 37.77) / 0.25, col=OKG, size=130)


# 37.89 "That's why your razor has a stripe that fades."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    razor(ctx, W / 2, 720, 1.05, green=1.0 - 0.7 * clamp((T - 38.7) / 1.0))
    if T > 39.49:
        thumb_circle(ctx, W / 2, 720 - 1.05 * 51, 270, 70)
    ctx.restore()
    label(ctx, "YOUR RAZOR", W / 2, 300, pop(lt, 38.43 - 37.89), rgb=YELLOW, size=58)


# 40.42 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.56, e2), (5.11, e3), (8.38, e4), (9.79, e5), (13.75, e6), (15.06, e7), (22.09, e8),
           (26.25, e9), (32.85, e10), (34.48, e11), (37.89, e12), (40.42, e13)]

SFX = [(0.2, "squish"), (0.65, "squish"), (1.1, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.52, "whoosh"), (4.16, "pop"), (5.07, "whoosh"), (6.17, "tick"), (6.54, "drum"), (8.34, "whoosh"),
       (8.7, "squish"), (9.0, "squish"), (9.3, "squish"), (9.75, "whoosh"), (11.41, "pop"), (12.64, "pop"),
       (13.71, "whoosh"), (14.62, "bell"), (15.02, "whoosh"), (16.35, "tick"), (17.24, "thud"), (18.03, "tick"),
       (20.66, "drum"), (22.05, "whoosh"), (25.28, "tick"), (25.49, "ding"), (26.21, "whoosh"), (29.43, "pop"),
       (32.81, "whoosh"), (33.35, "pop"), (36.44, "thud"), (37.77, "thud"), (37.85, "whoosh"), (39.49, "pop"),
       (40.38, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    razor(ctx, W / 2, 900, 1.5, green=1.0)
    thumb_circle(ctx, W / 2, 900 - 1.5 * 51, 380, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE GREEN", ("STRIPE?", WHITE)], y=260, size=150)
