"""v85 (EN) formato «historia»: por qué las ventanillas laterales del coche se rompen en cubitos.
Son de vidrio templado: se calienta y se enfría de golpe con aire; la superficie queda comprimida y el interior en
tensión, así que al romperse se desmenuza entero en trocitos romos (menos cortes y se puede salir del coche).
Fuentes: Jalopnik («Why Car Windows Shatter Into Glass Pebbles»), YourMechanic («Why do car windows shatter»)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.90, 36.62)   # "You see" -> "...rubber band snapping."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
GLASS = (0.70, 0.86, 0.96)
CARC = (0.20, 0.55, 0.80)
RCAR = (0.85, 0.30, 0.25)
WATER = (0.25, 0.50, 0.75)


def garage_bg(ctx, wall=(0.86, 0.88, 0.92), floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-260, W + 300, 180):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.08), 3)
    ctx.rectangle(-300, floor_y - 40, W + 600, 1200); fill_ink(ctx, (0.45, 0.46, 0.50), 5)


def pane(ctx, x, y, w, h, T, state="ok", fall=0.0, hit=(0.5, 0.5), seed=1):
    """Cristal (x,y = esquina sup. izq.). state: ok | cubes (templado: cuadrícula de grietas y cubitos que caen) |
    shards (normal: puñales largos). fall 0..1 = cuánto se ha caído."""
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -14, -14, w + 28, h + 28, 26); fill_ink(ctx, (0.18, 0.19, 0.22), 5)
    if state == "ok":
        rrect(ctx, 0, 0, w, h, 18); fill(ctx, GLASS)
        ctx.move_to(w * 0.15, h * 0.85); ctx.line_to(w * 0.45, h * 0.12); stroke(ctx, WHITE, 18, 0.5)
        ctx.move_to(w * 0.30, h * 0.88); ctx.line_to(w * 0.52, h * 0.35); stroke(ctx, WHITE, 8, 0.4)
    elif state == "cubes":
        cs = 36
        nx, ny = int(w // cs), int(h // cs)
        for i in range(nx):
            for j in range(ny):
                r = ((i * 37 + j * 91 + seed * 13) % 100) / 100
                gone = fall > 0 and (1 - j / ny) < fall * 1.2 - r * 0.3
                if gone:
                    continue
                rrect(ctx, i * cs + 2, j * cs + 2, cs - 4, cs - 4, 6); fill(ctx, mix(GLASS, WHITE, 0.15 * r))
        for i in range(nx):   # cubitos cayendo
            for k in range(2):
                q = (T * 1.3 + i * 0.17 + k * 0.5) % 1.0
                if fall > 0:
                    rrect(ctx, i * cs + 6, h + 20 + 280 * q * q, 24, 24, 5); fill_ink(ctx, mix(GLASS, WHITE, 0.2), 2, 1 - q)
    else:   # shards
        hx, hy = w * hit[0], h * hit[1]
        rrect(ctx, 0, 0, w, h, 18); fill(ctx, GLASS)
        ctx.save(); rrect(ctx, 0, 0, w, h, 18); ctx.clip()
        n = 9
        for k in range(n):
            a = 2 * math.pi * k / n + seed
            L = max(w, h)
            ctx.move_to(hx, hy); ctx.line_to(hx + L * math.cos(a), hy + L * math.sin(a)); stroke(ctx, INKC, 4)
        ctx.restore()
        for k in range(3):   # puñales cayendo
            q = clamp(fall * 1.3 - k * 0.2)
            if q <= 0:
                continue
            sx = w * (0.25 + 0.25 * k)
            ctx.save(); ctx.translate(sx, h * 0.4 + 500 * q * q); ctx.rotate(0.4 * k - 0.4 + q)
            ctx.move_to(0, -150); ctx.line_to(36, 80); ctx.line_to(-30, 90); ctx.close_path(); fill_ink(ctx, mix(GLASS, WHITE, 0.2), 4)
            ctx.restore()
    ctx.restore()


def car_side(ctx, x, y, s, col, T, win="ok", fall=0.0, tilt=0.0, wheels=True):
    """Coche de lado; (x, y) = suelo bajo el centro. Ventanilla grande delantera con estado win."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 300, 24, 0.3)
    rrect(ctx, -320, -220, 640, 160, 50); fill_ink(ctx, col, 5)
    ctx.move_to(-200, -215); ctx.line_to(-120, -360); ctx.line_to(160, -360); ctx.line_to(250, -215); ctx.close_path()
    fill_ink(ctx, col, 5)
    rrect(ctx, 280, -190, 40, 30, 10); fill_ink(ctx, YELLOW, 3)
    pane(ctx, 10, -340, 200, 115, T, state=win, fall=fall, hit=(0.5, 0.5), seed=2)
    pane(ctx, -170, -340, 160, 115, T, state="ok")
    if wheels:
        for wx in (-200, 200):
            circle(ctx, wx, -55, 62); fill_ink(ctx, (0.12, 0.12, 0.14), 5)
            circle(ctx, wx, -55, 26); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
    ctx.restore()


def hammer(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -14, -20, 28, 260, 10); fill_ink(ctx, (0.62, 0.40, 0.22), 4)
    rrect(ctx, -70, -70, 140, 60, 12); fill_ink(ctx, (0.30, 0.32, 0.36), 4)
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
    """El chico revienta a martillazos una ventanilla gigante que se deshace en cubitos (fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    garage_bg(ctx)
    pane(ctx, 110, 420, 620, 560, T, state="cubes", fall=0.45, seed=3)
    ph = abs(math.sin(T * 5))
    hammer(ctx, 640, 760, 1.1, -0.2 - 0.9 * ph)
    if ph < 0.25:
        for k in range(6):
            a = k * math.pi / 3
            ctx.move_to(520 + 60 * math.cos(a), 720 + 60 * math.sin(a)); ctx.line_to(520 + 120 * math.cos(a), 720 + 120 * math.sin(a))
            stroke(ctx, WHITE, 8, 1 - ph * 4)
    worker(ctx, 880, 1050, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.5 + 0.5 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy made his car windows shatter into tiny pieces on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: cubitos romos ✓ / puñales ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        garage_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        pane(ctx, 70, 560, 400, 420, T, state="cubes", fall=0.5, seed=4)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        pane(ctx, 610, 560, 400, 420, T, state="shards", fall=clamp((T - 1.7) / 1.2), seed=5)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 470, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 470, 1.2, pop(lt, 2.00), ok=False)
        label(ctx, "BLUNT CUBES", 270, 1260, pop(lt, 1.80), rgb=OKG, size=48)
        label(ctx, "SHARP KNIVES", 810, 1260, pop(lt, 2.00), rgb=RED, size=48)
    gancho(ctx, ["WHY DO CAR WINDOWS", ("BREAK INTO CUBES?", WHITE)], T, t_fin=2.8, size=80)


# 3.76 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S GLASS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL GLASS")
    ctx.restore()
    label(ctx, "BEST CAR WINDOW", W / 2, 300, pop(lt, 4.35 - 3.76), rgb=YELLOW, size=56)


# 5.28 "His boss sees him smash the glass. Kid, one hit and it explodes."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    garage_bg(ctx)
    broke = T > 6.16
    pane(ctx, 480, 520, 420, 380, T, state="cubes" if broke else "ok", fall=0.4 if broke else 0, seed=6)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if broke else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, ONE HIT AND IT EXPLODES!", W / 2, 330, pop(lt, 7.21 - 5.28), size=46)


# 9.27 "But the kid keeps smashing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    garage_bg(ctx)
    for k in range(3):
        b = T > 9.6 + 0.3 * k
        pane(ctx, 150, 480 + k * 280, 330, 220, T, state="cubes" if b else "ok", fall=0.3 if b else 0, seed=7 + k)
    worker(ctx, 860, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.69 "The other company makes thick, normal glass. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    garage_bg(ctx, wall=(0.95, 0.88, 0.88))
    pane(ctx, 200, 520, 480, 420, T, state="ok")
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 640, 560, 90 + 30 * tw, 1.0)
    worker(ctx, 900, 980, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.91:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1230, 100, pop(lt, 12.91 - 10.69 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL GLASS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "THICK & NORMAL", W / 2, 420, pop(lt, 11.65 - 10.69), rgb=YELLOW, size=52)


# 13.50 "Then the cars hit the road."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1150, P, col=(0.40, 0.40, 0.44))
    for k in range(-2, 8):
        xx = (k * 220 - (T * 600) % 220)
        rrect(ctx, xx, 1240, 120, 16, 6); fill(ctx, WHITE)
    car_side(ctx, W / 2, 1200, 1.1, RCAR, T)
    ctx.restore()
    label(ctx, "ON THE ROAD", W / 2, 330, pop(lt, 14.49 - 13.50), rgb=YELLOW, size=58)


# 14.81 "Month one, a rock cracks a window. Month three, a crash, and the glass breaks into sharp knives.
#        By month six, a driver rolls into a lake and can't get out."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.62 else (1 if T < 19.93 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    if stage == 0:
        garage_bg(ctx, wall=(0.95, 0.88, 0.88))
        pane(ctx, 160, 480, 760, 560, T, state="ok")
        if T > 15.87:   # piedra y grieta en estrella
            for k in range(7):
                a = k * 0.9
                ctx.move_to(540, 760); ctx.line_to(540 + 180 * math.cos(a), 760 + 180 * math.sin(a)); stroke(ctx, INKC, 4)
        q = clamp((T - 15.3) / 0.55)
        circle(ctx, 120 + 420 * q, 400 + 360 * q, 30); fill_ink(ctx, (0.55, 0.50, 0.45), 4)
    elif stage == 1:
        garage_bg(ctx, wall=(0.95, 0.88, 0.88))
        pane(ctx, 160, 480, 760, 560, T, state="shards", fall=clamp((T - 18.59) / 1.0), hit=(0.4, 0.4), seed=8)
    else:
        P = pal(T)
        sky(ctx, T, P)
        ctx.rectangle(-300, 1000, W + 600, 1200); fill(ctx, WATER)
        sink = clamp((T - 20.83) / 1.4)
        car_side(ctx, W / 2, 1080 + 170 * sink, 1.15, RCAR, T, tilt=0.06)
        ctx.rectangle(-300, 1030, W + 600, 1200); fill(ctx, WATER, 0.65)
        for k in range(6):
            q = (T * 0.9 + k / 6) % 1.0
            circle(ctx, 360 + 70 * k, 1100 - 120 * q, 10); fill(ctx, WHITE, 0.6 * (1 - q))
        worker(ctx, W / 2 + 120, 760 + 170 * sink, 0.4, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="shock")
    ctx.restore()
    step = ("MONTH 1", "MONTH 3", "MONTH 6")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S CARS", step, col=RED)
    if stage == 0 and T > 15.87:
        label(ctx, "CRACKED", W / 2, 1290, pop(lt, 15.87 - 14.81), rgb=RED, size=58)
    if stage == 1 and T > 19.05:
        label(ctx, "SHARP KNIVES", W / 2, 1290, pop(lt, 19.05 - 14.81), rgb=RED, size=58)
    if stage == 2 and T > 22.24:
        label(ctx, "TRAPPED!", W / 2, 1290, pop(lt, 22.24 - 14.81), rgb=RED, size=62)


# 22.84 "His boss checks the kid's cars. One hit, and the window falls apart into little cubes. Everybody gets out."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    P = pal(T)
    sky(ctx, T, P)
    ctx.rectangle(-300, 1000, W + 600, 1200); fill(ctx, WATER)
    broke = T > 24.64
    car_side(ctx, W / 2 - 60, 1180, 1.15, CARC, T, tilt=0.06, win="cubes" if broke else "ok", fall=0.8 if broke else 0)
    ctx.rectangle(-300, 1060, W + 600, 1200); fill(ctx, WATER, 0.65)
    if T > 27.11:   # el conductor sale por la ventanilla
        q = clamp((T - 27.11) / 0.6)
        worker(ctx, W / 2 + 30, 820 - 140 * q, 0.42, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="feliz", arm=1.0)
    worker(ctx, 930, 560, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if broke else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S CARS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if broke and T < 27.11:
        label(ctx, "LITTLE CUBES", W / 2, 1290, pop(lt, 26.62 - 22.84), rgb=OKG, size=58)
    if T > 27.11:
        label(ctx, "EVERYBODY OUT", W / 2, 1290, pop(lt, 27.11 - 22.84), rgb=OKG, size=58)


def slab(ctx, x, y, w, h, T, heat=0.0, cold=0.0, squeeze=0.0, pull=0.0, crack=0.0):
    """Corte del cristal: capas exteriores y núcleo."""
    col = mix(GLASS, (1.0, 0.45, 0.15), heat * (1 - cold))
    rrect(ctx, x, y, w, h, 20); fill_ink(ctx, col, 5)
    ctx.rectangle(x, y + h * 0.28, w, h * 0.44); fill(ctx, mix(col, WHITE, 0.25))
    if cold > 0:
        for k in range(6):
            q = (T * 1.8 + k / 6) % 1.0
            xx = x + 60 + k * (w - 120) / 5
            arrow(ctx, xx, y - 160 + 60 * q, xx, y - 30 + 60 * q, rgb=(0.55, 0.85, 1.0), w=8)
            arrow(ctx, xx, y + h + 160 - 60 * q, xx, y + h + 30 - 60 * q, rgb=(0.55, 0.85, 1.0), w=8)
    if squeeze > 0:
        for k in range(3):
            xx = x + 120 + k * (w - 240) / 2
            arrow(ctx, xx - 70, y + h * 0.14, xx + 30, y + h * 0.14, rgb=YELLOW, w=10)
            arrow(ctx, xx + 70, y + h * 0.86, xx - 30, y + h * 0.86, rgb=YELLOW, w=10)
    if pull > 0:
        arrow(ctx, x + w / 2 - 40, y + h / 2, x + 40, y + h / 2, rgb=RED, w=12)
        arrow(ctx, x + w / 2 + 40, y + h / 2, x + w - 40, y + h / 2, rgb=RED, w=12)
    if crack > 0:
        n = int(1 + 10 * crack)
        for i in range(n):
            xx = x + w / 2 + (i - n / 2) * (w / 11)
            ctx.move_to(xx, y); ctx.line_to(xx + 15, y + h); stroke(ctx, INKC, 5)
        for j in range(1, 4):
            ctx.move_to(x + w / 2 - w * crack / 2, y + j * h / 4); ctx.line_to(x + w / 2 + w * crack / 2, y + j * h / 4); stroke(ctx, INKC, 5)


# 27.90 "You see, his glass is heated, then blasted cold. The outside squeezes, the inside pulls,
#        so one crack breaks it everywhere at once."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    heat = clamp((T - 28.96) / 0.4)
    cold = clamp((T - 29.66) / 0.4)
    sq = 1.0 if T > 31.10 else 0.0
    pl = 1.0 if T > 32.37 else 0.0
    cr = clamp((T - 33.35) / 1.0)
    slab(ctx, 140, 720, 800, 360, T, heat=heat, cold=cold if T < 31.0 else 0, squeeze=sq, pull=pl, crack=cr)
    ctx.restore()
    if T < 31.10:
        label(ctx, "HEATED" if T < 29.66 else "BLASTED COLD", W / 2, 330, pop(lt, 28.96 - 27.90 if T < 29.66 else 29.66 - 27.90),
              rgb=(1.0, 0.55, 0.2) if T < 29.66 else (0.55, 0.85, 1.0), size=60)
    elif T < 33.35:
        label(ctx, "OUTSIDE SQUEEZES", W / 2, 330, pop(lt, 31.10 - 27.90), rgb=YELLOW, size=54)
        if T > 32.37:
            label(ctx, "INSIDE PULLS", W / 2, 1290, pop(lt, 32.37 - 27.90), rgb=RED, size=58)
    else:
        label(ctx, "BREAKS EVERYWHERE", W / 2, 330, pop(lt, 33.35 - 27.90), rgb=YELLOW, size=54)


# 35.01 "Like a stretched rubber band snapping."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    snap = T > 36.19
    if not snap:
        st = clamp((T - 35.1) / 0.9)
        ctx.move_to(200, 900); ctx.curve_to(400, 900 - 120 * st, 680, 900 - 120 * st, 880, 900); stroke(ctx, (0.95, 0.45, 0.30), 26)
        circle(ctx, 200, 900, 30); fill_ink(ctx, (0.98, 0.84, 0.70), 4)
        circle(ctx, 880, 900, 30); fill_ink(ctx, (0.98, 0.84, 0.70), 4)
    else:
        q = clamp((T - 36.19) / 0.35)
        ctx.move_to(200, 900); ctx.curve_to(300, 1000 * q + 900 * (1 - q), 380, 760, 470 - 200 * q, 980); stroke(ctx, (0.95, 0.45, 0.30), 26)
        ctx.move_to(880, 900); ctx.curve_to(780, 760, 700, 1000, 610 + 200 * q, 980); stroke(ctx, (0.95, 0.45, 0.30), 26)
    ctx.restore()
    label(ctx, "RUBBER BAND", W / 2, 330, pop(lt, 35.27 - 35.01), rgb=YELLOW, size=58)
    if snap:
        stamp(ctx, "SNAP!", W / 2, 1230, (T - 36.19) / 0.2, col=RED, size=120)


# 36.62 "In other words, the tiny pieces weren't a weakness. They were a way out."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    garage_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    pane(ctx, 190, 560, 700, 520, T, state="cubes", fall=0.6 if T > 39.6 else 0.2, seed=11)
    ctx.restore()
    if T < 39.20:
        stamp(ctx, "A WEAKNESS?", W / 2, 330, (T - 38.58) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A WAY OUT", W / 2, 330, (T - 39.60) / 0.25, col=OKG, size=120)


# 40.09 "That's why your car window breaks into cubes."
def e12(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1150, P, col=(0.40, 0.40, 0.44))
    car_side(ctx, W / 2, 1200, 1.3, CARC, T, win="cubes" if T > 41.18 else "ok", fall=0.0)
    if T > 41.57:
        thumb_circle(ctx, W / 2 + 1.3 * 110, 1200 - 1.3 * 282, 170, 110)
    ctx.restore()
    label(ctx, "YOUR CAR", W / 2, 300, pop(lt, 40.51 - 40.09), rgb=YELLOW, size=58)


# 42.03 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.76, e2), (5.28, e3), (9.27, e4), (10.69, e5), (13.50, e6), (14.81, e7), (22.84, e8),
           (27.90, e9), (35.01, e10), (36.62, e11), (40.09, e12), (42.03, e13)]

SFX = [(0.31, "crack"), (0.94, "crack"), (1.57, "crack"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.72, "whoosh"), (4.35, "pop"), (5.24, "whoosh"), (6.16, "crack"), (7.21, "drum"), (9.23, "whoosh"),
       (9.6, "crack"), (9.9, "crack"), (10.2, "crack"), (10.65, "whoosh"), (11.65, "pop"), (12.91, "pop"),
       (13.46, "whoosh"), (14.77, "whoosh"), (15.87, "crack"), (16.62, "tick"), (18.59, "crack"),
       (19.93, "tick"), (22.24, "drum"), (22.80, "whoosh"), (24.64, "crack"), (27.11, "ding"), (27.86, "whoosh"),
       (29.66, "squish"), (33.35, "crack"), (34.97, "whoosh"), (36.19, "pop"), (38.58, "thud"),
       (39.60, "thud"), (40.05, "whoosh"), (41.57, "pop"), (41.99, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    garage_bg(ctx, floor_y=1600)
    pane(ctx, 140, 620, 800, 720, 0.0, state="cubes", fall=0.0, seed=3)
    thumb_circle(ctx, W / 2, 980, 380, 340)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY TINY", ("CUBES?", WHITE)], y=260, size=160)
