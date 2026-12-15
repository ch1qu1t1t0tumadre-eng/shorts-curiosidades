"""v93 (EN) formato «historia»: por qué el mando termostático de la ducha tiene un botón que lo para a media vuelta.
Tope de seguridad anti-quemaduras: el agua del calentador puede salir mucho más caliente de lo que aguanta la piel;
el botón/tope limita el giro a una temperatura segura (~38 °C / 100 °F) y hay que pulsarlo a propósito para pasar.
Fuentes: Kohler (anti-scald shower valves), Hunker «Adjusting An Anti-Scald Shower Valve», BEAMA FAQ TMVs."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(28.33, 37.05)   # "You see" -> "...seatbelt for your skin."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILE = (0.72, 0.86, 0.92)
CHROME = (0.82, 0.85, 0.90)
WATER = (0.55, 0.80, 1.0)
HOT = (1.0, 0.45, 0.30)

A0, A1 = math.radians(150), math.radians(390)   # arco de la escala (de frío a muy caliente)
STOP = 0.45   # fracción del arco donde está el tope (≈100 °F)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


def knob(ctx, x, y, s, f=0.3, button=True, pressed=0.0, labels=True):
    """Mando termostático de frente. f 0..1 = posición del giro sobre la escala. button = tope rojo en STOP."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    circle(ctx, 0, 0, 300); fill_ink(ctx, mix(CHROME, INKC, 0.1), 6)
    n = 40
    for i in range(n):   # escala de color azul -> rojo
        a = A0 + (A1 - A0) * i / n
        b = A0 + (A1 - A0) * (i + 1) / n
        ctx.arc(0, 0, 255, a, b); stroke(ctx, mix((0.30, 0.60, 1.0), (1.0, 0.25, 0.20), i / n), 34)
    if labels:
        for frac, t in ((0.05, "60°F"), (STOP, "100°F"), (0.95, "140°F")):
            a = A0 + (A1 - A0) * frac
            text(ctx, t, 330 * math.cos(a), 330 * math.sin(a) - 10, 40, INKC, shadow=False)
    if button:
        a = A0 + (A1 - A0) * STOP
        circle(ctx, 200 * math.cos(a), 200 * math.sin(a), 30 - 6 * pressed); fill_ink(ctx, RED, 4)
    circle(ctx, 0, 0, 180); fill_ink(ctx, CHROME, 6)
    a = A0 + (A1 - A0) * f
    ctx.save(); ctx.rotate(a)
    rrect(ctx, -30, -40, 200, 80, 30); fill_ink(ctx, mix(CHROME, WHITE, 0.4), 5)
    ctx.restore()
    ellipse(ctx, -60, -80, 60, 20); fill(ctx, WHITE, 0.5)
    ctx.restore()


def shower_head(ctx, x, y, s, T, hot=0.0, on=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(200, -80); ctx.line_to(40, -20); stroke(ctx, CHROME, 30)
    ellipse(ctx, 0, 0, 110, 40); fill_ink(ctx, CHROME, 5)
    if on > 0:
        col = mix(WATER, HOT, hot)
        for j in range(10):
            q = (T * 2.4 + j / 10) % 1.0
            xx = -80 + 18 * j
            ctx.move_to(xx * (1 + 0.4 * q), 30 + 560 * q); ctx.line_to(xx * (1 + 0.4 * (q + 0.05)), 30 + 560 * (q + 0.08))
            stroke(ctx, col, 14)
        if hot > 0.5:
            for k in range(8):
                q = (T * 0.5 + k / 8) % 1.0
                circle(ctx, -150 + 40 * k, 500 - 500 * q, 70); fill(ctx, WHITE, 0.45 * (1 - q))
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


def hammer(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -12, -10, 24, 220, 10); fill_ink(ctx, (0.62, 0.40, 0.22), 4)
    rrect(ctx, -60, -50, 120, 50, 10); fill_ink(ctx, (0.30, 0.32, 0.36), 4)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico clava a martillazos un botón rojo en un mando gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    knob(ctx, 450, 900, 1.0, f=0.25, button=True, pressed=0.5 + 0.5 * math.sin(T * 10))
    a = A0 + (A1 - A0) * STOP
    bx, by = 450 + 1.0 * 200 * math.cos(a), 900 + 1.0 * 200 * math.sin(a)
    ph = abs(math.sin(T * 5))
    hammer(ctx, bx + 40, by - 40, 1.0, -0.6 - 0.8 * ph)
    if ph < 0.25:
        for k in range(6):
            ang = k * math.pi / 3
            ctx.move_to(bx + 50 * math.cos(ang), by + 50 * math.sin(ang)); ctx.line_to(bx + 95 * math.cos(ang), by + 95 * math.sin(ang))
            stroke(ctx, WHITE, 7, 1 - ph * 4)
    worker(ctx, 940, 1050, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6 + 0.4 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy put a little button on every shower knob on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con tope el agua sale templada ✓ / sin tope sale hirviendo ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        shower_head(ctx, 300, 470, 1.0, T, hot=0.0)
        worker(ctx, 280, 830, 0.7, T, col=(0.70, 0.70, 0.75), k=6, hat_kind="none", mood="feliz")
        knob(ctx, 270, 1180, 0.35, f=STOP, button=True, labels=False)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        shower_head(ctx, 840, 470, 1.0, T, hot=1.0)
        worker(ctx, 820, 830, 0.7, T, col=(0.70, 0.70, 0.75), k=6, hat_kind="none", mood="shock")
        knob(ctx, 810, 1180, 0.35, f=0.95, button=False, labels=False)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 140, 560, 1.0, pop(lt, 1.80), ok=True)
        check(ctx, 680, 560, 1.0, pop(lt, 2.00), ok=False)
        label(ctx, "STOPS AT WARM", 270, 1290, pop(lt, 1.80), rgb=OKG, size=46)
        label(ctx, "BOILING", 810, 1290, pop(lt, 2.00), rgb=RED, size=52)
    gancho(ctx, ["WHY THE BUTTON", ("ON YOUR SHOWER?", WHITE)], T, t_fin=2.8, size=86)


# 3.69 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S SHOWERS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL SHOWERS")
    ctx.restore()
    label(ctx, "BEST SHOWER KNOB", W / 2, 300, pop(lt, 4.13 - 3.69), rgb=YELLOW, size=56)


# 5.29 "His boss sees the button. Kid, it won't turn."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    f = STOP if T > 6.9 else 0.25 + (STOP - 0.25) * clamp((T - 5.6) / 1.2)
    knob(ctx, 650, 850, 0.75, f=f, button=True)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.18 else "normal", look=1)
    if T > 6.18:
        a = A0 + (A1 - A0) * STOP
        thumb_circle(ctx, 650 + 0.75 * 200 * math.cos(a), 850 + 0.75 * 200 * math.sin(a), 60, 60)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT WON'T TURN!", W / 2, 330, pop(lt, 6.63 - 5.29), size=52)


# 7.96 "But the kid keeps adding them."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        knob(ctx, 330, 560 + k * 300, 0.36, f=0.25, button=T > 8.27 + 0.3 * k, labels=False)
    worker(ctx, 860, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.51 "The other company makes a smooth knob that spins all the way. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    knob(ctx, 450, 820, 0.8, f=0.5 + 0.45 * math.sin(T * 2.5), button=False)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 720, 560, 90 + 30 * tw, 1.0)
    worker(ctx, 930, 980, 0.65, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.69:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 12.69 - 9.51 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL SHOWERS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SPINS ALL THE WAY", W / 2, 420, pop(lt, 11.60 - 9.51), rgb=YELLOW, size=50)


# 13.95 "Then the families move in."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.75, 0.45))
    house2(ctx, W / 2, 1250, 1.8, col=(0.95, 0.82, 0.55))
    for k in range(3):
        x = -100 + 260 * clamp((T - 14.0) / 1.0) + k * 150
        worker(ctx, x, 1000 + (k % 2) * 30, 0.5 + 0.1 * (k == 0), T, col=((0.45, 0.70, 0.45), (0.80, 0.55, 0.85), (0.95, 0.65, 0.30))[k],
               k=k, mood="feliz", hat_kind="none")
    ctx.restore()
    label(ctx, "MOVE-IN DAY", W / 2, 330, pop(lt, 14.30 - 13.95), rgb=YELLOW, size=58)


# 15.19 "Day one, a guy jumps out yelling. Week one, a kid spins the knob for fun.
#        By month one, a grandpa slips, grabs the knob, and boiling water pours down his back."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.00 else (1 if T < 19.24 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    if stage == 0:
        shower_head(ctx, 420, 420, 0.8, T, hot=1.0)
        q = clamp((T - 16.09) / 0.4)
        worker(ctx, 420 + 380 * q, 820 - 120 * math.sin(q * math.pi), 0.9, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock")
    elif stage == 1:
        knob(ctx, 560, 820, 0.7, f=0.5 + 0.45 * math.sin(T * 6), button=False)
        worker(ctx, 220, 980, 0.6, T, col=(0.95, 0.65, 0.30), k=3, hat_kind="none", mood="feliz", look=1)
    else:
        hot = clamp((T - 22.30) / 0.3)
        shower_head(ctx, 460, 420, 0.8, T, hot=hot)
        knob(ctx, 880, 820, 0.4, f=0.25 + 0.7 * clamp((T - 21.14) / 0.5), button=False, labels=False)
        sl = clamp((T - 20.69) / 0.4)
        worker(ctx, 450, 820 + 60 * sl, 0.9, T, col=(0.70, 0.70, 0.75), k=6, hat_kind="none", mood="shock" if hot > 0 else "normal")
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S SHOWERS", step, col=RED)
    if stage == 0 and T > 16.09:
        label(ctx, "TOO HOT!", W / 2, 1290, pop(lt, 16.09 - 15.19), rgb=RED, size=60)
    if stage == 1 and T > 18.03:
        label(ctx, "SPIN!", W / 2, 1290, pop(lt, 18.03 - 15.19), rgb=RED, size=60)
    if stage == 2 and T > 22.30:
        label(ctx, "BOILING WATER", W / 2, 1290, pop(lt, 22.30 - 15.19), rgb=RED, size=60)


# 24.20 "His boss checks the kid's showers. The knob stops at warm. Nobody gets burned."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    shower_head(ctx, 380, 420, 0.75, T, hot=0.0)
    worker(ctx, 380, 820, 0.8, T, col=(0.70, 0.70, 0.75), k=6, hat_kind="none", mood="feliz")
    f = min(STOP, 0.25 + 0.5 * clamp((T - 25.9) / 0.8))
    knob(ctx, 830, 900, 0.48, f=f, button=True, labels=False)
    if T > 26.48:
        a = A0 + (A1 - A0) * STOP
        thumb_circle(ctx, 830 + 0.48 * 200 * math.cos(a), 900 + 0.48 * 200 * math.sin(a), 50, 50)
    ctx.restore()
    label(ctx, "THE KID'S SHOWERS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 26.48 and T < 27.35:
        label(ctx, "STOPS AT WARM", W / 2, 1290, pop(lt, 26.48 - 24.20), rgb=OKG, size=58)
    if T > 27.35:
        label(ctx, "NOBODY BURNED", W / 2, 1290, pop(lt, 27.35 - 24.20), rgb=OKG, size=58)


def thermo(ctx, x, y, s, level, col, txt):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -40, -420, 80, 440, 40); fill_ink(ctx, WHITE, 5)
    circle(ctx, 0, 40, 70); fill_ink(ctx, col, 5)
    rrect(ctx, -18, -400 + 400 * (1 - level), 36, 400 * level + 20, 18); fill(ctx, col)
    text(ctx, txt, 0, -480, 54, WHITE)
    ctx.restore()


# 28.33 "You see, the water heater runs way hotter than skin can take. The button stops the knob at a safe
#        temperature, and only a grown-up can push past it."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    if T < 31.48:
        lv = 0.3 + 0.6 * clamp((T - 29.2) / 1.2)
        thermo(ctx, 330, 1050, 1.0, lv, HOT, "HEATER")
        thermo(ctx, 750, 1050, 1.0, 0.45, (0.95, 0.75, 0.55), "SKIN")
    else:
        pr = clamp((T - 34.5) / 0.4)
        f = STOP if T < 34.8 else STOP + 0.3 * clamp((T - 34.8) / 0.6)
        knob(ctx, W / 2, 900, 0.95, f=f, button=True, pressed=pr)
        if T > 34.5:
            a = A0 + (A1 - A0) * STOP
            finger_x, finger_y = W / 2 + 0.95 * 200 * math.cos(a), 900 + 0.95 * 200 * math.sin(a)
            ellipse(ctx, finger_x + 30, finger_y - 70, 50, 80); fill_ink(ctx, (0.98, 0.84, 0.70), 4)
    ctx.restore()
    if T < 31.48:
        label(ctx, "WAY TOO HOT", W / 2, 330, pop(lt, 29.98 - 28.33), rgb=RED, size=58)
    elif T < 34.5:
        label(ctx, "STOPS AT SAFE", W / 2, 330, pop(lt, 33.11 - 28.33), rgb=OKG, size=58)
    else:
        label(ctx, "PUSH ON PURPOSE", W / 2, 330, pop(lt, 34.5 - 28.33), rgb=YELLOW, size=56)


# 35.73 "Like a seatbelt for your skin."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, 380, 520, 320, 420, 60); fill_ink(ctx, (0.35, 0.36, 0.42), 6)
    rrect(ctx, 360, 900, 420, 160, 50); fill_ink(ctx, (0.35, 0.36, 0.42), 6)
    q = clamp((T - 35.9) / 0.6)
    ctx.move_to(680, 560); ctx.line_to(680 - 300 * q, 560 + 440 * q); stroke(ctx, (0.85, 0.75, 0.20), 40)
    if q >= 1:
        rrect(ctx, 360, 990, 60, 50, 10); fill_ink(ctx, CHROME, 4)
    ctx.restore()
    label(ctx, "SEATBELT", W / 2, 330, pop(lt, 36.12 - 35.73), rgb=YELLOW, size=58)


# 37.05 "In other words, the button wasn't in the way. It was a brake."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    knob(ctx, W / 2, 900, 1.0, f=STOP, button=True)
    ctx.restore()
    if T < 39.33:
        stamp(ctx, "IN THE WAY?", W / 2, 330, (T - 38.85) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A BRAKE", W / 2, 330, (T - 39.84) / 0.25, col=OKG, size=130)


# 40.23 "That's why your shower knob stops halfway."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    f = min(STOP, 0.2 + 0.4 * clamp((T - 40.7) / 0.8))
    knob(ctx, W / 2, 900, 0.95, f=f, button=True)
    if T > 41.39:
        a = A0 + (A1 - A0) * STOP
        thumb_circle(ctx, W / 2 + 0.95 * 200 * math.cos(a), 900 + 0.95 * 200 * math.sin(a), 70, 70)
    ctx.restore()
    label(ctx, "YOUR SHOWER", W / 2, 300, pop(lt, 40.81 - 40.23), rgb=YELLOW, size=58)


# 42.25 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.69, e2), (5.29, e3), (7.96, e4), (9.51, e5), (13.95, e6), (15.19, e7), (24.20, e8),
           (28.33, e9), (35.73, e10), (37.05, e11), (40.23, e12), (42.25, e13)]

SFX = [(0.31, "thud"), (0.94, "thud"), (1.57, "thud"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.65, "whoosh"), (4.13, "pop"), (5.25, "whoosh"), (6.18, "tick"), (6.63, "drum"), (7.92, "whoosh"),
       (8.27, "thud"), (8.57, "thud"), (8.87, "thud"), (9.47, "whoosh"), (11.60, "pop"), (12.69, "pop"),
       (13.91, "whoosh"), (14.30, "bell"), (15.15, "whoosh"), (16.09, "thud"), (17.00, "tick"), (18.03, "squish"),
       (19.24, "tick"), (22.30, "drum"), (24.16, "whoosh"), (26.48, "tick"), (27.35, "ding"), (28.29, "whoosh"),
       (31.48, "pop"), (34.50, "tick"), (35.69, "whoosh"), (36.50, "tick"), (38.85, "thud"), (39.84, "thud"),
       (40.19, "whoosh"), (41.39, "pop"), (42.21, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    knob(ctx, W / 2, 1050, 1.3, f=STOP, button=True)
    a = A0 + (A1 - A0) * STOP
    thumb_circle(ctx, W / 2 + 1.3 * 200 * math.cos(a), 1050 + 1.3 * 200 * math.sin(a), 90, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("LITTLE BUTTON?", WHITE)], y=260, size=140)
