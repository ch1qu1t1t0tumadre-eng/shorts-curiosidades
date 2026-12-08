"""v65 (EN) formato «historia»: por qué los tubos de pasta de dientes tienen un cuadradito de color
(marca óptica / eye mark: un sensor de luz de la máquina gira el tubo hasta ver la marca y así sabe
dónde cortar y sellar; NO es un código secreto de ingredientes)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.96, 34.76)   # "You see" -> "In other words"

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TUBEC = (0.97, 0.97, 0.99)
STRIPE = (0.15, 0.55, 0.85)
PASTE = (0.55, 0.85, 0.95)
SQ = (0.12, 0.22, 0.55)
FACT = (0.86, 0.84, 0.92)
METAL = (0.70, 0.72, 0.80)


def factory_bg(ctx, wall=FACT, floor_y=1250):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, -300, 26, floor_y + 300); fill(ctx, mix(wall, INKC, 0.08))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.50, 0.52, 0.60), 5)


def tube(ctx, x, y, s, sq=True, sq_dx=0.0, seal=0, rot=0.0, leak=0.0, sqa=1.0):
    """Tubo vertical. (x, y) = centro. Extremo plano (el que se sella) ARRIBA, tapón abajo.
    seal: 0 abierto, 1 sellado recto, -1 sellado torcido. sq_dx: desplaza el cuadradito (tubo girando)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-160, -400); ctx.line_to(160, -400); ctx.line_to(135, 280)
    ctx.curve_to(130, 340, 80, 360, 60, 380); ctx.line_to(-60, 380); ctx.curve_to(-80, 360, -130, 340, -135, 280)
    ctx.close_path(); fill_ink(ctx, TUBEC, 6)
    ctx.rectangle(-150, -120, 290, 70); fill(ctx, STRIPE)
    text(ctx, "SMILE", -5, 20, 70, STRIPE, shadow=False)
    ctx.rectangle(-140, 110, 270, 30); fill(ctx, RED)
    rrect(ctx, -70, 380, 140, 110, 14); fill_ink(ctx, (0.95, 0.95, 0.95), 5)
    for k in range(4):
        ctx.move_to(-55 + k * 36, 395); ctx.line_to(-55 + k * 36, 475); stroke(ctx, mix(WHITE, INKC, 0.3), 4)
    if sq and sqa > 0.01:
        xx = 70 + sq_dx
        if -160 < xx < 120:
            rrect(ctx, xx - 10, -340, 80, 80, 6); fill_ink(ctx, SQ, 4, a=sqa)
    if seal == 1:
        ctx.rectangle(-160, -400, 320, 55); fill_ink(ctx, mix(TUBEC, INKC, 0.12), 4)
        for k in range(9):
            ctx.move_to(-150 + k * 37, -398); ctx.line_to(-150 + k * 37, -347); stroke(ctx, mix(TUBEC, INKC, 0.35), 3)
    elif seal == -1:
        ctx.save(); ctx.translate(0, -330); ctx.rotate(-0.30)
        ctx.rectangle(-180, -35, 360, 55); fill_ink(ctx, mix(TUBEC, INKC, 0.12), 4)
        ctx.restore()
    if leak > 0.01:
        for k in range(3):
            ellipse(ctx, 120 + k * 10, -420 - 50 * leak - 30 * k, 40 * leak + 10, 26 * leak + 8); fill_ink(ctx, PASTE, 4)
    ctx.restore()


def brush(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -30, -260, 60, 200, 20); fill_ink(ctx, WOOD, 4)
    ctx.rectangle(-45, -70, 90, 40); fill_ink(ctx, METAL, 4)
    ctx.move_to(-45, -30); ctx.line_to(45, -30); ctx.line_to(35, 40); ctx.line_to(-35, 40); ctx.close_path(); fill_ink(ctx, SQ, 4)
    ctx.restore()


def jaws(ctx, x, y, w, close):
    """Mordazas de sellado (se cierran con close 0..1)."""
    g = 90 * (1 - close)
    for sgn in (-1, 1):
        rrect(ctx, x - w / 2, y + sgn * (g + 20) - 20, w, 40, 8); fill_ink(ctx, METAL, 5)
    ctx.rectangle(x - 30, y - 420, 60, 300 - g); fill_ink(ctx, mix(METAL, INKC, 0.2), 4)


def company(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210, -560, 420, 560); fill_ink(ctx, (0.92, 0.90, 0.95), 5)
    for c in range(3):
        ctx.move_to(-210 + c * 140, -560); ctx.line_to(-140 + c * 140, -640); ctx.line_to(-70 + c * 140, -560); fill_ink(ctx, (0.80, 0.78, 0.86), 4)
    for c in range(3):
        rrect(ctx, -170 + c * 120, -470, 90, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -90, -160, 180, 160, 8); fill_ink(ctx, (0.60, 0.62, 0.70), 4)
    rrect(ctx, -200, -330, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -295, 38, WHITE, shadow=False)
    ctx.restore()
    tube(ctx, x + 150 * s, y - 760 * s, 0.30 * s, sq=(col == KID))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pinta un cuadrado oscuro en un tubo GIGANTE (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    factory_bg(ctx)
    tube(ctx, 400, 800, 1.05, sq=True, sqa=0.35 + 0.65 * clamp(T / 1.4))
    ph = 1 - abs((T * 2.4) % 2 - 1)
    bx, by = 400 + 1.05 * 110 + 90 + 20 * ph, 800 - 1.05 * 300 - 70 + 30 * ph
    for j in range(5):   # gotas de pintura
        q = (T * 2.2 + j / 5) % 1.0
        circle(ctx, bx + 40 * math.sin(j * 2.3), by + 40 + 120 * q, 9); fill(ctx, SQ, 1 - q)
    ctx.move_to(860, 640); ctx.line_to(bx + 60, by - 180); stroke(ctx, INKC, 16)
    brush(ctx, bx, by, 1.2, rot=0.55 + 0.15 * ph)
    worker(ctx, 900, 480, 1.1, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="cap")
    ctx.restore()


# 0.03 "This guy painted a square on every toothpaste tube on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con cuadrado sellado recto ✓ / sin cuadrado torcido y goteando ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.06), (dur - 1.7, 1.0)]), W / 2, 900)
        factory_bg(ctx)
        tube(ctx, 280, 900, 0.75, sq=True, seal=1)
        tube(ctx, 800, 900, 0.75, sq=False, seal=-1, leak=ease(clamp((T - 1.9) / 0.6)))
        ctx.restore()
        check(ctx, 280, 460, 1.4, pop(lt, 1.85), ok=True)
        check(ctx, 800, 460, 1.4, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY IS THIS SQUARE", ("ON YOUR TOOTHPASTE?", WHITE)], T, t_fin=2.9, size=82)


# 3.61 "See, two factories are racing to fill a million tubes."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    company(ctx, 280, 1250, 0.9, KID, "KID'S FACTORY")
    company(ctx, 800, 1250, 0.9, RIV, "RIVAL FACTORY")
    ctx.restore()
    label(ctx, "1,000,000 TUBES", W / 2, 300, pop(lt, 5.53 - 3.61), rgb=YELLOW, size=56)


# 6.45 "His boss sees the squares. Kid, you're wasting paint."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    for k in range(3):
        tube(ctx, 470 + k * 230, 920, 0.48, sq=True)
    worker(ctx, 150, 760, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.21 else "normal", look=1)
    if T > 7.21:
        for k in range(3):
            thumb_circle(ctx, 470 + k * 230 + 0.48 * 100, 920 - 0.48 * 300, 55, 55)
    ctx.restore()
    label(ctx, "BOSS", 150, 520, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE WASTING PAINT!", W / 2, 330, pop(lt, 7.92 - 6.45), size=46)


# 9.26 "But the kid keeps painting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    factory_bg(ctx)
    n = 1 + int(clamp((T - 9.3) / 0.9) * 3)
    for k in range(4):
        tube(ctx, 160 + k * 200, 950, 0.42, sq=(k < n))
    brush(ctx, 160 + min(n, 3) * 200 + 60, 780, 0.8, rot=0.5 + 0.2 * math.sin(T * 12))
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.53 "The other factory makes clean, perfect tubes. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx)
    tube(ctx, W / 2, 880, 0.9, sq=False)
    worker(ctx, 930, 760, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="cap")
    ctx.restore()
    if T > 12.92:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1200, 100, pop(lt, 12.92 - 10.53 + 0.15 * k))
    label(ctx, "RIVAL FACTORY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "CLEAN & PERFECT", W / 2, 420, pop(lt, 11.72 - 10.53), rgb=YELLOW, size=48)


# 13.98 "Then the machines start sealing. Tube one, cut a little crooked. Tube ten, sealed right through the logo.
#        By noon, thousands of tubes are leaking toothpaste all over the floor."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 15.43 else (1 if T < 16.93 else (2 if T < 18.86 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx)
    if stage < 3:
        c = ease(clamp(((T - 13.98) % 1.5) / 0.5)) if stage == 0 else 1.0
        if stage == 0:
            tube(ctx, W / 2, 950, 0.8, sq=False, seal=0)
            jaws(ctx, W / 2, 950 - 0.8 * 370, 330, c)
        elif stage == 1:
            tube(ctx, W / 2, 950, 0.8, sq=False, seal=-1, leak=ease(clamp((T - 15.9) / 0.6)))
        else:
            tube(ctx, W / 2, 950, 0.8, sq=False, seal=0)
            # sellado que atraviesa el logo
            ctx.rectangle(W / 2 - 140, 950 - 0.8 * 100 - 25, 280, 50); fill_ink(ctx, mix(TUBEC, INKC, 0.15), 4)
            for k in range(8):
                ctx.move_to(W / 2 - 130 + k * 37, 950 - 0.8 * 100 - 22); ctx.line_to(W / 2 - 130 + k * 37, 950 - 0.8 * 100 + 22); stroke(ctx, mix(TUBEC, INKC, 0.35), 3)
    else:
        sp = ease(clamp((T - 18.9) / 1.4))
        ellipse(ctx, W / 2, 1290, 560 * sp + 10, 60 * sp + 5); fill_ink(ctx, PASTE, 4)
        for k in range(6):
            tube(ctx, 130 + k * 165, 1000 - (k % 2) * 60, 0.34, sq=False, seal=-1, leak=sp, rot=0.15 * ((k % 3) - 1))
    ctx.restore()
    if stage == 3:
        label(ctx, "LEAKING!", W / 2, 520, pop(lt, 20.53 - 13.98), rgb=RED, size=58)
    if stage == 1:
        label(ctx, "CROOKED", W / 2, 1180, pop(lt, 16.47 - 13.98), rgb=RED, size=52)
    if stage == 2:
        label(ctx, "THROUGH THE LOGO", W / 2, 1180, pop(lt, 18.32 - 13.98), rgb=RED, size=48)
    step = ("SEALING", "TUBE 1", "TUBE 10", "NOON")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL FACTORY", step, col=RED)


# 22.35 "His boss checks the kid's tubes. Every single one is sealed perfectly."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    for k in range(4):
        tube(ctx, 300 + k * 200, 960, 0.42, sq=True, seal=1)
        if T > 24.4:
            check(ctx, 300 + k * 200, 1200, 0.7, pop(lt, 24.41 - 22.35 + 0.12 * k), ok=True)
    worker(ctx, 110, 760, 0.8, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 25.0 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S TUBES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "SEALED PERFECTLY", W / 2, 420, pop(lt, 25.09 - 22.35), rgb=OKG, size=50)


# 25.96 "You see, the machine has a light sensor."  +  27.85 "It spins each tube until it spots that dark square,
#        and then it knows exactly where to cut and seal."  (azul)
def sensor_scene(ctx, lt, dur, T, t_start):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx, wall=(0.70, 0.74, 0.88))
    found = T > 30.14
    if T < 27.97:
        dx = -170
    elif not found:
        dx = -170 + 160 * ((T - 27.97) / (30.14 - 27.97))
    else:
        dx = -10
    tube(ctx, 430, 1000, 0.8, sq=True, sq_dx=dx, seal=1 if T > 32.3 else 0)
    # sensor de luz a la derecha
    rrect(ctx, 820, 640, 180, 140, 20); fill_ink(ctx, (0.35, 0.38, 0.48), 5)
    circle(ctx, 830, 710, 34); fill_ink(ctx, (1.0, 0.25, 0.25) if not found else OKG, 4)
    a = pop(lt, 27.21 - t_start)
    if a > 0.01:
        ctx.move_to(800, 710); ctx.line_to(430 + 0.8 * 100, 1000 - 0.8 * 300); stroke(ctx, (1.0, 0.3, 0.3) if not found else OKG, 10 * a)
    if T > 31.9:
        jaws(ctx, 430, 1000 - 0.8 * 370, 330, ease(clamp((T - 32.0) / 0.3)))
    if 27.97 < T < 30.14:
        arrow(ctx, 260, 1330, 600, 1330, 1.0, rgb=WHITE, w=12)
    ctx.restore()
    label(ctx, "LIGHT SENSOR", 860, 860, a, rgb=YELLOW, size=44)
    if found:
        stamp(ctx, "FOUND IT", W / 2, 320, (T - 30.14) / 0.25, col=OKG, size=90)
    if T > 32.16:
        label(ctx, "CUT + SEAL", W / 2, 470, pop(lt, 32.16 - t_start), rgb=WHITE, size=50)


def e8(ctx, lt, dur, T):
    sensor_scene(ctx, lt, dur, T, 25.96)


def e9(ctx, lt, dur, T):
    sensor_scene(ctx, lt + 27.85 - 25.96, dur, T, 25.96)


# 32.88 "Like a dotted line that says cut here."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    rrect(ctx, 120, 600, 840, 560, 24); fill_ink(ctx, PAPER, 6)
    text(ctx, "COUPON", W / 2, 740, 80, RED, shadow=False)
    p = ease(clamp((T - 33.3) / 0.8))
    for k in range(int(16 * p)):
        ctx.rectangle(150 + k * 50, 1000, 28, 8); fill(ctx, INKC)
    if T > 34.2:
        icon(ctx, "✂️", 150 + 16 * 50 * p - 40, 1000, 110, pop(lt, 34.27 - 32.88))
    ctx.restore()
    label(ctx, "CUT HERE", W / 2, 360, pop(lt, 34.27 - 32.88), rgb=YELLOW, size=64)


# 34.76 "In other words, the square wasn't a secret code. It was a target."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    factory_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    tube(ctx, W / 2, 1000, 0.95, sq=True, sq_dx=-60)
    if T > 37.5:
        cx, cy = W / 2 + 0.95 * 40, 1000 - 0.95 * 300
        for r, col in ((150, RED), (105, WHITE), (60, RED)):
            circle(ctx, cx, cy, r * pop(lt, 37.94 - 34.76)); ctx.set_source_rgb(*col); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    if T < 37.5:
        stamp(ctx, "SECRET CODE?", W / 2, 330, (T - 36.30) / 0.25, col=RED, size=90)
    else:
        stamp(ctx, "A TARGET", W / 2, 330, (T - 37.94) / 0.25, col=OKG, size=110)


# 37.99 "That's why your toothpaste tube has a little colored square."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    factory_bg(ctx, wall=(0.93, 0.95, 0.97))
    tube(ctx, W / 2, 960, 0.95, sq=True, seal=1)
    if T > 39.6:
        thumb_circle(ctx, W / 2 + 0.95 * 100, 960 - 0.95 * 300, 90, 90)
    ctx.restore()
    label(ctx, "YOUR TOOTHPASTE", W / 2, 300, pop(lt, 38.35 - 37.99), rgb=YELLOW, size=54)


# 40.36 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.61, e2), (6.45, e3), (9.26, e4), (10.53, e5), (13.98, e6), (22.35, e7), (25.96, e8),
           (27.85, e9), (32.88, e10), (34.76, e11), (37.99, e12), (40.36, e13)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.2, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.55, "whoosh"),
       (5.53, "pop"), (7.21, "tick"), (7.92, "drum"), (9.6, "squish"), (10.1, "squish"), (10.5, "whoosh"), (11.72, "pop"),
       (12.92, "pop"), (13.9, "whoosh"), (14.5, "thud"), (15.43, "crack"), (16.93, "thud"), (18.86, "squish"),
       (20.53, "crack"), (22.3, "whoosh"), (24.41, "ding"), (25.09, "ding"), (25.9, "whoosh"), (27.21, "rise"),
       (28.0, "tick"), (30.14, "ding"), (32.16, "thud"), (32.8, "whoosh"), (34.27, "pop"), (34.7, "thud"),
       (36.30, "thud"), (37.94, "thud"), (37.95, "whoosh"), (39.94, "pop"), (40.3, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 960)
    factory_bg(ctx, floor_y=1500)
    tube(ctx, W / 2, 1050, 1.25, sq=True)
    thumb_circle(ctx, W / 2 + 1.25 * 100, 1050 - 1.25 * 300, 120, 120)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHAT'S THIS", ("SQUARE?", WHITE)], y=260, size=165)
