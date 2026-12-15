"""v94 (EN) formato «historia»: por qué la manilla del baño tiene un agujerito por fuera.
Las cerraduras de privacidad (baño/dormitorio) llevan un agujero o ranura de emergencia en la cara exterior: con un clip,
una llave fina o una moneda se desbloquean desde fuera, por si alguien (un niño, una persona que se desmaya) queda
dentro. Fuentes: House Digest «Here's What That Little Hole In A Doorknob Is For», Allegion «Bath/Bedroom privacy lock»,
Hunker «How To Unlock A Locked Bathroom Door»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.89, 35.52)   # "You see" -> "...built into the door."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
WALL = (0.93, 0.90, 0.84)
WOOD = (0.78, 0.58, 0.38)
CHROME = (0.82, 0.85, 0.90)


def hall_bg(ctx, wall=WALL, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    ctx.rectangle(-300, floor_y - 30, W + 600, 30); fill(ctx, mix(wall, INKC, 0.2))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.70, 0.55, 0.40), 5)


def handle(ctx, x, y, s, hole=True, clip=0.0, turn=0.0):
    """Manilla con roseta vista de frente (cara de fuera). hole = agujero de emergencia; clip 0..1 = clip entrando."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    circle(ctx, 0, 0, 150); fill_ink(ctx, CHROME, 6)
    circle(ctx, 0, 0, 115); stroke(ctx, mix(CHROME, INKC, 0.2), 4)
    if hole:
        circle(ctx, 0, 80, 16); fill_ink(ctx, (0.06, 0.06, 0.08), 3)
    ctx.save(); ctx.rotate(0.35 * turn)
    circle(ctx, 0, 0, 60); fill_ink(ctx, mix(CHROME, WHITE, 0.3), 5)
    rrect(ctx, -20, -38, 400, 76, 38); fill_ink(ctx, mix(CHROME, WHITE, 0.3), 6)
    ctx.move_to(40, -20); ctx.line_to(330, -20); stroke(ctx, WHITE, 10, 0.6)
    ctx.restore()
    if clip > 0:
        L = 260 * (1 - 0.35 * clip)
        ctx.move_to(0, 80); ctx.line_to(0, 80 + L); ctx.line_to(60, 80 + L); ctx.line_to(60, 80 + L - 120)
        stroke(ctx, INKC, 14)
        ctx.move_to(0, 80); ctx.line_to(0, 80 + L); ctx.line_to(60, 80 + L); ctx.line_to(60, 80 + L - 120)
        stroke(ctx, (0.75, 0.78, 0.82), 8)
    ctx.restore()


def door(ctx, x, y, s, hole=True, openf=0.0, locked=False, clip=0.0):
    """Puerta de baño; (x, y) = suelo bajo el centro. openf 0..1 = abierta (se estrecha)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -230, -960, 460, 960, 6); fill_ink(ctx, (0.25, 0.20, 0.18), 6)
    w = 440 * (1 - 0.8 * openf)
    rrect(ctx, -220, -950, w, 950, 6); fill_ink(ctx, mix(WOOD, INKC, 0.15 * openf), 5)
    if openf < 0.3:
        for yy in (-850, -450):
            rrect(ctx, -170, yy, 340, 330, 10); stroke(ctx, mix(WOOD, INKC, 0.25), 5)
        rrect(ctx, -70, -900, 140, 50, 10); fill_ink(ctx, WHITE, 3)
        text(ctx, "WC", 0, -876, 34, INKC, shadow=False)
        handle(ctx, 140, -470, 0.35, hole=hole, clip=clip)
        if locked:
            circle(ctx, 150, -380, 18); fill_ink(ctx, RED, 3)
    ctx.restore()


def drill(ctx, x, y, s, T):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, 0, -40, 220, 80, 24); fill_ink(ctx, (0.95, 0.75, 0.15), 5)
    rrect(ctx, 120, 30, 70, 150, 20); fill_ink(ctx, (0.95, 0.75, 0.15), 5)
    ctx.move_to(0, 0); ctx.line_to(-100, 0); stroke(ctx, (0.6, 0.62, 0.66), 16)
    for k in range(4):
        xx = -90 + 22 * k + 10 * math.sin(T * 20)
        ctx.move_to(xx, -8); ctx.line_to(xx + 10, 8); stroke(ctx, INKC, 3)
    ctx.restore()


def lying(ctx, x, y, s, T, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-math.pi / 2)
    worker(ctx, 0, 0, s, T, col=col, k=6, hat_kind="none", mood="dormido" if False else "triste")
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
    """El chico taladra un agujero en la roseta de una manilla gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    hall_bg(ctx)
    rrect(ctx, -100, 300, 900, 1050, 10); fill_ink(ctx, WOOD, 6)
    handle(ctx, 360, 800, 1.5, hole=True)
    hx, hy = 360, 800 + 1.5 * 80
    drill(ctx, hx + 110, hy + 40 * math.sin(T * 0), 1.0, T)
    for k in range(6):
        q = (T * 2 + k / 6) % 1.0
        circle(ctx, hx + 20 * math.cos(k * 2.1) * (1 + 3 * q), hy + 80 * q * q, 7); fill(ctx, (0.95, 0.85, 0.6), 1 - q)
    worker(ctx, 930, 1050, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8 + 0.2 * math.sin(T * 8), hat_kind="none")
    ctx.restore()


# 0.00 "This guy drilled a hole in the outside of every bathroom door handle on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con agujero, se abre desde fuera ✓ / sin agujero, cerrada ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        hall_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        door(ctx, 270, 1340, 0.85, hole=True, openf=clamp((T - 2.0) / 0.6))
        worker(ctx, 400, 1000, 0.6, T, col=OKG, k=2, hat_kind="none", mood="feliz", look=-1)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        door(ctx, 810, 1340, 0.85, hole=False, locked=True)
        worker(ctx, 960, 1000, 0.6, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="shock", look=-1)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 330 + 80, 1.1, pop(lt, 1.80), ok=True)
        check(ctx, 810, 330 + 80, 1.1, pop(lt, 2.00), ok=False)
        label(ctx, "OPENS FROM OUTSIDE", 270, 1290, pop(lt, 1.80), rgb=OKG, size=38)
        label(ctx, "STUCK SHUT", 810, 1290, pop(lt, 2.00), rgb=RED, size=46)
    gancho(ctx, ["WHY THE TINY HOLE", ("IN YOUR DOOR?", WHITE)], T, t_fin=2.8, size=84)


# 4.44 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S LOCKS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL LOCKS")
    ctx.restore()
    label(ctx, "BEST BATHROOM LOCK", W / 2, 300, pop(lt, 5.09 - 4.44), rgb=YELLOW, size=54)


# 6.02 "His boss sees the hole. Kid, now anybody can get in."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    hall_bg(ctx)
    door(ctx, 640, 1340, 1.0, hole=True)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.90 else "normal", look=1)
    if T > 6.90:
        thumb_circle(ctx, 640 + 140, 1340 - 470 + 0.35 * 80, 50, 50)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOW ANYBODY CAN GET IN!", W / 2, 330, pop(lt, 7.37 - 6.02), size=44)


# 9.19 "But the kid keeps drilling."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    hall_bg(ctx)
    for k in range(3):
        handle(ctx, 280, 560 + k * 300, 0.6, hole=T > 9.5 + 0.3 * k)
    worker(ctx, 880, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.75 "The other company makes perfect locks with no way in from outside. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    hall_bg(ctx, wall=(0.95, 0.86, 0.86))
    handle(ctx, 360, 800, 1.0, hole=False)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 760, 600, 90 + 30 * tw, 1.0)
    icon(ctx, "🔒", 360, 1080, 120, pop(lt, 12.36 - 10.75))
    worker(ctx, 930, 980, 0.65, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 14.18:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 14.18 - 10.75 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL LOCKS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "NO WAY IN", W / 2, 420, pop(lt, 12.85 - 10.75), rgb=YELLOW, size=54)


# 15.15 "Then the families move in."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.75, 0.45))
    house2(ctx, W / 2, 1250, 1.8, col=(0.95, 0.82, 0.55))
    for k in range(3):
        x = -100 + 260 * clamp((T - 15.2) / 1.0) + k * 150
        worker(ctx, x, 1000 + (k % 2) * 30, 0.5 + 0.1 * (k == 0), T, col=((0.45, 0.70, 0.45), (0.80, 0.55, 0.85), (0.95, 0.65, 0.30))[k],
               k=k, mood="feliz", hat_kind="none")
    ctx.restore()
    label(ctx, "MOVE-IN DAY", W / 2, 330, pop(lt, 15.72 - 15.15), rgb=YELLOW, size=58)


def split_room(ctx):
    """Corte: baño (izquierda) | pasillo (derecha) con la puerta en medio."""
    ctx.rectangle(-300, -300, 860, 2400); fill(ctx, (0.72, 0.86, 0.92))
    ctx.rectangle(560, -300, 900, 2400); fill(ctx, WALL)
    ctx.rectangle(-300, 1340, W + 600, 1200); fill_ink(ctx, (0.70, 0.55, 0.40), 5)
    rrect(ctx, 480, 380, 80, 960, 4); fill_ink(ctx, WOOD, 5)
    circle(ctx, 600, 860, 20); fill_ink(ctx, CHROME, 3)


# 16.53 "Day one, a toddler gets locked in. Week one, a guy climbs out the window.
#        By month one, a grandma faints inside, and nobody can open the door."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 18.31 else (1 if T < 20.31 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    if stage == 0:
        split_room(ctx)
        worker(ctx, 250, 1100, 0.55, T, col=(0.95, 0.65, 0.30), k=3, hat_kind="none", mood="triste")
        icon(ctx, "😭", 250, 920, 110, pop(lt, 17.64 - 16.53))
        worker(ctx, 800, 1000, 0.8, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="shock", look=-1)
    elif stage == 1:
        ctx.rectangle(-300, -300, W + 600, 2400); fill(ctx, (0.72, 0.86, 0.92))
        rrect(ctx, 260, 420, 560, 520, 10); fill_ink(ctx, (0.55, 0.75, 0.95), 6)
        q = clamp((T - 19.27) / 0.8)
        worker(ctx, 420 + 250 * q, 700 - 80 * q, 0.75, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock", arm=1.0)
        ctx.rectangle(-300, 1340, W + 600, 1200); fill_ink(ctx, (0.85, 0.85, 0.90), 5)
    else:
        split_room(ctx)
        f = clamp((T - 21.83) / 0.4)
        if f < 1:
            worker(ctx, 250, 1040, 0.7, T, col=(0.70, 0.70, 0.75), k=6, hat_kind="none", mood="triste")
        else:
            lying(ctx, 120, 1180, 0.7, T, (0.70, 0.70, 0.75))
        pull = math.sin(T * 14) * 10 if T > 22.89 else 0
        worker(ctx, 780 + pull, 1000, 0.8, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock", look=-1, arm=1.0)
        if T > 22.89:
            icon(ctx, "🔒", 640, 760, 90, 1.0)
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S LOCKS", step, col=RED)
    if stage == 0 and T > 17.87:
        label(ctx, "LOCKED IN", W / 2, 1290, pop(lt, 17.87 - 16.53), rgb=RED, size=58)
    if stage == 1 and T > 19.27:
        label(ctx, "OUT THE WINDOW", W / 2, 1290, pop(lt, 19.27 - 16.53), rgb=RED, size=56)
    if stage == 2 and T > 22.89:
        label(ctx, "CAN'T GET IN!", W / 2, 1290, pop(lt, 22.89 - 16.53), rgb=RED, size=62)


# 24.04 "His boss checks the kid's doors. A paper clip. A push. Click. Open."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    hall_bg(ctx)
    if T < 27.45:
        rrect(ctx, -100, 300, 900, 1050, 10); fill_ink(ctx, WOOD, 6)
        clip = clamp((T - 26.03) / 0.3) * (0.5 + 0.5 * clamp((T - 26.69) / 0.3))
        handle(ctx, 360, 760, 1.4, hole=True, clip=clip)
        worker(ctx, 930, 560, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", look=-1)
    else:
        door(ctx, 450, 1340, 1.0, hole=True, openf=clamp((T - 27.45) / 0.4))
        worker(ctx, 830, 1000, 0.8, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="feliz", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S DOORS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 26.03 and T < 27.45:
        label(ctx, "PAPER CLIP", W / 2, 1290, pop(lt, 26.03 - 24.04), rgb=YELLOW, size=58)
    if T > 27.45:
        stamp(ctx, "CLICK!", W / 2, 470, (T - 27.45) / 0.2, col=YELLOW, size=120)
        label(ctx, "OPEN", W / 2, 1290, pop(lt, 27.50 - 24.04), rgb=OKG, size=62)


# 27.89 "You see, a bathroom lock only has to stop people walking in by mistake. It should never stop someone
#        from saving you."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    hall_bg(ctx)
    if T < 31.57:
        door(ctx, 420, 1340, 1.0, hole=True, locked=True)
        q = clamp((T - 30.0) / 0.6)
        worker(ctx, 900 - 180 * q, 1000, 0.8, T, col=(0.95, 0.65, 0.30), k=3, hat_kind="none", mood="shock" if q >= 1 else "normal", look=-1)
        if q >= 1:
            icon(ctx, "✋", 650, 760, 110, 1.0)
    else:
        door(ctx, 420, 1340, 1.0, hole=True, openf=clamp((T - 32.56) / 0.5), clip=1.0 if T < 32.56 else 0.0)
        worker(ctx, 800, 1000, 0.8, T, col=(0.95, 0.30, 0.30), k=2, hat_kind="cap", hat=(0.95, 0.30, 0.30), mood="normal", look=-1)
        icon(ctx, "🚑", 860, 620, 110, pop(lt, 33.09 - 27.89))
    ctx.restore()
    if T < 31.57:
        label(ctx, "STOPS: WALKING IN", W / 2, 330, pop(lt, 29.75 - 27.89), rgb=YELLOW, size=52)
    else:
        label(ctx, "NEVER STOPS: HELP", W / 2, 330, pop(lt, 31.95 - 27.89), rgb=OKG, size=52)


# 33.59 "Like a spare key that's built into the door."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    hall_bg(ctx)
    door(ctx, 480, 1340, 1.0, hole=True)
    q = clamp((T - 34.73) / 0.6)
    icon(ctx, "🔑", 200 + (620 - 200) * q, 1250 - (1250 - 900) * q, 120 - 40 * q, 1.0)
    rrect(ctx, 90, 1300, 240, 40, 10); fill_ink(ctx, (0.55, 0.40, 0.30), 4)
    ctx.restore()
    label(ctx, "SPARE KEY", W / 2, 330, pop(lt, 33.89 - 33.59), rgb=YELLOW, size=58)


# 35.52 "In other words, the hole wasn't a weakness. It was a rescue door."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    hall_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    rrect(ctx, -100, 300, 900, 1050, 10); fill_ink(ctx, WOOD, 6)
    handle(ctx, 360, 800, 1.4, hole=True, clip=1.0 if T > 38.54 else 0.0)
    ctx.restore()
    if T < 37.98:
        stamp(ctx, "A WEAKNESS?", W / 2, 330, (T - 37.44) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A RESCUE DOOR", W / 2, 330, (T - 38.54) / 0.25, col=OKG, size=100)


# 39.19 "That's why your bathroom handle has a tiny hole."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    hall_bg(ctx, wall=(0.92, 0.94, 0.96))
    rrect(ctx, -100, 300, 900, 1050, 10); fill_ink(ctx, WOOD, 6)
    handle(ctx, 360, 800, 1.3, hole=True)
    if T > 40.89:
        thumb_circle(ctx, 360, 800 + 1.3 * 80, 70, 70)
    ctx.restore()
    label(ctx, "YOUR BATHROOM DOOR", W / 2, 300, pop(lt, 39.61 - 39.19), rgb=YELLOW, size=54)


# 41.82 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (4.44, e2), (6.02, e3), (9.19, e4), (10.75, e5), (15.15, e6), (16.53, e7), (24.04, e8),
           (27.89, e9), (33.59, e10), (35.52, e11), (39.19, e12), (41.82, e13)]

SFX = [(0.2, "squish"), (0.8, "squish"), (1.4, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (4.40, "whoosh"), (5.09, "pop"), (5.98, "whoosh"), (6.90, "tick"), (7.37, "drum"), (9.15, "whoosh"),
       (9.5, "squish"), (9.8, "squish"), (10.1, "squish"), (10.71, "whoosh"), (12.36, "tick"), (14.18, "pop"),
       (15.11, "whoosh"), (15.72, "bell"), (16.49, "whoosh"), (17.87, "thud"), (18.31, "tick"), (19.27, "thud"),
       (20.31, "tick"), (22.89, "drum"), (24.00, "whoosh"), (26.03, "tick"), (27.45, "ding"), (27.85, "whoosh"),
       (30.6, "thud"), (32.56, "pop"), (33.55, "whoosh"), (35.33, "pop"), (37.44, "thud"), (38.54, "thud"),
       (39.15, "whoosh"), (40.89, "pop"), (41.78, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    hall_bg(ctx, floor_y=1600)
    rrect(ctx, -100, 400, 1300, 1200, 10); fill_ink(ctx, WOOD, 6)
    handle(ctx, 380, 1000, 1.6, hole=True)
    thumb_circle(ctx, 380, 1000 + 1.6 * 80, 90, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE TINY", ("HOLE?", WHITE)], y=260, size=160)
