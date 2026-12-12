"""v83 (EN) formato «historia»: por qué los neumáticos tienen cortes finos (laminillas / «sipes») en la banda.
Sobre hielo un bloque liso de goma patina; las laminillas se abren al rodar y sus bordes muerden la nieve y el hielo,
dando más agarre para frenar. Fuentes: Popular Science, Continental «tire sipes», SlashGear."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.03, 36.16)   # "You see" -> "...soccer cleat."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
RUB = (0.20, 0.20, 0.23)
RUB2 = (0.30, 0.30, 0.34)
ICE = (0.82, 0.92, 1.0)
SNOW = (0.97, 0.98, 1.0)
METAL = (0.72, 0.74, 0.80)


def factory_bg(ctx, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, (0.78, 0.80, 0.84))
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, -300, 18, floor_y + 300); fill(ctx, (0.70, 0.72, 0.76))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.56, 0.60), 5)


def winter_bg(ctx, T, road_y=1150, snowing=True):
    vg = vgrad(ctx, 0, -300, 0, 1150, [(0, (0.70, 0.78, 0.88)), (1, (0.90, 0.93, 0.97))])
    ctx.rectangle(-300, -300, W + 600, road_y + 300); ctx.set_source(vg); ctx.fill()
    for k in range(5):
        x = -100 + k * 300
        ctx.move_to(x - 120, road_y - 40); ctx.line_to(x, road_y - 300 - 60 * (k % 2)); ctx.line_to(x + 120, road_y - 40)
        ctx.close_path(); fill_ink(ctx, (0.55, 0.65, 0.60), 4)
        ctx.move_to(x - 40, road_y - 240 - 60 * (k % 2) + 40); ctx.line_to(x, road_y - 300 - 60 * (k % 2)); ctx.line_to(x + 40, road_y - 240 - 60 * (k % 2) + 40)
        ctx.close_path(); fill(ctx, SNOW)
    ctx.rectangle(-300, road_y - 40, W + 600, 40); fill_ink(ctx, SNOW, 4)
    ctx.rectangle(-300, road_y, W + 600, 1200); fill_ink(ctx, (0.62, 0.68, 0.76), 5)
    for k in range(6):   # placas de hielo
        ellipse(ctx, 80 + k * 200, road_y + 90 + 30 * (k % 2), 90, 14); fill(ctx, ICE, 0.8)
    if snowing:
        for k in range(40):
            q = (T * 0.25 + k * 0.137) % 1.0
            circle(ctx, (k * 97) % W + 20 * math.sin(T + k), -100 + 1400 * q, 6 + (k % 3) * 2); fill(ctx, WHITE, 0.9)


def car(ctx, x, y, s, col=(0.30, 0.55, 0.90), facing=1, tilt=0.0, people=0, mood="normal", T=0.0, spin=0.0):
    """Coche de perfil; y = suelo. people = cabezas dentro (1 conductora + niños detrás)."""
    ctx.save(); ctx.translate(x, y - 70 * s); ctx.scale(s * facing, s); ctx.rotate(tilt + spin)
    rrect(ctx, -200, -90, 400, 110, 40); fill_ink(ctx, col, 5)
    ctx.move_to(-110, -90); ctx.line_to(-60, -170); ctx.line_to(90, -170); ctx.line_to(140, -90); ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.move_to(-85, -95); ctx.line_to(-50, -150); ctx.line_to(20, -150); ctx.line_to(20, -95); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    ctx.move_to(40, -95); ctx.line_to(40, -150); ctx.line_to(80, -150); ctx.line_to(115, -95); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    if people:
        circle(ctx, 70, -118, 20); fill_ink(ctx, (0.98, 0.84, 0.70), 3)   # conductora
        ctx.arc(70, -124, 22, math.pi, 2 * math.pi); fill(ctx, (0.45, 0.25, 0.15))
        if mood == "shock":
            circle(ctx, 76, -110, 5); fill(ctx, INKC)
        for k in range(people - 1):
            circle(ctx, -60 + 38 * k, -112, 15); fill_ink(ctx, (0.98, 0.84, 0.70), 3)
    for wx in (-120, 120):
        circle(ctx, wx, 25, 45); fill_ink(ctx, RUB, 4); circle(ctx, wx, 25, 18); fill(ctx, (0.6, 0.6, 0.65))
    ellipse(ctx, 192, -50, 14, 20); fill(ctx, (1.0, 0.97, 0.75))
    ctx.restore()


def tread(ctx, x, y, s, sipes=1.0, open_=0.0, teeth=0.0, cols=3, rows=2):
    """Banda de rodadura vista de frente: bloques de goma con laminillas (sipes 0..1 = cuántas hay)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    bw, bh, gap = 170, 200, 40
    tw = cols * bw + (cols - 1) * gap; th = rows * bh + (rows - 1) * gap
    rrect(ctx, -tw / 2 - 30, -th / 2 - 30, tw + 60, th + 60, 30); fill_ink(ctx, (0.10, 0.10, 0.12), 5)
    n_sipes = 4
    for r in range(rows):
        for c in range(cols):
            bx = -tw / 2 + c * (bw + gap); by = -th / 2 + r * (bh + gap)
            rrect(ctx, bx, by, bw, bh, 18); fill_ink(ctx, RUB2, 4)
            ctx.move_to(bx + 14, by + 12); ctx.line_to(bx + bw - 14, by + 12); stroke(ctx, WHITE, 3, 0.15)
            ns = int(round(n_sipes * sipes))
            for k in range(ns):
                sx = bx + bw * (k + 1) / (n_sipes + 1)
                wdt = 5 + 14 * open_
                ctx.move_to(sx - 10, by + 22); ctx.line_to(sx + 10, by + bh * 0.35); ctx.line_to(sx - 10, by + bh * 0.65)
                ctx.line_to(sx + 10, by + bh - 22); stroke(ctx, (0.04, 0.04, 0.05), wdt)
    ctx.restore()


def press(ctx, x, y, s, down=0.0):
    """Prensa con moldes de láminas finas que baja sobre el bloque de goma."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-30, -700, 60, 300 + 260 * down); fill_ink(ctx, METAL, 4)
    yb = -400 + 260 * down
    rrect(ctx, -240, yb, 480, 80, 14); fill_ink(ctx, (0.95, 0.55, 0.20), 5)
    for k in range(5):
        ctx.rectangle(-180 + k * 90 - 5, yb + 80, 10, 90); fill_ink(ctx, METAL, 2)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico baja una prensa que marca cortes finos en un bloque gigante de neumático (acción en el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    factory_bg(ctx)
    ph = (T * 1.1) % 1.0
    down = math.sin(clamp(ph / 0.5) * math.pi)
    tread(ctx, 470, 980, 1.25, sipes=1.0, cols=2, rows=1)
    press(ctx, 470, 760, 1.25, down=0.55 * down)
    lev = 0.6 * down
    ctx.move_to(800, 900); ctx.line_to(800 + 160 * math.cos(-1.2 - lev), 900 + 160 * math.sin(-1.2 - lev)); stroke(ctx, INKC, 16)
    worker(ctx, 900, 880, 0.8, T, col=KID, k=1, mood="feliz", arm=0.6 + 0.4 * down, hat_kind="none")
    ctx.restore()


# 0.03 "This guy sliced thin cuts into every tire on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con cortes se para antes de la línea ✓ / liso se pasa patinando ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        winter_bg(ctx, T, road_y=1000)
        for half, ok in ((0, True), (1, False)):
            ctx.save(); ctx.rectangle(half * (W / 2 + 6), 0, W / 2 - 6, H); ctx.clip()
            cx = half * W / 2
            ctx.rectangle(cx + 330, 1000, 18, 260); fill(ctx, WHITE)   # línea de stop
            q = clamp((T - 1.65) / 0.9)
            if ok:
                car(ctx, cx + 210 - 60 * (1 - q), 1130, 0.55, col=(0.30, 0.55, 0.90), T=T)
            else:
                car(ctx, cx + 260 + 200 * q, 1130, 0.55, col=(0.30, 0.55, 0.90), T=T, spin=0.25 * q)
                for k in range(3):
                    ctx.move_to(cx + 120 + 200 * q - 40 * k, 1060 + 20 * k); ctx.line_to(cx + 40 + 200 * q - 40 * k, 1060 + 20 * k)
                    stroke(ctx, WHITE, 6, 0.8)
            ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        tread(ctx, 270, 620, 0.55, sipes=1.0, cols=2, rows=1)
        tread(ctx, 810, 620, 0.55, sipes=0.0, cols=2, rows=1)
        ctx.restore()
        check(ctx, 270, 860, 1.3, pop(lt, 1.80), ok=True)
        check(ctx, 810, 860, 1.3, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THE", ("TINY CUTS?", WHITE)], T, t_fin=2.8, size=100)


# 3.37 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S TIRES"), (800, RIV, "RIVAL TIRES")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
        for c in range(3):
            rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -620, 40, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST TIRE", W / 2, 300, pop(lt, 3.73 - 3.37), rgb=YELLOW, size=56)


# 4.87 "His boss sees the cuts. Kid, you're ruining the rubber."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    tread(ctx, 640, 900, 0.9, sipes=1.0, cols=2, rows=2)
    worker(ctx, 170, 960, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.83 else "normal", look=1)
    if T > 5.83:
        thumb_circle(ctx, 640, 900, 270, 260)
    ctx.restore()
    label(ctx, "BOSS", 170, 760, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE RUINING THE RUBBER!", W / 2, 330, pop(lt, 6.22 - 4.87), size=48)


# 7.67 "But the kid keeps slicing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    factory_bg(ctx)
    for k in range(3):
        tread(ctx, 330, 560 + k * 270, 0.42, sipes=1.0 if T > 8.32 + 0.3 * k else 0.0, cols=2, rows=1)
    worker(ctx, 860, 860, 0.85, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.16 "The other company makes smooth, solid tread blocks. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx)
    tread(ctx, 420, 900, 0.85, sipes=0.0, cols=2, rows=2)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 620, 620, 90 + 30 * tw, 1.0)
    worker(ctx, 920, 900, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 11.93:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1280, 100, pop(lt, 11.93 - 9.16 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL TIRES", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SMOOTH & SOLID", W / 2, 420, pop(lt, 10.27 - 9.16), rgb=YELLOW, size=52)


# 12.68 "Then winter comes."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    winter_bg(ctx, T)
    ctx.restore()
    label(ctx, "WINTER", W / 2, 330, pop(lt, 13.11 - 12.68), rgb=(0.45, 0.70, 1.0), size=66)


# 13.91 "Day one, a little slide at a stop sign. Week one, cars spinning on every hill. By January, a mom is sliding
#        toward an intersection with her kids in the back seat."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.86 else (1 if T < 18.00 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    if stage == 0:
        winter_bg(ctx, T)
        ctx.rectangle(820, 1150, 22, 260); fill(ctx, WHITE)
        ctx.rectangle(880, 650, 18, 500); fill_ink(ctx, METAL, 3)
        ctx.save(); ctx.translate(889, 620)
        ctx.new_path()
        for k in range(8):
            a = math.pi / 8 + k * math.pi / 4
            ctx.line_to(80 * math.cos(a), 80 * math.sin(a))
        ctx.close_path(); fill_ink(ctx, RED, 5)
        text(ctx, "STOP", 0, 14, 40, WHITE, shadow=False)
        ctx.restore()
        q = clamp((T - 14.5) / 1.0)
        car(ctx, 450 + 380 * q, 1250, 0.8, col=(0.85, 0.75, 0.30), T=T, spin=0.08 * q)
    elif stage == 1:
        ctx.save(); ctx.translate(W / 2, 950); ctx.rotate(-0.25); ctx.translate(-W / 2, -950)
        winter_bg(ctx, T)
        ctx.restore()
        car(ctx, 520, 1200, 0.8, col=(0.55, 0.75, 0.45), T=T, tilt=-0.25, spin=0.2 * math.sin(T * 6))
        for k in range(3):
            q = (T * 3 + k / 3) % 1.0
            circle(ctx, 360 - 40 * q, 1220 + 30 * q, 20 * (1 - q)); fill(ctx, WHITE, 0.8)
    else:
        winter_bg(ctx, T)
        ctx.rectangle(820, 1150, 900, 260); fill(ctx, (0.55, 0.60, 0.68))   # cruce
        for k in range(4):
            ctx.rectangle(840, 1170 + 60 * k, 80, 30); fill(ctx, WHITE)
        q = clamp((T - 19.4) / 2.2)
        car(ctx, 380 + 260 * q, 1260, 0.95, col=(0.80, 0.35, 0.55), T=T, people=3,
            mood="shock" if T > 19.43 else "normal", spin=0.12 * math.sin(T * 5) * q)
        for k in range(3):
            ctx.move_to(180 + 260 * q - 50 * k, 1130 + 30 * k); ctx.line_to(60 + 260 * q - 50 * k, 1130 + 30 * k)
            stroke(ctx, WHITE, 8, 0.8)
        car(ctx, 1000, 1260, 0.7, col=(0.40, 0.40, 0.45), facing=-1, T=T)
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "JANUARY")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S TIRES", step, col=RED)
    if stage == 0 and T > 14.72:
        label(ctx, "SLIDE", W / 2, 1290, pop(lt, 14.72 - 13.91), rgb=RED, size=58)
    if stage == 1 and T > 16.79:
        label(ctx, "SPINNING", W / 2, 1290, pop(lt, 16.79 - 13.91), rgb=RED, size=58)
    if stage == 2 and T > 20.93:
        label(ctx, "KIDS IN THE BACK", W / 2, 1290, pop(lt, 20.93 - 13.91), rgb=RED, size=58)


# 22.01 "His boss checks the kid's tires. Stopped right on the line."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    winter_bg(ctx, T)
    ctx.rectangle(820, 1150, 22, 260); fill(ctx, WHITE)
    q = ease(clamp((T - 22.5) / 1.2))
    car(ctx, 320 + 330 * q, 1260, 0.95, col=(0.30, 0.55, 0.90), T=T, people=3, mood="feliz")
    worker(ctx, 960, 920, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 23.69 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S TIRES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 23.69:
        label(ctx, "STOPPED", W / 2, 1290, pop(lt, 23.69 - 22.01), rgb=OKG, size=62)


# 25.03 "You see, on ice, a smooth block of rubber just skates on top."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, -100, 1000, W + 200, 200, 20); fill_ink(ctx, ICE, 5)
    for k in range(8):
        ctx.move_to(60 + 140 * k, 1030); ctx.line_to(120 + 140 * k, 1060); stroke(ctx, WHITE, 4, 0.7)
    q = ((T - 25.0) * 0.6) % 1.0
    bx = 120 + 700 * q
    rrect(ctx, bx, 780, 340, 220, 24); fill_ink(ctx, RUB2, 6)
    for k in range(3):
        ctx.move_to(bx - 30 - 50 * k, 840 + 50 * k); ctx.line_to(bx - 130 - 50 * k, 840 + 50 * k); stroke(ctx, WHITE, 7, 0.7)
    ctx.restore()
    label(ctx, "SMOOTH RUBBER", W / 2, 330, pop(lt, 26.18 - 25.03), rgb=YELLOW, size=56)
    if T > 27.43:
        label(ctx, "SKATES", W / 2, 1290, pop(lt, 27.43 - 25.03), rgb=RED, size=62)


# 28.24 "But those thin slits open up as the tire rolls, and every edge bites into the snow and ice, like hundreds of
#        tiny claws."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, -100, 1000, W + 200, 200, 20); fill_ink(ctx, ICE, 5)
    op = clamp((T - 29.3) / 0.6)
    # trozo de neumático rodando sobre el hielo (centro arriba): las laminillas se abren en abanico al apoyar
    cx, cy, R = W / 2, -150, 1150
    ctx.arc(cx, cy, R, math.pi * 0.30, math.pi * 0.70); ctx.arc_negative(cx, cy, R - 320, math.pi * 0.70, math.pi * 0.30)
    ctx.close_path(); fill_ink(ctx, RUB2, 6)
    for k in range(9):
        a = math.pi * (0.34 + 0.04 * k)
        w = 0.004 + 0.010 * op
        ctx.move_to(cx + R * math.cos(a - w), cy + R * math.sin(a - w)); ctx.line_to(cx + (R - 170) * math.cos(a), cy + (R - 170) * math.sin(a))
        ctx.line_to(cx + R * math.cos(a + w), cy + R * math.sin(a + w)); ctx.close_path(); fill(ctx, (0.04, 0.04, 0.05))
        if T > 31.6:   # bordes que muerden el hielo
            bite = clamp((T - 31.6 - 0.05 * k) / 0.3)
            ex, ey = cx + R * math.cos(a + w), cy + R * math.sin(a + w)
            ctx.move_to(ex - 16, ey - 6); ctx.line_to(ex - 2, ey + 46 * bite); ctx.line_to(ex + 14, ey - 6); ctx.close_path()
            fill_ink(ctx, RUB2, 3)
            if bite > 0.5:
                for j in range(2):
                    circle(ctx, ex + 22 - 44 * j, ey + 24, 7); fill(ctx, WHITE, 0.95)
    ctx.restore()
    label(ctx, "SLITS OPEN UP", W / 2, 330, pop(lt, 29.38 - 28.24), rgb=YELLOW, size=56)
    if T > 31.76:
        label(ctx, "EDGES BITE", W / 2, 1290, pop(lt, 31.76 - 28.24), rgb=OKG, size=62)


# 34.76 "Like the spikes on a soccer cleat."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.rectangle(-100, 1050, W + 200, 400); fill_ink(ctx, (0.35, 0.65, 0.30), 5)
    for k in range(30):
        x = k * 40
        ctx.move_to(x, 1050); ctx.line_to(x + 10, 1015); stroke(ctx, (0.25, 0.55, 0.22), 5)
    dig = clamp((T - 35.05) / 0.4)
    ctx.save(); ctx.translate(W / 2, 900 + 40 * dig)
    ctx.move_to(-330, 80); ctx.curve_to(-340, -60, -200, -120, -60, -110); ctx.line_to(60, -260); ctx.line_to(200, -260)
    ctx.line_to(220, -100); ctx.curve_to(330, -80, 360, 20, 340, 80); ctx.close_path(); fill_ink(ctx, (0.95, 0.30, 0.30), 6)
    ctx.rectangle(-340, 70, 690, 30); fill_ink(ctx, (0.15, 0.15, 0.17), 4)
    for k in range(6):
        ctx.move_to(-280 + 110 * k - 16, 100); ctx.line_to(-280 + 110 * k, 160); ctx.line_to(-280 + 110 * k + 16, 100); ctx.close_path()
        fill_ink(ctx, (0.15, 0.15, 0.17), 3)
    ctx.restore()
    ctx.restore()
    label(ctx, "SOCCER CLEAT", W / 2, 330, pop(lt, 35.05 - 34.76), rgb=YELLOW, size=56)


# 36.16 "In other words, the cuts weren't damage. They were teeth."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    factory_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    tread(ctx, W / 2, 920, 1.0, sipes=1.0, open_=0.6 if T > 38.47 else 0.0, cols=2, rows=2)
    ctx.restore()
    if T < 38.20:
        stamp(ctx, "DAMAGE?", W / 2, 330, (T - 37.99) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "TEETH", W / 2, 330, (T - 38.47) / 0.25, col=OKG, size=130)


# 39.00 "That's why tires have those tiny slits."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    winter_bg(ctx, T, snowing=False)
    ctx.restore()
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    tread(ctx, W / 2, 820, 0.85, sipes=1.0, cols=2, rows=2)
    if T > 40.16:
        thumb_circle(ctx, W / 2, 820, 330, 290)
    ctx.restore()
    label(ctx, "YOUR TIRES", W / 2, 300, pop(lt, 39.33 - 39.00), rgb=YELLOW, size=58)


# 40.81 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.37, e2), (4.87, e3), (7.67, e4), (9.16, e5), (12.68, e6), (13.91, e7), (22.01, e8),
           (25.03, e9), (28.24, e10), (34.76, e11), (36.16, e12), (39.00, e13), (40.81, e14)]

SFX = [(0.45, "thud"), (1.35, "thud"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.33, "whoosh"), (3.73, "pop"), (4.83, "whoosh"), (5.83, "tick"), (6.22, "drum"), (7.63, "whoosh"),
       (8.32, "thud"), (8.62, "thud"), (8.92, "thud"), (9.12, "whoosh"), (10.27, "pop"), (11.93, "pop"),
       (12.64, "whoosh"), (13.11, "bell"), (13.87, "whoosh"), (14.72, "tick"), (15.86, "tick"), (16.79, "thud"),
       (18.00, "tick"), (19.43, "drum"), (21.97, "whoosh"), (23.69, "ding"), (24.99, "whoosh"), (27.43, "thud"),
       (28.2, "whoosh"), (29.38, "pop"), (31.76, "crack"), (34.72, "whoosh"), (35.05, "thud"),
       (37.99, "thud"), (38.47, "thud"), (38.96, "whoosh"), (40.16, "pop"), (40.77, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    factory_bg(ctx, floor_y=1650)
    tread(ctx, W / 2, 1100, 1.6, sipes=1.0, open_=0.3, cols=2, rows=2)
    thumb_circle(ctx, W / 2 - 168, 930, 200, 210)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("TINY CUTS?", WHITE)], y=260, size=160)
