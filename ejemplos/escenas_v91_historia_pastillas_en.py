"""v91 (EN) formato «historia»: por qué los botes de pastillas de farmacia (EE. UU.) son naranjas.
El plástico ámbar/naranja bloquea la mayor parte de la luz ultravioleta, que puede degradar algunos medicamentos
fotosensibles, y aun así deja ver lo que hay dentro. Fuentes: RxSaver «Why are pill bottles orange?»
(«helps keep UV light from damaging the medications»); Mental Floss «Why prescription bottles are orange»
(«designed to protect the pills inside from harmful ultraviolet rays»)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(23.48, 32.97)   # "You see" -> "...sunglasses for your pills."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
AMBER = (0.98, 0.58, 0.10)
CLEAR = (0.85, 0.93, 0.98)
PILL = (0.98, 0.98, 1.0)
PILL2 = (0.40, 0.65, 0.95)
BAD = (0.62, 0.55, 0.42)
UV = (0.72, 0.35, 0.98)
KITCH = (0.98, 0.93, 0.82)


def kitchen_bg(ctx, wall=KITCH, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-260, W + 300, 150):
        ctx.rectangle(x, -300, 6, floor_y + 300); fill(ctx, mix(wall, INKC, 0.05))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.78, 0.66, 0.52), 5)


def lab_bg(ctx, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, (0.86, 0.92, 0.90))
    for y in range(-300, floor_y, 160):
        ctx.rectangle(-300, y, W + 600, 6); fill(ctx, (0.80, 0.86, 0.84))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.60, 0.66, 0.66), 5)


def pill_bottle(ctx, x, y, s, tint=1.0, bad=0.0, T=0.0, label_on=True):
    """Bote de farmacia. (x, y) = base. tint 1 = naranja, 0 = transparente. bad 0..1 = pastillas estropeadas."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 150, 16, 0.3)
    body = mix(CLEAR, AMBER, tint)
    rrect(ctx, -130, -420, 260, 420, 34); fill_ink(ctx, body, 6)
    # pastillas
    for k in range(11):
        px = -85 + (k * 47) % 175
        py = -50 - 52 * (k // 4) - 18 * (k % 2)
        col = mix(PILL if k % 3 else PILL2, BAD, bad)
        ellipse(ctx, px, py, 36, 22); fill_ink(ctx, col, 3)
        if bad > 0.3:
            circle(ctx, px + 8, py - 4, 7 * bad); fill(ctx, (0.40, 0.33, 0.25), 0.8)
    # tinte por encima (se ve a través)
    rrect(ctx, -130, -420, 260, 420, 34); fill(ctx, body, 0.35 + 0.25 * tint)
    ctx.rectangle(-100, -400, 24, 360); fill(ctx, WHITE, 0.35)
    if label_on:
        rrect(ctx, -110, -330, 220, 120, 8); fill_ink(ctx, WHITE, 3)
        text(ctx, "Rx", -60, -270, 44, (0.20, 0.30, 0.60), shadow=False)
        for k in range(3):
            ctx.rectangle(-20, -305 + 28 * k, 110 - 25 * k, 10); fill(ctx, (0.70, 0.72, 0.78))
    rrect(ctx, -145, -490, 290, 80, 18); fill_ink(ctx, WHITE, 5)
    for k in range(9):
        ctx.rectangle(-130 + 32 * k, -485, 8, 70); fill(ctx, (0.85, 0.86, 0.90))
    ctx.restore()


def sun_rays(ctx, x, y, T, a=1.0, n=5, length=500, ang=0.9, uv=False):
    for k in range(n):
        q = (T * 1.2 + k / n) % 1.0
        a0 = ang + 0.12 * (k - n / 2)
        x0 = x + 60 * math.cos(a0); y0 = y + 60 * math.sin(a0)
        x1 = x + length * math.cos(a0); y1 = y + length * math.sin(a0)
        ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        ctx.set_dash([24, 18], -60 * T if uv else 0)
        stroke(ctx, UV if uv else (1.0, 0.85, 0.30), 9, a)
        ctx.set_dash([])


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pinta de naranja con un rodillo un bote de pastillas transparente gigante."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    lab_bg(ctx)
    q = 0.5 + 0.5 * math.sin(T * 3)
    pill_bottle(ctx, 360, 1300, 1.7, tint=0.0, T=T, label_on=False)
    # parte ya pintada (de abajo hacia arriba hasta el rodillo)
    ry = 1300 - 1.7 * (60 + 300 * q)
    ctx.save(); ctx.rectangle(0, ry, W, 2000); ctx.clip()
    pill_bottle(ctx, 360, 1300, 1.7, tint=1.0, T=T, label_on=False)
    ctx.restore()
    rrect(ctx, 120, ry - 40, 480, 80, 36); fill_ink(ctx, AMBER, 6)
    for j in range(5):
        ctx.rectangle(150 + 90 * j, ry - 40, 10, 80); fill(ctx, INKC, 0.35)
    ctx.move_to(600, ry); ctx.line_to(720, ry - 80); ctx.line_to(800, ry - 80); stroke(ctx, INKC, 16)
    for j in range(3):
        qq = (T * 1.8 + j / 3) % 1.0
        circle(ctx, 200 + 140 * j, ry + 40 + 120 * qq, 12); fill(ctx, AMBER, 1 - qq)
    worker(ctx, 890, 760, 0.85, T, col=KID, k=1, mood="feliz", arm=0.9, hat_kind="none")
    ctx.restore()


# 0.03 "This guy dyed every pill bottle orange on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: naranja al sol, pastillas bien ✓ / transparente al sol, pastillas estropeadas ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        kitchen_bg(ctx)
        circle(ctx, W / 2, 500, 80); fill_ink(ctx, (1.0, 0.85, 0.30), 5)
        sun_rays(ctx, W / 2, 500, T, n=3, length=480, ang=2.2)
        sun_rays(ctx, W / 2, 500, T, n=3, length=480, ang=0.95)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        pill_bottle(ctx, 270, 1200, 1.0, tint=1.0, T=T)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        pill_bottle(ctx, 810, 1200, 1.0, tint=0.0, bad=clamp((T - 1.9) / 0.6), T=T)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 650, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1270, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1270, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY IS IT", ("ORANGE?", WHITE)], T, t_fin=2.8, size=110)


# 3.00 "See, two pharmacies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S PHARMACY"), (800, RIV, "RIVAL PHARMACY")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.95, 0.95, 0.95), 5)
        rrect(ctx, -180, -420, 360, 200, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -60, -170, 120, 170, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        ctx.rectangle(-25, -520, 50, 120); fill(ctx, OKG); ctx.rectangle(-60, -485, 120, 50); fill(ctx, OKG)
        rrect(ctx, -215, -660, 430, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -620, 36, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST PILL BOTTLE", W / 2, 300, pop(lt, 3.46 - 3.00), rgb=YELLOW, size=54)


# 4.65 "His boss sees the bottles. Kid, people want to see their pills."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    lab_bg(ctx)
    pill_bottle(ctx, 640, 1250, 1.15, tint=1.0, T=T)
    worker(ctx, 190, 960, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.45 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 190, 760, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, PEOPLE WANT TO SEE THEIR PILLS!", W / 2, 330, pop(lt, 5.97 - 4.65), size=46)


# 7.69 "But the kid keeps dyeing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    lab_bg(ctx)
    for k in range(3):
        tn = clamp((T - (7.9 + 0.35 * k)) / 0.3)
        pill_bottle(ctx, 150 + 250 * k, 1250, 0.7, tint=tn, T=T)
    worker(ctx, 900, 840, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.10 "The other pharmacy uses crystal clear bottles. Everybody loves them. They look so clean."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    lab_bg(ctx)
    pill_bottle(ctx, 360, 1250, 1.2, tint=0.0, T=T)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 360, 860, 90 + 30 * tw, pop(lt, 10.29 - 9.10))
    worker(ctx, 880, 860, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 11.55:
        for k in range(3):
            icon(ctx, "❤️", 700 + k * 130, 600, 90, pop(lt, 11.55 - 9.10 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL BOTTLES", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "CRYSTAL CLEAR", W / 2, 420, pop(lt, 10.71 - 9.10), rgb=YELLOW, size=52)


def window(ctx, T, sun=True):
    rrect(ctx, 150, 330, 780, 640, 14); fill_ink(ctx, (0.60, 0.82, 1.0), 7)
    ctx.rectangle(536, 330, 10, 640); fill(ctx, WHITE)
    ctx.rectangle(150, 645, 780, 10); fill(ctx, WHITE)
    if sun:
        circle(ctx, 760, 480, 75); fill_ink(ctx, (1.0, 0.85, 0.30), 5)
    rrect(ctx, 100, 960, 880, 50, 10); fill_ink(ctx, WHITE, 5)   # alféizar


# 13.66 "Then the bottles go home, right by the sunny kitchen window."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx)
    window(ctx, T, sun=T > 15.0)
    if T > 15.3:
        sun_rays(ctx, 760, 480, T, n=4, length=520, ang=2.0)
    pill_bottle(ctx, 400, 960, 0.75, tint=0.0, T=T)
    ctx.restore()
    label(ctx, "SUNNY WINDOW", W / 2, 1290, pop(lt, 15.28 - 13.66), rgb=YELLOW, size=58)


# 16.22 "Week one, perfect. Month one, some pills start to change color.
#        By month three, the medicine is weaker, and nobody can tell."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.33 else (1 if T < 19.59 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx)
    window(ctx, T)
    sun_rays(ctx, 760, 480, T, n=4, length=520, ang=2.0)
    bad = 0.0 if stage == 0 else (0.5 * clamp((T - 19.01) / 0.5) if stage == 1 else 0.5 + 0.5 * clamp((T - 20.84) / 0.5))
    if stage < 2:
        pill_bottle(ctx, 400, 960, 0.75, tint=0.0, bad=bad, T=T)
    else:
        pill_bottle(ctx, 300, 960, 0.75, tint=0.0, bad=bad, T=T)
        worker(ctx, 780, 1000, 0.75, T, col=(0.45, 0.70, 0.45), k=4, mood="triste" if T > 21.0 else "normal", hat_kind="none")
        if T > 21.64:
            icon(ctx, "❓", 780, 860, 120, pop(lt, 21.64 - 16.22))
    ctx.restore()
    step = ("WEEK 1", "MONTH 1", "MONTH 3")[stage]
    cal(ctx, W / 2, 230, 0.6, "RIVAL'S PILLS", step, col=RED)
    if stage == 0 and T > 16.98:
        label(ctx, "PERFECT", W / 2, 1290, pop(lt, 16.98 - 16.22), rgb=OKG, size=58)
    if stage == 1 and T > 19.01:
        label(ctx, "CHANGING COLOR", W / 2, 1290, pop(lt, 19.01 - 16.22), rgb=RED, size=56)
    if stage == 2 and T > 21.01:
        label(ctx, "WEAKER MEDICINE", W / 2, 1290, pop(lt, 21.01 - 16.22), rgb=RED, size=56)


# 22.50 "His pills still work."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen_bg(ctx)
    window(ctx, T)
    sun_rays(ctx, 760, 480, T, n=4, length=520, ang=2.0)
    pill_bottle(ctx, 400, 960, 0.75, tint=1.0, T=T)
    ctx.restore()
    label(ctx, "THE KID'S BOTTLE", W / 2, 1180, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=48)
    if T > 22.91:
        label(ctx, "STILL WORKS", W / 2, 1290, pop(lt, 22.91 - 22.50), rgb=OKG, size=58)


def molecule(ctx, x, y, s, crack=0.0):
    for k in range(6):
        a = k * math.pi / 3
        off = 60 * crack * (1 if k < 3 else -1)
        ctx.move_to(x + off + 110 * s * math.cos(a), y + 110 * s * math.sin(a))
        ctx.line_to(x + off + 110 * s * math.cos(a + math.pi / 3), y + 110 * s * math.sin(a + math.pi / 3))
        stroke(ctx, (0.85, 0.90, 1.0), 12)
        circle(ctx, x + off + 110 * s * math.cos(a), y + 110 * s * math.sin(a), 22 * s); fill_ink(ctx, PILL2, 4)


# 23.48 "You see, sunlight carries ultraviolet light. You can't see it, but it can break down the chemicals in some medicines."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    circle(ctx, 220, 420, 110); fill_ink(ctx, (1.0, 0.85, 0.30), 6)
    if T > 24.77:
        sun_rays(ctx, 220, 420, T, n=4, length=620, ang=0.75, uv=True)
    molecule(ctx, 700, 980, 1.2, crack=clamp((T - 26.81) / 0.5))
    ctx.restore()
    label(ctx, "ULTRAVIOLET", W / 2, 300, pop(lt, 24.77 - 23.48), rgb=UV, size=60)
    if T > 25.79 and T < 26.81:
        label(ctx, "INVISIBLE", W / 2, 1290, pop(lt, 25.79 - 23.48), rgb=WHITE, size=58)
    if T > 26.81:
        label(ctx, "BREAKS MEDICINE", W / 2, 1290, pop(lt, 26.81 - 23.48), rgb=RED, size=56)


# 28.61 "The orange plastic blocks most of it, and still lets you see inside."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    pill_bottle(ctx, 640, 1250, 1.3, tint=1.0, T=T)
    for k in range(4):
        y0 = 560 + 150 * k
        q = (T * 1.5 + k / 4) % 1.0
        ctx.move_to(60, y0); ctx.line_to(60 + 380 * clamp(q * 1.5), y0)
        ctx.set_dash([24, 18], -60 * T); stroke(ctx, UV, 9); ctx.set_dash([])
    if T > 29.8:
        for k in range(4):
            icon(ctx, "✋", 450, 560 + 150 * k, 70, pop(lt, 29.8 - 28.61 + 0.08 * k))
    if T > 31.32:
        icon(ctx, "👁️", 900, 560, 120, pop(lt, 31.32 - 28.61))
    ctx.restore()
    label(ctx, "ORANGE BLOCKS UV", W / 2, 300, pop(lt, 29.8 - 28.61), rgb=AMBER, size=56)
    if T > 31.32:
        label(ctx, "YOU STILL SEE INSIDE", W / 2, 1310, pop(lt, 31.32 - 28.61), rgb=OKG, size=52)


# 31.51 "Like sunglasses for your pills."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.save(); ctx.translate(W / 2, 950); ctx.rotate(0.1 * math.sin(T * 3))
    rrect(ctx, -260, -140, 520, 280, 140); fill_ink(ctx, PILL, 7)
    ctx.rectangle(0, -140, 260, 280); ctx.save(); rrect(ctx, -260, -140, 520, 280, 140); ctx.clip()
    ctx.rectangle(0, -140, 260, 280); fill(ctx, PILL2); ctx.restore()
    rrect(ctx, -200, -70, 170, 90, 30); fill_ink(ctx, (0.10, 0.10, 0.12), 5)
    rrect(ctx, 30, -70, 170, 90, 30); fill_ink(ctx, (0.10, 0.10, 0.12), 5)
    ctx.move_to(-30, -40); ctx.line_to(30, -40); stroke(ctx, INKC, 10)
    ctx.move_to(-60, 70); ctx.curve_to(-20, 100, 20, 100, 60, 70); stroke(ctx, INKC, 8)
    ctx.restore()
    ctx.restore()
    label(ctx, "SUNGLASSES", W / 2, 300, pop(lt, 31.68 - 31.51), rgb=YELLOW, size=60)


# 32.97 "In other words, the orange wasn't decoration. It was sunscreen."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    lab_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    pill_bottle(ctx, W / 2, 1300, 1.25, tint=1.0, T=T)
    ctx.restore()
    if T < 35.20:
        stamp(ctx, "DECORATION?", W / 2, 380, (T - 34.56) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "SUNSCREEN", W / 2, 380, (T - 35.51) / 0.25, col=OKG, size=110)
        if T > 35.51:
            icon(ctx, "🧴", 900, 700, 140, pop(lt, 35.51 - 32.97))


# 36.19 "That's why your pill bottle is orange."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    kitchen_bg(ctx)
    pill_bottle(ctx, W / 2, 1300, 1.4, tint=1.0, T=T)
    if T > 37.38:
        thumb_circle(ctx, W / 2, 1000, 260, 330)
    ctx.restore()
    label(ctx, "YOUR PILL BOTTLE", W / 2, 300, pop(lt, 36.82 - 36.19), rgb=YELLOW, size=56)


# 38.20 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.00, e2), (4.65, e3), (7.69, e4), (9.10, e5), (13.66, e6), (16.22, e7), (22.50, e8),
           (23.48, e9), (28.61, e10), (31.51, e11), (32.97, e12), (36.19, e13), (38.20, e14)]

SFX = [(0.3, "squish"), (1.0, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.1, "thud"),
       (2.96, "whoosh"), (3.46, "pop"), (4.61, "whoosh"), (5.45, "tick"), (5.97, "drum"), (7.65, "whoosh"),
       (7.9, "pop"), (8.25, "pop"), (8.6, "pop"), (9.06, "whoosh"), (10.71, "pop"), (11.55, "pop"),
       (13.62, "whoosh"), (15.28, "ding"), (16.18, "whoosh"), (16.98, "ding"), (17.33, "tick"), (19.01, "squish"),
       (19.59, "tick"), (21.01, "thud"), (22.46, "whoosh"), (22.91, "ding"), (23.44, "whoosh"), (24.77, "rise"),
       (26.81, "crack"), (28.57, "whoosh"), (29.8, "thud"), (31.32, "pop"), (31.47, "whoosh"), (34.56, "thud"),
       (35.51, "thud"), (36.15, "whoosh"), (37.38, "pop"), (38.16, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen_bg(ctx, floor_y=1650)
    pill_bottle(ctx, W / 2, 1640, 2.0, tint=1.0, T=0.3)
    thumb_circle(ctx, W / 2, 1220, 330, 450)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY IS IT", ("ORANGE?", WHITE)], y=260, size=160)
