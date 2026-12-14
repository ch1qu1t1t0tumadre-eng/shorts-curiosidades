"""v90 (EN) formato «historia»: por qué las cortinas de ducha llevan pesos/imanes en el bajo.
El chorro de la ducha arrastra el aire y forma un remolino; en su centro la presión baja y «chupa» la cortina ligera
hacia dentro (efecto cortina de ducha). Los pesos o imanes del bajo la sujetan. Fuente: Scientific American,
«Why does the shower curtain move toward the water?» (David Schmidt, UMass: vórtice de baja presión; «sew weights in
the bottom»); efecto documentado como «shower-curtain effect»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.25, 34.54)   # "You see" -> "...paperweight in the wind."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
CURT_K = (0.45, 0.72, 0.55)     # cortina del chico (verde)
CURT_R = (0.96, 0.75, 0.82)     # cortina del rival (rosa sedosa)
WEIGHT = (0.38, 0.40, 0.46)
WATER = (0.45, 0.70, 1.0)
WALL = (0.90, 0.93, 0.96)


def bath_bg(ctx, wall=WALL, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 130):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.10), 3)
    for x in range(-260, W + 300, 130):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.06), 2)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.80, 0.84, 0.88), 5)


def factory_bg(ctx, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, (0.82, 0.80, 0.84))
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, -300, 18, floor_y + 300); fill(ctx, (0.74, 0.72, 0.78))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.53, 0.60), 5)


def curtain(ctx, x, top, w, h, col, weights=True, cling=0.0, T=0.0, sway=1.0, rod=True):
    """Cortina vista de frente: barra arriba, pliegues verticales, pesos en el bajo.
    cling 0..1: la cortina se pega hacia dentro (silueta de persona marcada y bajo levantado)."""
    if rod:
        ctx.rectangle(x - 40, top - 14, w + 80, 22); fill_ink(ctx, (0.75, 0.76, 0.80), 4)
    n = 7
    fw = w / n
    lift = 120 * cling
    ctx.save()
    ctx.move_to(x, top)
    ctx.line_to(x + w, top)
    ctx.line_to(x + w + 6 * math.sin(T * 2) * sway, top + h)
    ctx.curve_to(x + w * 0.7, top + h - lift, x + w * 0.3, top + h - lift, x + 6 * math.sin(T * 2 + 1) * sway, top + h)
    ctx.close_path()
    ctx.save(); ctx.clip_preserve(); fill_ink(ctx, col, 6)
    for i in range(n):
        if i % 2:
            ctx.rectangle(x + i * fw, top, fw, h); fill(ctx, mix(col, INKC, 0.12))
    if cling > 0.02:   # silueta de persona apretada contra la cortina
        cx = x + w / 2
        circle(ctx, cx, top + h * 0.22, 70); fill(ctx, mix(col, INKC, 0.35), cling)
        rrect(ctx, cx - 95, top + h * 0.32, 190, h * 0.45, 70); fill(ctx, mix(col, INKC, 0.35), cling)
    ctx.restore()
    ctx.restore()
    for i in range(n + 1):
        circle(ctx, x + i * fw, top - 4, 14); stroke(ctx, (0.65, 0.66, 0.70), 5)
    if weights:
        for i in range(n):
            px = x + fw * (i + 0.5)
            circle(ctx, px, top + h - 26, 22); fill_ink(ctx, WEIGHT, 4)


def tub(ctx, y=1250):
    rrect(ctx, 40, y - 30, W - 80, 90, 30); fill_ink(ctx, (0.97, 0.97, 0.99), 6)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico cose a una cortina gigante unos pesos enormes en el bajo (aguja que sube y baja)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    factory_bg(ctx)
    curtain(ctx, 90, 470, 700, 780, CURT_K, weights=True, T=T, sway=0.5)
    ph = math.sin(T * 6)
    nx, ny = 470, 1150 + 90 * ph
    ctx.move_to(nx, ny - 250); ctx.curve_to(nx + 150, ny - 420, nx + 300, ny - 200, 840, 900); stroke(ctx, RED, 8)   # hilo
    ctx.move_to(nx, ny + 60); ctx.line_to(nx, ny - 260); stroke(ctx, INKC, 26)
    ctx.move_to(nx, ny + 60); ctx.line_to(nx, ny - 260); stroke(ctx, (0.85, 0.86, 0.90), 16)
    ellipse(ctx, nx, ny - 230, 5, 16); fill(ctx, INKC)
    circle(ctx, 360, 1215 + 8 * ph, 60); fill_ink(ctx, WEIGHT, 6)
    circle(ctx, 340, 1195 + 8 * ph, 16); fill(ctx, WHITE, 0.4)
    worker(ctx, 900, 840, 0.9, T, col=KID, k=1, mood="feliz", arm=0.9, hat_kind="none")
    ctx.restore()


# 0.03 "This guy sewed weights into his shower curtain on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: cortina con pesos recta ✓ / cortina ligera pegada a la persona y agua en el suelo ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        curtain(ctx, 50, 560, 440, 640, CURT_K, weights=True, T=T)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        c = clamp((T - 1.8) / 0.5)
        curtain(ctx, 590, 560, 440, 640, CURT_R, weights=False, cling=c, T=T, sway=2.0)
        for j in range(4):
            ellipse(ctx, 640 + 110 * j, 1290, 60, 18); fill(ctx, WATER, 0.7 * c)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1270, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1270, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THE", ("WEIGHTS?", WHITE)], T, t_fin=2.8, size=110)


# 3.31 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S CURTAINS"), (800, RIV, "RIVAL CURTAINS")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
        for c in range(3):
            rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -215, -660, 430, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -620, 38, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST SHOWER CURTAIN", W / 2, 300, pop(lt, 3.97 - 3.31), rgb=YELLOW, size=52)


# 4.94 "His boss sees the lumps. Kid, nobody wants a heavy curtain."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    curtain(ctx, 400, 560, 560, 690, CURT_K, weights=True, T=T)
    worker(ctx, 180, 960, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.82 else "normal", look=1)
    if T > 5.82:
        thumb_circle(ctx, 680, 1224, 320, 70)
    ctx.restore()
    label(ctx, "BOSS", 180, 760, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOBODY WANTS A HEAVY CURTAIN!", W / 2, 330, pop(lt, 6.39 - 4.94), size=46)


# 8.14 "But the kid keeps sewing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    factory_bg(ctx)
    for k in range(3):
        has = T > 8.5 + 0.35 * k
        curtain(ctx, 60 + 240 * k, 560, 200, 680, CURT_K, weights=has, T=T + k, rod=False)
    worker(ctx, 900, 840, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.56 "The other company makes a light, silky curtain. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.96, 0.88, 0.90))
    curtain(ctx, 80, 560, 560, 690, CURT_R, weights=False, T=T, sway=3.0)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 360, 760, 90 + 30 * tw, pop(lt, 11.01 - 9.56))
    worker(ctx, 880, 860, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 11.76:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 160, 470, 90, pop(lt, 11.76 - 9.56 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CURTAINS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "LIGHT & SILKY", W / 2, 1290, pop(lt, 11.01 - 9.56), rgb=YELLOW, size=56)


def shower_drops(ctx, T, x0=200, x1=880, y0=480, y1=1220, a=0.7):
    for k in range(12):
        q = (T * 1.6 + k / 12) % 1.0
        xx = x0 + (x1 - x0) * k / 11
        ctx.move_to(xx, y0 + (y1 - y0) * q); ctx.line_to(xx, y0 + (y1 - y0) * q + 30); stroke(ctx, WATER, 6, a)


# 12.79 "Then people start showering."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.96, 0.88, 0.90))
    tub(ctx)
    curtain(ctx, 80, 470, 920, 760, CURT_R, weights=False, T=T, sway=2.0)
    for k in range(4):
        q = (T * 0.5 + k / 4) % 1.0
        circle(ctx, 300 + 160 * k, 440 - 200 * q, 60 + 40 * q); fill(ctx, WHITE, 0.5 * (1 - q))
    icon(ctx, "🎶", 760, 360, 110, pop(lt, 13.68 - 12.79))
    ctx.restore()
    label(ctx, "SHOWER TIME", W / 2, 260, pop(lt, 13.68 - 12.79), rgb=YELLOW, size=58)


# 14.23 "Day one, perfect. Day two, the curtain floats in and taps your leg. By week one, it wraps around you
#        like a cold, wet ghost, and water floods the floor."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.24 else (1 if T < 17.92 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.96, 0.88, 0.90))
    tub(ctx)
    if stage == 0:
        cl = 0.0
    elif stage == 1:
        cl = 0.35 * clamp((T - 16.51) / 0.6)
    else:
        cl = 0.35 + 0.65 * clamp((T - 18.95) / 0.6)
    curtain(ctx, 180, 470, 720, 760, CURT_R, weights=False, cling=cl, T=T, sway=2.0)
    if stage == 2 and T > 21.64:
        fl = clamp((T - 21.64) / 0.6)
        ctx.rectangle(-100, 1300, W + 200, 160 * fl); fill(ctx, WATER, 0.75)
        for k in range(6):
            ellipse(ctx, 100 + 180 * k, 1300, 70, 14 * fl); fill(ctx, WHITE, 0.5)
    if stage == 2 and T > 20.76:
        icon(ctx, "👻", 840, 560, 150, pop(lt, 20.76 - 14.23))
    ctx.restore()
    step = ("DAY 1", "DAY 2", "WEEK 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S CURTAIN", step, col=RED)
    if stage == 0 and T > 14.38:
        label(ctx, "PERFECT", W / 2, 1290, pop(lt, 14.38 - 14.23), rgb=OKG, size=58)
    if stage == 1 and T > 17.18:
        label(ctx, "TAP!", W / 2, 1290, pop(lt, 17.18 - 14.23), rgb=RED, size=60)
    if stage == 2 and T > 21.64:
        label(ctx, "FLOOD", W / 2, 1290, pop(lt, 21.64 - 14.23), rgb=RED, size=60)


# 22.85 "His curtains just hang there."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    tub(ctx)
    curtain(ctx, 180, 470, 720, 760, CURT_K, weights=True, T=T, sway=0.3)
    shower_drops(ctx, T, 220, 860, 420, 460, a=0.0)
    ctx.restore()
    label(ctx, "THE KID'S CURTAIN", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=50)
    if T > 23.80:
        label(ctx, "STAYS PUT", W / 2, 1290, pop(lt, 23.80 - 22.85), rgb=OKG, size=58)


def side_stall(ctx, T, bend=0.0, weight=False, swirl=0.0, low=0.0):
    """Ducha vista de lado: alcachofa arriba a la derecha, chorro, cortina colgando a la izquierda."""
    ctx.rectangle(120, 1230, 860, 40); fill_ink(ctx, (0.95, 0.95, 0.98), 5)
    ctx.move_to(980, 380); ctx.line_to(820, 380); stroke(ctx, (0.75, 0.76, 0.80), 18)
    ellipse(ctx, 800, 400, 60, 26); fill_ink(ctx, (0.75, 0.76, 0.80), 4)
    for k in range(9):
        q = (T * 2.2 + k / 9) % 1.0
        xx = 760 + 9 * k + 40 * q * (k - 4) / 4
        circle(ctx, xx, 430 + 790 * q, 7); fill(ctx, WATER, 0.9)
    if swirl > 0:
        cx, cy = 560, 800
        for r, a0 in ((200, 0.0), (130, 1.5)):
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(T * 2.5 + a0)
            ctx.arc(0, 0, r, 0, 4.6 * swirl); stroke(ctx, (0.95, 0.95, 1.0), 10, 0.8)
            ctx.restore()
    if low > 0:
        circle(ctx, 560, 800, 70); fill(ctx, (0.25, 0.45, 0.95), 0.6 * low)
        text(ctx, "LOW", 560, 820, 56, WHITE, a=low)
    x0 = 300
    ctx.move_to(x0, 360); ctx.curve_to(x0 + 30, 600, x0 + 260 * bend, 900, x0 + 200 * bend, 1200)
    stroke(ctx, INKC, 26)
    ctx.move_to(x0, 360); ctx.curve_to(x0 + 30, 600, x0 + 260 * bend, 900, x0 + 200 * bend, 1200)
    stroke(ctx, CURT_K if weight else CURT_R, 16)
    ctx.rectangle(x0 - 60, 340, 120, 20); fill_ink(ctx, (0.75, 0.76, 0.80), 4)
    if weight:
        circle(ctx, x0 + 200 * bend, 1200, 34); fill_ink(ctx, WEIGHT, 5)


# 24.25 "You see, the spray from your shower spins the air into a little whirlwind."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    side_stall(ctx, T, swirl=clamp((T - 25.89) / 1.0))
    ctx.restore()
    label(ctx, "THE SPRAY", W / 2, 300, pop(lt, 24.82 - 24.25), rgb=(0.50, 0.75, 1.0), size=56)
    if T > 27.26:
        label(ctx, "WHIRLWIND", W / 2, 1300, pop(lt, 27.26 - 24.25), rgb=YELLOW, size=60)


# 27.84 "The middle of a whirlwind has low pressure, so it sucks the light curtain right in."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    side_stall(ctx, T, bend=clamp((T - 30.13) / 0.6), swirl=1.0, low=clamp((T - 29.09) / 0.4))
    if T > 30.13:
        arrow(ctx, 330, 800, 470, 800, pop(lt, 30.13 - 27.84), rgb=RED, w=16)
    ctx.restore()
    label(ctx, "LOW PRESSURE", W / 2, 300, pop(lt, 29.09 - 27.84), rgb=YELLOW, size=58)
    if T > 30.13:
        label(ctx, "SUCKED IN", W / 2, 1300, pop(lt, 30.13 - 27.84), rgb=RED, size=60)


# 31.58 "The weights hold the bottom down."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    side_stall(ctx, T, bend=0.12, weight=True, swirl=1.0)
    if T > 32.17:
        arrow(ctx, 330, 1000, 330, 1150, pop(lt, 32.17 - 31.58), rgb=OKG, w=16)
    ctx.restore()
    label(ctx, "WEIGHTS", W / 2, 300, pop(lt, 31.91 - 31.58), rgb=OKG, size=60)
    if T > 32.94:
        label(ctx, "HELD DOWN", W / 2, 1300, pop(lt, 32.94 - 31.58), rgb=OKG, size=60)


# 33.02 "Like a paperweight in the wind."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, 100, 1050, 880, 60, 14); fill_ink(ctx, (0.70, 0.52, 0.35), 5)          # mesa
    rrect(ctx, 380, 980, 320, 70, 6); fill_ink(ctx, WHITE, 4)                          # hoja sujeta
    ellipse(ctx, 540, 960, 90, 50); fill_ink(ctx, (0.55, 0.75, 0.95), 5)               # pisapapeles
    for k in range(4):
        q = (T * 0.9 + k / 4) % 1.0
        ctx.save(); ctx.translate(150 + 800 * q, 900 - 400 * q - 60 * k); ctx.rotate(T * 3 + k)
        rrect(ctx, -60, -40, 120, 80, 6); fill_ink(ctx, WHITE, 3); ctx.restore()
    for k in range(3):
        ctx.move_to(60, 600 + 150 * k); ctx.curve_to(300, 560 + 150 * k, 600, 640 + 150 * k, 1000, 600 + 150 * k)
        stroke(ctx, (0.85, 0.90, 1.0), 6, 0.5)
    ctx.restore()
    label(ctx, "PAPERWEIGHT", W / 2, 300, pop(lt, 33.51 - 33.02), rgb=YELLOW, size=58)


# 34.54 "In other words, the lumps weren't ugly. They were anchors."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    curtain(ctx, 220, 560, 640, 700, CURT_K, weights=True, T=T, sway=0.3)
    ctx.restore()
    if T < 36.45:
        stamp(ctx, "UGLY?", W / 2, 380, (T - 36.02) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "ANCHORS", W / 2, 380, (T - 36.77) / 0.25, col=OKG, size=120)
        if T > 36.77:
            icon(ctx, "⚓", 900, 700, 140, pop(lt, 36.77 - 34.54))


# 37.39 "That's why your shower curtain has weights at the bottom."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1050)
    bath_bg(ctx)
    tub(ctx)
    curtain(ctx, 140, 470, 800, 760, CURT_K, weights=True, T=T, sway=0.3)
    if T > 38.72:
        thumb_circle(ctx, W / 2, 1204, 440, 80)
    ctx.restore()
    label(ctx, "YOUR SHOWER CURTAIN", W / 2, 300, pop(lt, 37.95 - 37.39), rgb=YELLOW, size=54)


# 39.51 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.31, e2), (4.94, e3), (8.14, e4), (9.56, e5), (12.79, e6), (14.23, e7), (22.85, e8),
           (24.25, e9), (27.84, e10), (31.58, e11), (33.02, e12), (34.54, e13), (37.39, e14), (39.51, e15)]

SFX = [(0.25, "pop"), (0.8, "pop"), (1.3, "pop"), (1.65, "whoosh"), (1.80, "ding"), (2.0, "squish"),
       (3.27, "whoosh"), (3.97, "pop"), (4.90, "whoosh"), (5.82, "tick"), (6.39, "drum"), (8.10, "whoosh"),
       (8.5, "pop"), (8.85, "pop"), (9.2, "pop"), (9.52, "whoosh"), (11.01, "pop"), (11.76, "pop"),
       (12.75, "whoosh"), (13.68, "pop"), (14.19, "whoosh"), (14.38, "ding"), (15.24, "tick"), (17.18, "squish"),
       (17.92, "tick"), (18.95, "squish"), (21.64, "squish"), (22.81, "whoosh"), (23.80, "ding"), (24.21, "whoosh"),
       (25.89, "rise"), (27.80, "whoosh"), (29.09, "drum"), (30.13, "squish"), (31.54, "whoosh"), (32.17, "thud"),
       (32.98, "whoosh"), (33.51, "thud"), (36.02, "thud"), (36.77, "thud"), (37.35, "whoosh"), (38.72, "pop"),
       (39.47, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    curtain(ctx, 120, 560, 840, 960, CURT_K, weights=True, T=0.0, sway=0.0)
    thumb_circle(ctx, W / 2, 1494, 460, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("WEIGHTS?", WHITE)], y=260, size=160)
