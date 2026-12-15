"""v92 (EN) formato «historia»: por qué algunos botes de champú tienen rayitas en el lateral.
Marcas táctiles: el champú lleva muescas/rayas y el acondicionador no (Kao, desde 1991; P&G Herbal Essences con
puntos y rayas), para distinguirlos con los ojos cerrados o sin ver. Fuentes: Kao «Tactile Marks on Shampoos»,
Packaging Insights / Quartz sobre las botellas táctiles de Herbal Essences."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(30.19, 35.21)   # "You see" -> "...keyboard."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILE = (0.72, 0.86, 0.92)
SHAMP = (0.35, 0.65, 0.95)
COND = (0.95, 0.55, 0.70)
BODY = (0.55, 0.85, 0.55)
SKIN = (0.98, 0.84, 0.70)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


def bottle(ctx, x, y, s, col, ridges=True, name="SHAMPOO", shine=0.0, nridges=6):
    """Bote de champú de frente; (x, y) = base. ridges = rayas táctiles en el lateral izquierdo."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 130, 16, 0.3)
    rrect(ctx, -110, -470, 220, 470, 50); fill_ink(ctx, col, 5)
    rrect(ctx, -60, -540, 120, 80, 18); fill_ink(ctx, mix(col, INKC, 0.25), 5)
    rrect(ctx, -40, -580, 80, 50, 14); fill_ink(ctx, WHITE, 4)
    rrect(ctx, -80, -340, 160, 170, 20); fill_ink(ctx, WHITE, 4)
    text(ctx, name, 0, -250, 22 if len(name) > 8 else (27 if len(name) > 5 else 36), mix(col, INKC, 0.4), shadow=False)
    ctx.move_to(-70, -440); ctx.line_to(-70, -370); stroke(ctx, WHITE, 16, 0.5)
    if ridges:
        for k in range(nridges):
            yy = -330 + k * 34
            ctx.move_to(-110, yy); ctx.line_to(-80, yy); stroke(ctx, INKC, 9)
            ctx.move_to(-110, yy + 7); ctx.line_to(-82, yy + 7); stroke(ctx, WHITE, 4, 0.7)
    if shine > 0:
        tw = 0.5 + 0.5 * math.sin(shine * 6)
        ctx.move_to(60, -420); ctx.line_to(60, -300); stroke(ctx, WHITE, 10, 0.4 + 0.4 * tw)
    ctx.restore()


def finger(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -40, -30, 260, 60, 30); fill_ink(ctx, SKIN, 5)
    ellipse(ctx, -10, 0, 24, 18); fill(ctx, mix(SKIN, WHITE, 0.4))
    ctx.restore()


def steam(ctx, T, a=0.6):
    for k in range(14):
        q = (T * 0.15 + k / 14) % 1.0
        circle(ctx, (k * 173) % W, 1300 - 1300 * q, 90 + 40 * math.sin(k)); fill(ctx, WHITE, a * 0.35 * (1 - q))


def file_tool(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, 0, -18, 240, 36, 8); fill_ink(ctx, (0.70, 0.72, 0.76), 4)
    for k in range(10):
        ctx.move_to(14 + 22 * k, -16); ctx.line_to(26 + 22 * k, 16); stroke(ctx, INKC, 2)
    rrect(ctx, 230, -24, 120, 48, 16); fill_ink(ctx, (0.55, 0.32, 0.18), 4)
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
    """El chico raya con una lima el lateral de un bote gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    bottle(ctx, 640, 1340, 1.6, SHAMP, ridges=True)
    ph = math.sin(T * 9)
    fy = 1340 - 1.6 * 260 + 50 * ph
    file_tool(ctx, 640 - 1.6 * 110 - 40, fy, 1.0, rot=math.pi)
    for j in range(5):
        q = (T * 2.2 + j / 5) % 1.0
        circle(ctx, 640 - 1.6 * 110 - 10 - 40 * q, fy + 120 * q * q, 7); fill(ctx, WHITE, 1 - q)
    worker(ctx, 960, 1040, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6 + 0.4 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy cut little lines into the side of every shampoo bottle on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con rayas se nota al tacto ✓ / dos botes lisos iguales ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        steam(ctx, T, 0.9)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        bottle(ctx, 290, 1230, 0.95, SHAMP, ridges=True)
        finger(ctx, 290 - 0.95 * 110 - 230, 1230 - 0.95 * 260, 1.0)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        bottle(ctx, 700, 1230, 0.6, SHAMP, ridges=False, name="?")
        bottle(ctx, 920, 1230, 0.6, COND, ridges=False, name="?")
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 560, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 560, 1.2, pop(lt, 2.00), ok=False)
        label(ctx, "FEEL IT", 270, 1290, pop(lt, 1.80), rgb=OKG, size=52)
        label(ctx, "WHICH ONE?", 810, 1290, pop(lt, 2.00), rgb=RED, size=52)
    gancho(ctx, ["WHY THE LINES", ("ON THE BOTTLE?", WHITE)], T, t_fin=2.8, size=88)


# 4.23 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S BOTTLES")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL BOTTLES")
    ctx.restore()
    label(ctx, "BEST SHAMPOO BOTTLE", W / 2, 300, pop(lt, 4.69 - 4.23), rgb=YELLOW, size=54)


# 5.90 "His boss sees the lines. Kid, you scratched them all."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    bottle(ctx, 660, 1250, 1.0, SHAMP, ridges=True)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.95 else "normal", look=1)
    if T > 6.95:
        thumb_circle(ctx, 660 - 95, 1250 - 255, 80, 140)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU SCRATCHED THEM ALL!", W / 2, 330, pop(lt, 7.42 - 5.90), size=46)


# 8.82 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        bottle(ctx, 200 + k * 220, 1250, 0.75, SHAMP, ridges=T > 9.1 + 0.3 * k)
    worker(ctx, 900, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.14 "The other company makes smooth, shiny bottles. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    bottle(ctx, 300, 1250, 0.9, SHAMP, ridges=False, shine=T)
    bottle(ctx, 560, 1250, 0.9, COND, ridges=False, name="CONDITIONER", shine=T + 1)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 700, 640, 90 + 30 * tw, 1.0)
    worker(ctx, 930, 960, 0.65, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.55:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1290, 100, pop(lt, 12.55 - 10.14 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL BOTTLES", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SMOOTH & SHINY", W / 2, 420, pop(lt, 11.31 - 10.14), rgb=YELLOW, size=52)


# 13.48 "Then the families start showering."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    worker(ctx, 450, 820, 1.0, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="feliz")
    for j in range(8):
        q = (T * 2.5 + j / 8) % 1.0
        ctx.move_to(380 + 20 * j, 380 + 500 * q); ctx.line_to(380 + 20 * j, 420 + 500 * q); stroke(ctx, (0.55, 0.80, 1.0), 6)
    bottle(ctx, 820, 1250, 0.55, SHAMP, ridges=False)
    bottle(ctx, 960, 1250, 0.55, COND, ridges=False, name="COND.")
    steam(ctx, T, 0.8)
    ctx.restore()
    label(ctx, "SHOWER TIME", W / 2, 330, pop(lt, 14.49 - 13.48), rgb=YELLOW, size=58)


# 15.01 "Day one, a guy with soap in his eyes grabs the wrong bottle. Week one, a kid washes his hair with body wash.
#        By month one, a blind grandma squeezes conditioner into her hair three times and still can't find the shampoo."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.71 else (1 if T < 20.17 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    steam(ctx, T, 0.8)
    if stage == 0:
        worker(ctx, 330, 820, 1.0, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock")
        for k in range(5):
            circle(ctx, 280 + 25 * k, 790 - 10 * math.sin(k), 22); fill_ink(ctx, WHITE, 3)
        bottle(ctx, 720, 1250, 0.6, SHAMP, ridges=False)
        q = clamp((T - 16.66) / 0.5)
        bottle(ctx, 900, 1250 - 200 * q, 0.6, COND, ridges=False, name="COND.")
    elif stage == 1:
        worker(ctx, 360, 860, 0.8, T, col=(0.95, 0.65, 0.30), k=3, hat_kind="none", mood="triste")
        for k in range(6):
            circle(ctx, 300 + 24 * k, 790, 26); fill_ink(ctx, BODY, 3)
        bottle(ctx, 760, 1250, 0.75, BODY, ridges=False, name="BODY WASH")
    else:
        worker(ctx, 330, 860, 0.9, T, col=(0.70, 0.70, 0.75), k=6, hat_kind="none", mood="triste")
        ctx.move_to(420, 1000); ctx.line_to(520, 1340); stroke(ctx, WHITE, 12)
        ctx.move_to(498, 1270); ctx.line_to(520, 1340); stroke(ctx, RED, 12)
        for k in range(3):
            if T > 23.43 + 0.25 * k:
                circle(ctx, 270 + 60 * k, 760, 30); fill_ink(ctx, COND, 3)
        bottle(ctx, 720, 1250, 0.6, COND, ridges=False, name="?")
        bottle(ctx, 900, 1250, 0.6, SHAMP, ridges=False, name="?")
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S BOTTLES", step, col=RED)
    if stage == 0 and T > 17.17:
        label(ctx, "WRONG BOTTLE", W / 2, 1290, pop(lt, 17.17 - 15.01), rgb=RED, size=58)
    if stage == 1 and T > 19.60:
        label(ctx, "BODY WASH?!", W / 2, 1290, pop(lt, 19.60 - 15.01), rgb=RED, size=58)
    if stage == 2:
        label(ctx, "BLIND GRANDMA", 330, 560, pop(lt, 21.21 - 15.01), rgb=YELLOW, size=44)
        if T > 23.90:
            label(ctx, "3 TIMES!", W / 2, 1290, pop(lt, 23.90 - 15.01), rgb=RED, size=62)


# 25.81 "His boss checks the kid's bottles. Eyes closed. One touch. Lines mean shampoo."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    steam(ctx, T, 0.9)
    bottle(ctx, 520, 1260, 1.25, SHAMP, ridges=True, name="")
    if T > 28.26:
        q = clamp((T - 28.26) / 0.3)
        finger(ctx, 520 - 1.25 * 110 - 230 - 120 * (1 - q), 1260 - 1.25 * 245, 1.1)
    worker(ctx, 940, 560, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="feliz" if T > 29.08 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S BOTTLES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 27.39 and T < 29.08:
        label(ctx, "EYES CLOSED", W / 2, 1290, pop(lt, 27.39 - 25.81), rgb=YELLOW, size=58)
    if T > 29.08:
        label(ctx, "LINES = SHAMPOO", W / 2, 1290, pop(lt, 29.08 - 25.81), rgb=OKG, size=58)


# 30.19 "You see, in the shower you can't read labels, so your fingers have to do the reading."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    bottle(ctx, 560, 1300, 1.4, SHAMP, ridges=T > 32.67)
    fog = clamp((T - 30.6) / 0.8)
    ctx.set_source_rgba(1, 1, 1, 0.75 * fog); ctx.rectangle(-300, -300, W + 600, H + 600); ctx.fill()
    if T > 32.67:
        bottle(ctx, 560, 1300, 1.4, mix(SHAMP, WHITE, 0.55), ridges=True, name="")
        finger(ctx, 560 - 1.4 * 110 - 230, 1300 - 1.4 * 250 + 30 * math.sin(T * 5), 1.15)
    ctx.restore()
    if T < 32.67:
        label(ctx, "CAN'T READ IT", W / 2, 330, pop(lt, 31.65 - 30.19), rgb=RED, size=58)
    else:
        label(ctx, "FINGERS READ IT", W / 2, 330, pop(lt, 32.67 - 30.19), rgb=OKG, size=58)


# 33.95 "Like the little bumps on your keyboard."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    keys = "ASDFGHJKL"
    for i, ch in enumerate(keys):
        x = 70 + i * 106
        rrect(ctx, x, 860, 96, 96, 14); fill_ink(ctx, (0.92, 0.92, 0.95), 4)
        text(ctx, ch, x + 48, 900, 40, INKC, shadow=False)
        if ch in "FJ":
            ctx.move_to(x + 30, 940); ctx.line_to(x + 66, 940); stroke(ctx, INKC, 7)
            if T > 34.33:
                thumb_circle(ctx, x + 48, 910, 70, 70)
    ctx.restore()
    label(ctx, "KEYBOARD BUMPS", W / 2, 330, pop(lt, 34.33 - 33.95), rgb=YELLOW, size=58)


# 35.21 "In other words, the lines weren't scratches. They were a label for your fingers."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    bottle(ctx, W / 2, 1300, 1.3, SHAMP, ridges=True)
    if T > 38.69:
        finger(ctx, W / 2 - 1.3 * 110 - 230, 1300 - 1.3 * 255, 1.1)
    ctx.restore()
    if T < 37.52:
        stamp(ctx, "SCRATCHES?", W / 2, 330, (T - 36.79) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A FINGER LABEL", W / 2, 330, (T - 37.96) / 0.25, col=OKG, size=96)


# 39.30 "That's why some shampoo bottles have ridges."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    bottle(ctx, 420, 1280, 1.05, SHAMP, ridges=True)
    bottle(ctx, 760, 1280, 1.05, COND, ridges=False, name="CONDITIONER")
    if T > 40.80:
        thumb_circle(ctx, 420 - 100, 1280 - 270, 80, 140)
    ctx.restore()
    label(ctx, "YOUR SHAMPOO", W / 2, 300, pop(lt, 39.89 - 39.30), rgb=YELLOW, size=58)


# 41.24 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (4.23, e2), (5.90, e3), (8.82, e4), (10.14, e5), (13.48, e6), (15.01, e7), (25.81, e8),
           (30.19, e9), (33.95, e10), (35.21, e11), (39.30, e12), (41.24, e13)]

SFX = [(0.2, "squish"), (0.9, "squish"), (1.5, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (4.19, "whoosh"), (4.69, "pop"), (5.86, "whoosh"), (6.95, "tick"), (7.42, "drum"), (8.78, "whoosh"),
       (9.1, "squish"), (9.4, "squish"), (9.7, "squish"), (10.10, "whoosh"), (11.31, "pop"), (12.55, "pop"),
       (13.44, "whoosh"), (14.49, "bell"), (14.97, "whoosh"), (17.17, "thud"), (17.71, "tick"), (19.60, "thud"),
       (20.17, "tick"), (23.90, "drum"), (25.77, "whoosh"), (28.26, "tick"), (29.08, "ding"), (30.15, "whoosh"),
       (32.67, "pop"), (33.91, "whoosh"), (34.33, "pop"), (36.79, "thud"), (37.96, "thud"), (39.26, "whoosh"),
       (40.80, "pop"), (41.20, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    bottle(ctx, W / 2, 1620, 1.7, SHAMP, ridges=True)
    thumb_circle(ctx, W / 2 - 1.7 * 95, 1620 - 1.7 * 245, 110, 190)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE LINES", ("ON YOUR SHAMPOO?", WHITE)], y=260, size=130)
