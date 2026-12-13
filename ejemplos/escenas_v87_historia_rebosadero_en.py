"""v87 (EN) formato «historia»: por qué las bañeras tienen un agujero bajo el grifo (rebosadero).
El rebosadero está justo por debajo del borde: si el agua sube demasiado, entra por él y baja por un tubo oculto
hasta el desagüe, así la bañera no se desborda. Fuentes: Angi («What Is a Bathtub Overflow Drain»), Hunker
(«How Does an Overflow Drain on a Bathtub Work»)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(28.39, 36.43)   # "You see" -> "...spillway on a dam."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILE = (0.72, 0.86, 0.92)
WATER = (0.45, 0.72, 0.98)
CHROME = (0.80, 0.83, 0.88)
TUBC = (0.98, 0.98, 1.0)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


HOLE_LV = 0.80


def tub_cut(ctx, x, y, s, T, level=0.5, hole=True, faucet=0.0, spill=0.0, pipe=False, drill=None):
    """Bañera en corte (se ve el agua). (x, y) = suelo bajo el centro. level 0..1 (1 = borde).
    hole = rebosadero en la pared izquierda bajo el grifo; spill = agua cayendo por el borde; pipe = tubo oculto."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    Wt, Ht = 380, 330
    # grifo
    rrect(ctx, -Wt + 20, -Ht - 150, 40, 130, 12); fill_ink(ctx, CHROME, 4)
    rrect(ctx, -Wt + 20, -Ht - 150, 150, 40, 14); fill_ink(ctx, CHROME, 4)
    if faucet > 0:
        for j in range(5):
            q = (T * 3 + j / 5) % 1.0
            ctx.move_to(-Wt + 160, -Ht - 110 + 240 * q); ctx.line_to(-Wt + 160, -Ht - 110 + 240 * min(1, q + 0.15))
            stroke(ctx, WATER, 22 * faucet)
    # agua
    ctx.save(); rrect(ctx, -Wt, -Ht, 2 * Wt, Ht, 70); ctx.clip()
    wl = -Ht * level
    ctx.rectangle(-Wt, wl, 2 * Wt, Ht * 2); fill(ctx, WATER, 0.9)
    for k in range(5):
        ctx.move_to(-Wt + 160 * k, wl + 6 * math.sin(T * 3 + k)); ctx.line_to(-Wt + 80 + 160 * k, wl + 6 * math.sin(T * 3 + k + 1))
        stroke(ctx, WHITE, 5, 0.6)
    ctx.restore()
    rrect(ctx, -Wt, -Ht, 2 * Wt, Ht, 70); stroke(ctx, INKC, 7)
    rrect(ctx, -Wt - 20, -Ht - 24, 2 * Wt + 40, 40, 20); fill_ink(ctx, TUBC, 5)
    hy = -Ht * HOLE_LV - 20
    if hole:
        circle(ctx, -Wt + 52, hy, 34); fill_ink(ctx, CHROME, 4)
        circle(ctx, -Wt + 52, hy, 16); fill(ctx, (0.08, 0.08, 0.10))
        if level >= HOLE_LV - 0.02:   # el agua entra por el rebosadero
            for j in range(3):
                q = (T * 2 + j / 3) % 1.0
                circle(ctx, -Wt + 52 + 60 * (1 - q), hy + 6, 10); fill(ctx, WHITE, 0.8 * q)
    if pipe:
        ctx.move_to(-Wt + 52, hy); ctx.line_to(-Wt - 50, hy); ctx.line_to(-Wt - 50, 40); ctx.line_to(-200, 40)
        stroke(ctx, INKC, 34);
        ctx.move_to(-Wt + 52, hy); ctx.line_to(-Wt - 50, hy); ctx.line_to(-Wt - 50, 40); ctx.line_to(-200, 40)
        stroke(ctx, (0.85, 0.85, 0.88), 22)
        circle(ctx, -200, 40, 26); fill_ink(ctx, CHROME, 4)
        if level >= HOLE_LV - 0.02:
            path = [(-Wt + 52, hy), (-Wt - 50, hy), (-Wt - 50, 40), (-200, 40)]
            for j in range(6):
                q = (T * 1.2 + j / 6) % 1.0
                L = [abs(path[i + 1][0] - path[i][0]) + abs(path[i + 1][1] - path[i][1]) for i in range(3)]
                d = q * sum(L)
                for i in range(3):
                    if d <= L[i]:
                        f = d / L[i]
                        px = path[i][0] + (path[i + 1][0] - path[i][0]) * f
                        py = path[i][1] + (path[i + 1][1] - path[i][1]) * f
                        circle(ctx, px, py, 9); fill(ctx, WATER)
                        break
                    d -= L[i]
    if spill > 0:
        for side in (-1, 1):
            for j in range(5):
                q = (T * 2 + j / 5) % 1.0
                ctx.move_to(side * (Wt + 20), -Ht - 10 + (Ht + 10) * q); ctx.line_to(side * (Wt + 30), -Ht + (Ht + 10) * min(1, q + 0.2))
                stroke(ctx, WATER, 18 * spill)
        ellipse(ctx, 0, 20, (Wt + 200) * spill, 30 * spill); fill(ctx, WATER, 0.8)
    if drill is not None:   # taladro en el sitio del rebosadero
        ph = drill
        ctx.save(); ctx.translate(-Wt + 52 + 130, hy)
        rrect(ctx, 0, -40, 220, 80, 24); fill_ink(ctx, (0.95, 0.75, 0.15), 5)
        rrect(ctx, 120, 30, 70, 150, 20); fill_ink(ctx, (0.95, 0.75, 0.15), 5)
        ctx.move_to(0, 0); ctx.line_to(-100, 0); stroke(ctx, (0.6, 0.62, 0.66), 18)
        for k in range(4):
            xx = -90 + 22 * k + 10 * math.sin(ph * 20)
            ctx.move_to(xx, -9); ctx.line_to(xx + 10, 9); stroke(ctx, INKC, 3)
        ctx.restore()
        for k in range(6):
            q = (ph * 2 + k / 6) % 1.0
            circle(ctx, -Wt + 52 + 20 * math.cos(k * 2.1) * (1 + 3 * q), hy + 60 * q * q, 7); fill(ctx, WHITE, 1 - q)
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
    """El chico taladra un agujero en una bañera gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    worker(ctx, 760, 560, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8 + 0.2 * math.sin(T * 8), hat_kind="none", look=-1)
    tub_cut(ctx, 560, 1260, 1.25, T, level=0.35, hole=True, drill=T)
    ctx.restore()


# 0.00 "This guy drilled a hole in the side of every bathtub on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con agujero, el suelo seco ✓ / sin agujero, se desborda ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        tub_cut(ctx, 270, 1150, 0.62, T, level=HOLE_LV, hole=True, faucet=1.0)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        tub_cut(ctx, 810, 1150, 0.62, T, level=1.0, hole=False, faucet=1.0, spill=1.0)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 560, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 560, 1.2, pop(lt, 2.00), ok=False)
        label(ctx, "DRY FLOOR", 270, 1280, pop(lt, 1.80), rgb=OKG, size=50)
        label(ctx, "FLOOD", 810, 1280, pop(lt, 2.00), rgb=RED, size=50)
    gancho(ctx, ["WHY THE HOLE", ("IN YOUR TUB?", WHITE)], T, t_fin=2.8, size=92)


# 3.72 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S TUBS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL TUBS")
    ctx.restore()
    label(ctx, "BEST BATHTUB", W / 2, 300, pop(lt, 4.33 - 3.72), rgb=YELLOW, size=56)


# 5.30 "His boss sees the hole. Kid, the water's gonna leak out."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    tub_cut(ctx, 640, 1200, 0.75, T, level=0.3, hole=True)
    worker(ctx, 170, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.35 else "normal", look=1)
    if T > 6.35:
        thumb_circle(ctx, 640 - 0.75 * 328, 1200 - 0.75 * 284, 70, 70)
    ctx.restore()
    label(ctx, "BOSS", 170, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THE WATER WILL LEAK OUT!", W / 2, 330, pop(lt, 6.58 - 5.30), size=44)


# 8.29 "But the kid keeps drilling."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        tub_cut(ctx, 360, 720 + k * 290, 0.42, T, level=0.0, hole=T > 8.6 + 0.3 * k)
    worker(ctx, 860, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.78 "The other company makes perfect solid tubs. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    tub_cut(ctx, 460, 1150, 0.85, T, level=0.0, hole=False)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 700, 700, 90 + 30 * tw, 1.0)
    worker(ctx, 930, 900, 0.65, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.17:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1280, 100, pop(lt, 12.17 - 9.78 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL TUBS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECT & SOLID", W / 2, 420, pop(lt, 10.74 - 9.78), rgb=YELLOW, size=52)


# 13.27 "Then the families move in."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.75, 0.45))
    house2(ctx, W / 2, 1250, 1.8, col=(0.95, 0.82, 0.55))
    for k in range(3):
        x = -100 + 260 * clamp((T - 13.3) / 1.0) + k * 150
        worker(ctx, x, 1000 + (k % 2) * 30, 0.5 + 0.1 * (k == 0), T, col=((0.45, 0.70, 0.45), (0.80, 0.55, 0.85), (0.95, 0.65, 0.30))[k],
               k=k, mood="feliz", hat_kind="none")
    ctx.restore()
    label(ctx, "MOVE-IN DAY", W / 2, 330, pop(lt, 13.62 - 13.27), rgb=YELLOW, size=58)


def floors(ctx, T, level, spill, drip, crash):
    """Corte de dos pisos: arriba la bañera, abajo un comedor con mesa."""
    ctx.rectangle(-300, -300, W + 600, 1050); fill(ctx, (0.95, 0.86, 0.86))
    ctx.rectangle(-300, 750, W + 600, 1500); fill(ctx, (0.96, 0.92, 0.80))
    ctx.rectangle(-300, 720, W + 600, 50); fill_ink(ctx, (0.70, 0.62, 0.55), 4)
    tub_cut(ctx, 560, 720, 0.6, T, level=level, hole=False, faucet=1.0, spill=spill)
    rrect(ctx, 300, 1170, 460, 30, 8); fill_ink(ctx, (0.62, 0.42, 0.25), 4)
    for lx in (330, 730):
        ctx.move_to(lx, 1200); ctx.line_to(lx, 1330); stroke(ctx, (0.62, 0.42, 0.25), 16)
    worker(ctx, 180, 1020, 0.6, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock" if crash > 0 else "feliz", look=1)
    worker(ctx, 900, 1020, 0.6, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="shock" if crash > 0 else "feliz", look=-1)
    if drip > 0:
        for j in range(4):
            q = (T * 1.4 + j / 4) % 1.0
            ellipse(ctx, 440 + 60 * j, 780 + 380 * q, 9, 14); fill_ink(ctx, WATER, 2, drip)
        ellipse(ctx, 530, 760, 150 * drip, 18); fill(ctx, (0.55, 0.50, 0.40), 0.5)
    if crash > 0:
        for k in range(5):
            q = clamp(crash * 1.4 - k * 0.08)
            rrect(ctx, 400 + 70 * k, 760 + 400 * q * q, 80, 40, 8); fill_ink(ctx, (0.80, 0.76, 0.70), 4)


# 14.43 "Day one, a kid leaves the water running. Week one, a tub spills over the edge.
#        By month one, the ceiling downstairs is dripping, and then it crashes onto a dinner table."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.31 else (1 if T < 18.53 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    if stage == 0:
        bath_bg(ctx, wall=(0.95, 0.86, 0.86))
        tub_cut(ctx, 560, 1250, 1.0, T, level=0.3 + 0.3 * clamp((T - 14.5) / 1.8), hole=False, faucet=1.0)
        worker(ctx, 120 + 120 * clamp((T - 15.3) / 0.9), 1000, 0.5, T, col=(0.95, 0.65, 0.30), k=3, hat_kind="none", mood="feliz", look=-1)
    elif stage == 1:
        bath_bg(ctx, wall=(0.95, 0.86, 0.86))
        sp = clamp((T - 17.45) / 0.4)
        tub_cut(ctx, W / 2, 1250, 1.0, T, level=0.9 + 0.1 * sp, hole=False, faucet=1.0, spill=sp)
    else:
        drip = clamp((T - 20.0) / 0.4)
        crash = clamp((T - 22.02) / 0.6)
        floors(ctx, T, 1.0, 1.0, drip, crash)
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S TUBS", step, col=RED)
    if stage == 0 and T > 15.73:
        label(ctx, "WATER RUNNING", W / 2, 1290, pop(lt, 15.73 - 14.43), rgb=RED, size=58)
    if stage == 1 and T > 17.45:
        label(ctx, "SPILLING OVER", W / 2, 1290, pop(lt, 17.45 - 14.43), rgb=RED, size=58)
    if stage == 2 and T > 22.02:
        label(ctx, "CEILING DOWN!", W / 2, 1290, pop(lt, 22.02 - 14.43), rgb=RED, size=62)


# 23.44 "His boss checks the kid's tubs. Water running. Nobody watching. Not one drop on the floor."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    tub_cut(ctx, 520, 1250, 1.0, T, level=min(HOLE_LV, 0.55 + 0.25 * clamp((T - 24.0) / 2.5)), hole=True, faucet=1.0)
    worker(ctx, 940, 560, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 27.09 else "normal", look=-1)
    if T > 25.97:
        icon(ctx, "🚫", 880, 1000, 110, pop(lt, 25.97 - 23.44))
    ctx.restore()
    label(ctx, "THE KID'S TUBS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 27.09:
        label(ctx, "NOT ONE DROP", W / 2, 1290, pop(lt, 27.09 - 23.44), rgb=OKG, size=60)


# 28.39 "You see, the hole sits just below the rim. When the water gets too high, it pours into the hole
#        and down a hidden pipe to the drain."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    lv = 0.45 + (HOLE_LV - 0.45) * clamp((T - 30.9) / 1.3)
    tub_cut(ctx, 600, 1200, 1.05, T, level=lv, hole=True, faucet=1.0 if T > 30.9 else 0.0, pipe=T > 33.5)
    if T > 29.11 and T < 30.9:
        thumb_circle(ctx, 600 - 1.05 * 328, 1200 - 1.05 * 284, 70, 70)
    ctx.restore()
    if T < 30.72:
        label(ctx, "JUST BELOW THE RIM", W / 2, 330, pop(lt, 29.11 - 28.39), rgb=YELLOW, size=54)
    elif T < 33.5:
        label(ctx, "TOO HIGH? IN IT GOES", W / 2, 330, pop(lt, 31.45 - 28.39), rgb=YELLOW, size=52)
    else:
        label(ctx, "HIDDEN PIPE", W / 2, 330, pop(lt, 34.05 - 28.39), rgb=OKG, size=58)


# 35.07 "Like a spillway on a dam."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-300, 700, 600, 900); fill(ctx, WATER)
    ctx.move_to(250, 620); ctx.line_to(420, 620); ctx.line_to(560, 1300); ctx.line_to(250, 1300); ctx.close_path()
    fill_ink(ctx, (0.70, 0.70, 0.72), 5)
    ctx.move_to(420, 700); ctx.line_to(640, 760); ctx.line_to(900, 1240); stroke(ctx, (0.55, 0.55, 0.58), 60)
    for j in range(6):
        q = (T * 1.5 + j / 6) % 1.0
        px = 420 + 480 * q
        py = 700 + 540 * q * q
        circle(ctx, px, py, 18); fill(ctx, WATER)
    ctx.rectangle(-300, 1300, W + 600, 600); fill(ctx, (0.45, 0.62, 0.40))
    ctx.restore()
    label(ctx, "DAM SPILLWAY", W / 2, 330, pop(lt, 35.38 - 35.07), rgb=YELLOW, size=58)


# 36.43 "In other words, the hole wasn't a leak. It was an escape route."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    tub_cut(ctx, 560, 1250, 1.05, T, level=HOLE_LV, hole=True, faucet=1.0, pipe=T > 39.3)
    ctx.restore()
    if T < 38.72:
        stamp(ctx, "A LEAK?", W / 2, 330, (T - 38.29) / 0.25, col=RED, size=130)
    else:
        stamp(ctx, "AN ESCAPE ROUTE", W / 2, 330, (T - 39.30) / 0.25, col=OKG, size=86)


# 39.91 "That's why your bathtub has a hole under the faucet."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    tub_cut(ctx, 560, 1250, 1.1, T, level=0.4, hole=True)
    if T > 41.38:
        thumb_circle(ctx, 560 - 1.1 * 328, 1250 - 1.1 * 284, 75, 75)
    ctx.restore()
    label(ctx, "YOUR BATHTUB", W / 2, 300, pop(lt, 40.53 - 39.91), rgb=YELLOW, size=58)


# 42.74 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.72, e2), (5.30, e3), (8.29, e4), (9.78, e5), (13.27, e6), (14.43, e7), (23.44, e8),
           (28.39, e9), (35.07, e10), (36.43, e11), (39.91, e12), (42.74, e13)]

SFX = [(0.2, "squish"), (0.8, "squish"), (1.4, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.68, "whoosh"), (4.33, "pop"), (5.26, "whoosh"), (6.35, "tick"), (6.58, "drum"), (8.25, "whoosh"),
       (8.6, "squish"), (8.9, "squish"), (9.2, "squish"), (9.74, "whoosh"), (10.74, "pop"), (12.17, "pop"),
       (13.23, "whoosh"), (13.62, "bell"), (14.39, "whoosh"), (15.73, "tick"), (16.31, "tick"), (17.45, "squish"),
       (18.53, "tick"), (22.02, "crack"), (23.40, "whoosh"), (25.97, "tick"), (27.09, "ding"), (28.35, "whoosh"),
       (29.11, "pop"), (32.30, "squish"), (34.05, "pop"), (35.03, "whoosh"), (38.29, "thud"), (39.30, "thud"),
       (39.87, "whoosh"), (41.38, "pop"), (42.70, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    tub_cut(ctx, 600, 1500, 1.35, 0.0, level=0.4, hole=True)
    thumb_circle(ctx, 600 - 1.35 * 328, 1500 - 1.35 * 284, 95, 95)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE HOLE", ("IN YOUR TUB?", WHITE)], y=260, size=140)
