"""v86 (EN) formato «historia»: por qué el enchufe del secador de pelo tiene una caja enorme.
Es un interruptor de fugas (ALCI / protección contra inmersión): compara la corriente que va y la que vuelve; si una
parte se escapa al agua, corta la corriente en milisegundos. Se puso tras casos de secadores que caían en la bañera.
Fuentes: UL («What is the reset button on your hair dryer»), CPSC (FAQ hand-supported hair dryers), Hunker (ALCI)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.63, 35.79)   # "You see" -> "...never blinks."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILE = (0.72, 0.86, 0.92)
WATER = (0.55, 0.80, 1.0)
DRY = (0.95, 0.45, 0.65)
PLUGC = (0.94, 0.94, 0.96)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


def plug(ctx, x, y, s, big=True, light=1.0, rot=0.0):
    """Clavija vista de frente. big = con la caja de seguridad (botones TEST/RESET y luz)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for px in (-40, 40):
        rrect(ctx, px - 12, -230 if big else -140, 24, 90, 6); fill_ink(ctx, (0.85, 0.75, 0.40), 3)
    if big:
        rrect(ctx, -150, -150, 300, 300, 40); fill_ink(ctx, PLUGC, 6)
        rrect(ctx, -110, -110, 100, 60, 14); fill_ink(ctx, (0.95, 0.35, 0.30), 4)
        text(ctx, "TEST", -60, -78, 30, WHITE, shadow=False)
        rrect(ctx, 10, -110, 100, 60, 14); fill_ink(ctx, (0.30, 0.40, 0.55), 4)
        text(ctx, "RESET", 60, -78, 28, WHITE, shadow=False)
        circle(ctx, 0, 40, 30); fill_ink(ctx, mix((0.3, 0.3, 0.3), (0.3, 1.0, 0.4), light), 4)
        if light > 0.5:
            circle(ctx, 0, 40, 55); fill(ctx, (0.3, 1.0, 0.4), 0.25)
        rrect(ctx, -30, 150, 60, 80, 10); fill_ink(ctx, PLUGC, 4)
    else:
        rrect(ctx, -70, -60, 140, 110, 24); fill_ink(ctx, PLUGC, 5)
        rrect(ctx, -22, 50, 44, 60, 8); fill_ink(ctx, PLUGC, 4)
    ctx.restore()


def dryer(ctx, x, y, s, rot=0.0, blow=0.0, T=0.0):
    """Secador de pelo de lado: (x, y) = centro del cuerpo."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -40, 30, 80, 210, 30); fill_ink(ctx, mix(DRY, INKC, 0.1), 5)
    circle(ctx, -90, 0, 110); fill_ink(ctx, DRY, 6)
    circle(ctx, -90, 0, 70); fill_ink(ctx, mix(DRY, WHITE, 0.3), 4)
    rrect(ctx, -10, -60, 190, 120, 30); fill_ink(ctx, DRY, 6)
    rrect(ctx, 160, -70, 40, 140, 14); fill_ink(ctx, mix(DRY, INKC, 0.25), 4)
    if blow > 0:
        for j in range(4):
            q = (T * 2.5 + j / 4) % 1.0
            ctx.move_to(220 + 260 * q, -40 + 25 * j); ctx.line_to(280 + 260 * q, -40 + 25 * j); stroke(ctx, WHITE, 8, blow * (1 - q))
    ctx.restore()


def tub(ctx, x, y, s, T, water=0.8, spark=0.0, over=0.0):
    """Bañera de lado; (x, y) = suelo bajo el centro. spark = chispas en el agua."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); rrect(ctx, -380, -330, 760, 330, 70); ctx.clip()
    wl = -330 + 300 * (1 - water)
    ctx.rectangle(-400, wl, 800, 400); fill(ctx, WATER)
    for k in range(5):
        ctx.move_to(-360 + 160 * k, wl + 6 * math.sin(T * 3 + k)); ctx.line_to(-280 + 160 * k, wl + 6 * math.sin(T * 3 + k + 1))
        stroke(ctx, WHITE, 5, 0.6)
    ctx.restore()
    rrect(ctx, -380, -330, 760, 330, 70); stroke(ctx, INKC, 6)
    ctx.move_to(-380, -260); ctx.line_to(-380, -40); stroke(ctx, WHITE, 40)
    rrect(ctx, -400, -350, 800, 50, 25); fill_ink(ctx, WHITE, 5)
    for fx in (-300, 300):
        rrect(ctx, fx - 30, -10, 60, 30, 10); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
    if spark > 0:
        for k in range(7):
            a = T * 9 + k
            sx, sy = -250 + 80 * k, wl - 10
            ctx.move_to(sx, sy); ctx.line_to(sx + 25, sy - 40 - 20 * math.sin(a)); ctx.line_to(sx - 10, sy - 60)
            ctx.line_to(sx + 20, sy - 100 - 20 * math.cos(a)); stroke(ctx, (1.0, 0.95, 0.2), 9, spark * (0.5 + 0.5 * math.sin(a * 2)))
    ctx.restore()


def glue_gun(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -40, -30, 200, 70, 24); fill_ink(ctx, (0.95, 0.55, 0.20), 4)
    rrect(ctx, 80, 30, 50, 120, 16); fill_ink(ctx, (0.95, 0.55, 0.20), 4)
    ctx.move_to(-40, -10); ctx.line_to(-110, 5); ctx.line_to(-40, 20); ctx.close_path(); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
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
    """El chico pega una caja enorme en la clavija de un secador (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    ctx.move_to(450, 1050); ctx.curve_to(450, 1250, 250, 1250, 180, 1300); stroke(ctx, INKC, 14)
    plug(ctx, 450, 820, 1.35, big=True, light=0.0)
    ph = math.sin(T * 8)
    gx, gy = 450 + 230 + 20 * ph, 760
    glue_gun(ctx, gx + 80, gy, 1.1, rot=-0.25)
    for j in range(3):
        q = (T * 2.0 + j / 3) % 1.0
        circle(ctx, gx - 30, gy + 30 + 180 * q, 9); fill(ctx, (1.0, 1.0, 0.9), 1 - q)
    worker(ctx, 900, 1100, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8 + 0.2 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy put a big ugly box on every hair dryer plug on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con caja, la corriente se corta ✓ / clavija pequeña, el agua da calambre ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        tub(ctx, 270, 1200, 0.62, T, water=0.8)
        dryer(ctx, 250, 1000, 0.5, rot=0.4)
        plug(ctx, 270, 620, 0.75, big=True, light=0.0)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        tub(ctx, 810, 1200, 0.62, T, water=0.8, spark=1.0)
        dryer(ctx, 790, 1000, 0.5, rot=0.4)
        plug(ctx, 810, 640, 0.95, big=False)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 430, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 430, 1.2, pop(lt, 2.00), ok=False)
        label(ctx, "POWER OFF", 270, 1280, pop(lt, 1.80), rgb=OKG, size=50)
        label(ctx, "STILL ON", 810, 1280, pop(lt, 2.00), rgb=RED, size=50)
    gancho(ctx, ["WHY THE", ("GIANT PLUG?", WHITE)], T, t_fin=2.8, size=96)


# 4.36 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S DRYERS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL DRYERS")
    ctx.restore()
    label(ctx, "BEST HAIR DRYER", W / 2, 300, pop(lt, 4.82 - 4.36), rgb=YELLOW, size=56)


# 5.76 "His boss sees the box. Kid, it won't even fit the outlet."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    plug(ctx, 650, 820, 0.9, big=True, light=0.0)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.58 else "normal", look=1)
    if T > 6.58:
        thumb_circle(ctx, 650, 820, 190, 190)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT WON'T EVEN FIT!", W / 2, 330, pop(lt, 7.21 - 5.76), size=50)


# 8.97 "But the kid keeps gluing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        plug(ctx, 330, 560 + k * 290, 0.55 if T > 9.3 + 0.3 * k else 0.8, big=T > 9.3 + 0.3 * k, light=0.0)
    worker(ctx, 860, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.37 "The other company makes a tiny, perfect plug. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    plug(ctx, 440, 820, 1.3, big=False)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 640, 620, 90 + 30 * tw, 1.0)
    worker(ctx, 900, 980, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.81:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1230, 100, pop(lt, 12.81 - 10.37 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL DRYERS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "TINY & PERFECT", W / 2, 420, pop(lt, 11.76 - 10.37), rgb=YELLOW, size=52)


# 14.08 "Then people use them in the bathroom."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    rrect(ctx, 120, 1000, 520, 60, 16); fill_ink(ctx, WHITE, 5)
    worker(ctx, 420, 760, 0.9, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="feliz")
    dryer(ctx, 640, 640, 0.6, rot=3.14, blow=1.0, T=T)
    ctx.restore()
    label(ctx, "BATHROOM", W / 2, 330, pop(lt, 15.08 - 14.08), rgb=YELLOW, size=58)


# 15.55 "Day one, a dryer slips off the sink. Week one, one falls into a full bathtub.
#        By month one, a guy reaches in, and the water is buzzing."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.61 else (1 if T < 20.03 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    if stage == 0:
        rrect(ctx, 120, 900, 560, 60, 16); fill_ink(ctx, WHITE, 5)
        q = clamp((T - 16.67) / 0.5)
        dryer(ctx, 520 + 120 * q, 860 + 420 * q * q, 0.6, rot=0.2 + 2.0 * q)
    elif stage == 1:
        tub(ctx, W / 2, 1300, 1.1, T, water=0.85)
        q = clamp((T - 18.2) / 0.4)
        dryer(ctx, W / 2 + 80, 500 + 500 * q * q, 0.55, rot=1.0 + q)
        if q >= 1:
            for k in range(8):
                a = k * math.pi / 7 + math.pi
                d = 160 * clamp((T - 18.6) / 0.4)
                circle(ctx, W / 2 + 80 + d * math.cos(a), 960 + d * math.sin(a), 18); fill(ctx, WATER, 0.8)
    else:
        sp = clamp((T - 22.68) / 0.3)
        tub(ctx, W / 2, 1300, 1.1, T, water=0.85, spark=sp)
        worker(ctx, 880, 620, 0.8, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock" if sp > 0 else "normal", look=-1)
        hx = 780 - 100 * clamp((T - 21.19) / 0.6)
        ellipse(ctx, hx, 900, 60, 40); fill_ink(ctx, (0.98, 0.84, 0.70), 4)
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S DRYERS", step, col=RED)
    if stage == 0 and T > 16.67:
        label(ctx, "SLIPS OFF", W / 2, 1290, pop(lt, 16.67 - 15.55), rgb=RED, size=58)
    if stage == 1 and T > 19.53:
        label(ctx, "IN THE TUB", W / 2, 1290, pop(lt, 19.53 - 15.55), rgb=RED, size=58)
    if stage == 2 and T > 22.68:
        label(ctx, "BUZZING!", W / 2, 1290, pop(lt, 22.68 - 15.55), rgb=RED, size=62)


# 23.04 "His boss checks the kid's dryers. One falls in the tub. Click. The power is already off."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    tub(ctx, 560, 1300, 1.0, T, water=0.85)
    q = clamp((T - 24.9) / 0.4)
    dryer(ctx, 620, 500 + 470 * q * q, 0.5, rot=1.0 + q)
    off = T > 25.82
    plug(ctx, 200, 640, 0.6, big=True, light=0.0 if off else 1.0)
    if off:
        thumb_circle(ctx, 200, 640, 120, 120)
    worker(ctx, 930, 560, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if off else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S DRYERS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if off:
        stamp(ctx, "CLICK!", W / 2 + 80, 820, (T - 25.82) / 0.2, col=YELLOW, size=110)
    if T > 26.45:
        label(ctx, "POWER OFF", W / 2, 1290, pop(lt, 26.45 - 23.04), rgb=OKG, size=60)


# 27.63 "You see, the box checks the electricity going out and coming back. If some leaks into the water,
#        it cuts the power in milliseconds."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    plug(ctx, 220, 900, 0.8, big=True, light=0.0 if T > 32.44 else 1.0)
    dryer(ctx, 860, 900, 0.55)
    cut = T > 32.44
    for k, (yy, d) in enumerate(((820, 1), (980, -1))):
        ctx.move_to(340, yy); ctx.line_to(760, yy); stroke(ctx, (0.85, 0.75, 0.40), 12)
        if not cut and T > (29.66 if k == 0 else 30.36):
            for j in range(4):
                q = (T * 0.9 + j / 4) % 1.0
                xx = 340 + 420 * (q if d > 0 else 1 - q)
                circle(ctx, xx, yy, 14); fill(ctx, YELLOW)
    leak = T > 31.29
    if leak and not cut:
        for j in range(3):
            q = (T * 1.2 + j / 3) % 1.0
            circle(ctx, 600, 980 + 220 * q, 14); fill(ctx, YELLOW, 1 - q)
        ctx.rectangle(420, 1150, 360, 100); fill(ctx, WATER, 0.7)
    if cut:
        rrect(ctx, 330, 800, 30, 200, 8); fill(ctx, RED)
    ctx.restore()
    if T < 31.02:
        label(ctx, "OUT = BACK?", W / 2, 330, pop(lt, 28.35 - 27.63), rgb=YELLOW, size=58)
        if T > 29.66:
            label(ctx, "OUT", 550, 760, pop(lt, 29.66 - 27.63), rgb=YELLOW, size=46)
        if T > 30.36:
            label(ctx, "BACK", 550, 1060, pop(lt, 30.36 - 27.63), rgb=YELLOW, size=46)
    elif not cut:
        label(ctx, "SOME IS MISSING!", W / 2, 330, pop(lt, 31.02 - 27.63), rgb=RED, size=56)
    else:
        label(ctx, "POWER CUT", W / 2, 330, pop(lt, 32.44 - 27.63), rgb=OKG, size=58)
        if T > 33.78:
            label(ctx, "IN MILLISECONDS", W / 2, 1290, pop(lt, 33.78 - 27.63), rgb=YELLOW, size=56)


# 34.19 "Like a lifeguard who never blinks."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-300, 1100, W + 600, 900); fill(ctx, WATER)
    rrect(ctx, 380, 1000, 320, 40, 10); fill_ink(ctx, WHITE, 4)
    for lx in (420, 660):
        ctx.move_to(lx, 1040); ctx.line_to(lx, 1300); stroke(ctx, WHITE, 16)
    worker(ctx, 540, 640, 1.0, T, col=(0.95, 0.30, 0.25), k=6, mood="normal", hat=(0.95, 0.30, 0.25), hat_kind="cap")
    ctx.restore()
    label(ctx, "LIFEGUARD", W / 2, 330, pop(lt, 34.39 - 34.19), rgb=YELLOW, size=58)
    if T > 35.17:
        label(ctx, "NEVER BLINKS", W / 2, 1290, pop(lt, 35.17 - 34.19), rgb=OKG, size=58)


# 35.79 "In other words, the box wasn't ugly. It was a bodyguard."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    plug(ctx, W / 2, 900, 1.2, big=True, light=1.0)
    ctx.restore()
    if T < 37.77:
        stamp(ctx, "UGLY?", W / 2, 330, (T - 37.38) / 0.25, col=RED, size=130)
    else:
        stamp(ctx, "A BODYGUARD", W / 2, 330, (T - 38.37) / 0.25, col=OKG, size=100)


# 38.87 "That's why your hair dryer has a giant plug."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    dryer(ctx, 360, 760, 0.9)
    ctx.move_to(360, 960); ctx.curve_to(400, 1250, 700, 1250, 720, 1080); stroke(ctx, INKC, 14)
    plug(ctx, 720, 900, 0.85, big=True, light=1.0)
    if T > 40.31:
        thumb_circle(ctx, 720, 900, 170, 170)
    ctx.restore()
    label(ctx, "YOUR HAIR DRYER", W / 2, 300, pop(lt, 39.32 - 38.87), rgb=YELLOW, size=56)


# 41.48 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (4.36, e2), (5.76, e3), (8.97, e4), (10.37, e5), (14.08, e6), (15.55, e7), (23.04, e8),
           (27.63, e9), (34.19, e10), (35.79, e11), (38.87, e12), (41.48, e13)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.5, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (4.32, "whoosh"), (4.82, "pop"), (5.72, "whoosh"), (6.58, "tick"), (7.21, "drum"), (8.93, "whoosh"),
       (9.3, "squish"), (9.6, "squish"), (9.9, "squish"), (10.33, "whoosh"), (11.76, "pop"), (12.81, "pop"),
       (14.04, "whoosh"), (15.08, "bell"), (15.51, "whoosh"), (16.67, "thud"), (17.61, "tick"), (18.6, "squish"),
       (20.03, "tick"), (22.68, "crack"), (23.0, "whoosh"), (24.9, "squish"), (25.82, "tick"), (26.45, "ding"),
       (27.59, "whoosh"), (31.29, "tick"), (32.44, "thud"), (34.15, "whoosh"), (35.17, "pop"), (37.38, "thud"),
       (38.37, "thud"), (38.83, "whoosh"), (40.31, "pop"), (41.44, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    plug(ctx, W / 2, 1050, 1.6, big=True, light=1.0)
    thumb_circle(ctx, W / 2, 1050, 300, 300)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("GIANT PLUG?", WHITE)], y=260, size=150)
