"""v51 (EN) formato «historia»: por qué echan sal en las carreteras heladas
(siempre hay una capa finísima de agua sobre el hielo; la sal se disuelve en ella y el agua salada necesita
mucho más frío para congelarse (descenso crioscópico), así que el hielo no se rehace; como el mar, que no se hiela
cuando los lagos sí)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.23, 34.57)   # "You see" -> "freeze over."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ICE = (0.80, 0.93, 1.0)
ASPH = (0.22, 0.22, 0.27)
SNOW = (0.96, 0.97, 1.0)
SALTC = (1.0, 1.0, 1.0)
WATERC = (0.30, 0.60, 1.0)


def snowy_ground(ctx, y, P):
    ctx.rectangle(-200, y, W + 400, 1200); fill_ink(ctx, SNOW, 5)


def mountains(ctx, y):
    for x0, h, c in ((-100, 520, (0.62, 0.66, 0.78)), (380, 640, (0.55, 0.60, 0.74)), (800, 480, (0.62, 0.66, 0.78))):
        ctx.move_to(x0, y); ctx.line_to(x0 + 300, y - h); ctx.line_to(x0 + 600, y); ctx.close_path(); fill_ink(ctx, c, 4)
        ctx.move_to(x0 + 230, y - h + 120); ctx.line_to(x0 + 300, y - h); ctx.line_to(x0 + 370, y - h + 120); ctx.close_path(); fill(ctx, SNOW)


def road(ctx, y0, y1, icy=0.0, wet=0.0):
    """Carretera en perspectiva de y0 (horizonte) a y1 (abajo)."""
    ctx.move_to(W / 2 - 60, y0); ctx.line_to(W / 2 + 60, y0); ctx.line_to(W + 150, y1); ctx.line_to(-150, y1); ctx.close_path()
    col = mix(mix(ASPH, (0.10, 0.12, 0.18), wet), ICE, icy)
    fill_ink(ctx, col, 5)
    if icy > 0.3:
        for k in range(4):
            yy = y0 + (y1 - y0) * (0.25 + 0.18 * k)
            ctx.move_to(W / 2 - 80 - 120 * k, yy); ctx.line_to(W / 2 - 20 - 60 * k, yy + 30); stroke(ctx, WHITE, 6)
    for k in range(5):
        a = (k + 0.3) / 5; b = (k + 0.6) / 5
        ctx.move_to(W / 2 - 6 - 10 * a, y0 + (y1 - y0) * a ** 1.3); ctx.line_to(W / 2 + 6 + 10 * a, y0 + (y1 - y0) * a ** 1.3)
        ctx.line_to(W / 2 + 10 + 20 * b, y0 + (y1 - y0) * b ** 1.3); ctx.line_to(W / 2 - 10 - 20 * b, y0 + (y1 - y0) * b ** 1.3); ctx.close_path()
        fill(ctx, (1.0, 0.85, 0.2), 0.9 * (1 - icy))


def car(ctx, x, y, s, rot=0.0, col=(0.95, 0.65, 0.20)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 70, 170, 18, 0.35)
    rrect(ctx, -170, -20, 340, 90, 30); fill_ink(ctx, col, 5)
    ctx.move_to(-100, -20); ctx.line_to(-60, -90); ctx.line_to(70, -90); ctx.line_to(110, -20); ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.move_to(-80, -26); ctx.line_to(-52, -78); ctx.line_to(0, -78); ctx.line_to(0, -26); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    ctx.move_to(12, -26); ctx.line_to(12, -78); ctx.line_to(62, -78); ctx.line_to(90, -26); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    for sx in (-1, 1):
        circle(ctx, sx * 105, 70, 40); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
        circle(ctx, sx * 105, 70, 16); fill(ctx, (0.7, 0.7, 0.75))
    ctx.restore()


def truck(ctx, x, y, s, col, label_txt=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 90, 220, 20, 0.35)
    rrect(ctx, -220, -160, 300, 220, 16); fill_ink(ctx, col, 5)
    ctx.move_to(-230, -120); ctx.line_to(-330, 40); ctx.line_to(-230, 40); ctx.close_path(); fill_ink(ctx, (0.75, 0.75, 0.80), 4)  # pala
    rrect(ctx, 90, -110, 140, 170, 16); fill_ink(ctx, mix(col, WHITE, 0.2), 5)
    rrect(ctx, 120, -90, 80, 60, 8); fill(ctx, (0.75, 0.88, 1.0))
    for sx in (-130, 0, 160):
        circle(ctx, sx, 70, 42); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
    if label_txt:
        text(ctx, label_txt, -70, -60, 44, WHITE, shadow=False)
    ctx.restore()


def bucket(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-80, -90); ctx.line_to(80, -90); ctx.line_to(60, 90); ctx.line_to(-60, 90); ctx.close_path(); fill_ink(ctx, (0.30, 0.55, 0.85), 5)
    ellipse(ctx, 0, -90, 80, 20); fill_ink(ctx, SALTC, 4)
    text(ctx, "SALT", 0, 10, 40, WHITE, shadow=False)
    ctx.restore()


def grains(ctx, x0, y0, T, n=14, spread=380, a=1.0, seed=0):
    for j in range(n):
        q = (T * 1.6 + j / n + seed * 0.13) % 1.0
        x = x0 - spread * q * (0.6 + 0.4 * math.sin(j * 1.7 + seed))
        y = y0 - 120 * q + 520 * q * q
        ctx.rectangle(x - 13, y - 13, 26, 26); fill_ink(ctx, SALTC, 3, a)


def thermo(ctx, x, y, s, level, col=RED, label_txt=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -30, -300, 60, 330, 30); fill_ink(ctx, WHITE, 5)
    circle(ctx, 0, 50, 55); fill_ink(ctx, col, 5)
    h = 280 * clamp(level)
    rrect(ctx, -14, 20 - h, 28, h + 20, 14); fill(ctx, col)
    ctx.restore()
    if label_txt:
        label(ctx, label_txt, x, y + 140 * s, 1.0, rgb=col, size=40)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico lanza sal desde un cubo sobre la carretera helada (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); mountains(ctx, 760); snowy_ground(ctx, 760, P)
    road(ctx, 760, 1500, icy=1.0)
    sw = math.sin(T * 5)
    worker(ctx, 840, 700, 1.15, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    bucket(ctx, 700, 930, 0.9, rot=-0.6 - 0.25 * sw)
    grains(ctx, 640, 880, T, n=18, spread=420)
    ctx.restore()


# 0.03 "This guy threw salt all over a frozen road on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: carretera con sal (mojada) ✓ / helada, coche girando ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        snowy_ground(ctx, 760, P); ctx.restore()
        ctx.rectangle(60, 860, 440, 420); fill_ink(ctx, (0.12, 0.13, 0.18), 5)
        ctx.rectangle(580, 860, 440, 420); fill_ink(ctx, ICE, 5)
        car(ctx, 280, 1100, 0.9)
        car(ctx, 800, 1100, 0.9, rot=(T - 1.7) * 4)
        check(ctx, 280, 640, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 640, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO THEY SALT", ("ICY ROADS?", WHITE)], T, t_fin=2.8, size=100)


# 3.48 "See, two crews are racing to keep a mountain road open."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); mountains(ctx, 860); snowy_ground(ctx, 860, P)
    road(ctx, 860, 1500, icy=0.8)
    truck(ctx, 300, 1150, 0.75, KID, "KID")
    truck(ctx, 800, 1150, 0.75, RIV, "RIVAL")
    ctx.restore()
    label(ctx, "MOUNTAIN ROAD", W / 2, 300, pop(lt, 5.25 - 3.48), rgb=YELLOW, size=56)


# 6.26 "His boss sees the salt. Kid, this isn't a french fry."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); snowy_ground(ctx, 900, P)
    road(ctx, 900, 1500, icy=1.0)
    for j in range(40):
        x = 420 + 380 * math.sin(j * 2.3); y = 1050 + 180 * math.cos(j * 1.7)
        ctx.rectangle(x - 12, y - 12, 24, 24); fill_ink(ctx, SALTC, 3)
    worker(ctx, 180, 680, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.3 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 180, 480, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 7.3:
        label(ctx, "SALT?!", 620, 1240, pop(lt, 7.3 - 6.26), rgb=RED, size=50)
    bubble(ctx, "KID, THIS ISN'T A FRENCH FRY!", W / 2, 330, pop(lt, 7.72 - 6.26), size=44)


# 9.25 "But the kid keeps throwing."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); mountains(ctx, 760); snowy_ground(ctx, 760, P)
    road(ctx, 760, 1500, icy=1.0 - 0.6 * clamp((T - 9.3) / 1.3))
    worker(ctx, 860, 700, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    bucket(ctx, 730, 900, 0.8, rot=-0.6 - 0.3 * math.sin(T * 6))
    grains(ctx, 680, 860, T, n=18, spread=460, seed=2)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.69 "The other crew scrapes the ice perfectly smooth. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); mountains(ctx, 760); snowy_ground(ctx, 760, P)
    road(ctx, 760, 1500, icy=1.0)
    for k in range(3):   # brillos de hielo pulido
        x = 300 + 240 * k; y = 1050 + 80 * (k % 2)
        a = 0.5 + 0.5 * math.sin(T * 4 + k)
        ctx.move_to(x - 40, y); ctx.line_to(x + 40, y); stroke(ctx, WHITE, 6); ctx.move_to(x, y - 40); ctx.line_to(x, y + 40); stroke(ctx, WHITE, 6)
    truck(ctx, 700 - 150 * clamp((T - 10.7) / 2.5), 1000, 0.7, RIV, "RIVAL")
    if T > 13.14:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 640, 100, pop(lt, 13.2 - 10.69 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECTLY SMOOTH", W / 2, 440, pop(lt, 12.17 - 10.69), rgb=YELLOW, size=50)


# 14.52 "Then the night gets colder. Car one, a little slide. Car ten, a full spin.
#        By midnight, the smooth road is a skating rink."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 15.81 else (1 if T < 17.24 else (2 if T < 18.99 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P, sun=False); mountains(ctx, 760); snowy_ground(ctx, 760, P)
    road(ctx, 760, 1500, icy=1.0)
    if stage == 0:
        thermo(ctx, 540, 1000, 1.0, 0.6 - 0.45 * clamp((T - 14.6) / 1.1), col=(0.35, 0.60, 1.0))
    elif stage == 1:
        q = clamp((T - 15.9) / 1.2)
        car(ctx, 300 + 400 * q, 1150, 0.9, rot=0.25 * math.sin(q * 6))
    elif stage == 2:
        car(ctx, 540, 1150, 0.9, rot=(T - 17.24) * 5)
        for k in range(3):
            ctx.arc(540, 1150, 220 + 30 * k, (T * 3 + k) % 6.28, (T * 3 + k) % 6.28 + 1.2); stroke(ctx, WHITE, 6)
    else:
        for k in range(3):
            car(ctx, 220 + 320 * k, 1120 + 60 * (k % 2), 0.6, rot=0.6 * math.sin(k * 2.1 + 1))
        icon(ctx, "⛸️", 540, 900, 160, pop(lt, 19.6 - 14.52))
    ctx.restore()
    step = ("COLDER", "CAR 1", "CAR 10", "NIGHT")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S ROAD", step, col=RED)


# 21.42 "His boss checks the kid's road. Wet. Dark. Safe."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P, sun=False); mountains(ctx, 760); snowy_ground(ctx, 760, P)
    road(ctx, 760, 1500, icy=0.0, wet=0.6)
    q = clamp((T - 21.5) / 2.6)
    car(ctx, 250 + 550 * q, 1180, 0.85)
    worker(ctx, 130, 720, 0.8, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 22.9 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S ROAD", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "WET", 330, 600, pop(lt, 22.88 - 21.42), rgb=OKG, size=50)
    label(ctx, "DARK", 560, 520, pop(lt, 23.30 - 21.42), rgb=OKG, size=50)
    label(ctx, "SAFE", 790, 600, pop(lt, 23.96 - 21.42), rgb=OKG, size=50)


# 24.23 "You see, there's always a thin layer of water on top of ice. Salt dissolves into it,
#        and salty water has to get way colder before it can freeze."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    if T < 28.84:
        rrect(ctx, 120, 900, 840, 320, 20); fill_ink(ctx, ICE, 5)              # bloque de hielo
        a = pop(lt, 25.54 - 24.23)
        ctx.rectangle(130, 860, 820, 40); fill(ctx, WATERC, 0.85 * a)
        label(ctx, "THIN LAYER OF WATER", W / 2, 760, a, rgb=WATERC, size=48)
        label(ctx, "ICE", W / 2, 1060, 1.0, rgb=(0.35, 0.60, 1.0), size=56)
        if T > 27.41:
            for j in range(10):
                q = clamp((T - 27.41 - j * 0.06) / 0.6)
                x = 200 + j * 75
                if q < 1:
                    ctx.rectangle(x - 10, 600 + 260 * q - 10, 20, 20); fill_ink(ctx, SALTC, 2)
                else:
                    circle(ctx, x, 880, 10 + 18 * clamp((T - 28.2) / 0.5)); fill(ctx, WHITE, 0.6)
            label(ctx, "SALT", W / 2, 320, pop(lt, 27.41 - 24.23), rgb=WHITE, size=60)
    else:
        thermo(ctx, 340, 1000, 1.25, 0.55, col=(0.35, 0.60, 1.0), label_txt="WATER")
        thermo(ctx, 740, 1000, 1.25, 0.55 - 0.4 * clamp((T - 30.0) / 0.9), col=WHITE, label_txt="SALTY WATER")
        label(ctx, "FREEZES AT", W / 2, 320, pop(lt, 31.55 - 24.23), rgb=YELLOW, size=54)
        if T > 30.36:
            arrow(ctx, 880, 650, 880, 900, clamp((T - 30.36) / 0.3), rgb=YELLOW, w=14)
            label(ctx, "WAY COLDER", 880, 560, pop(lt, 30.36 - 24.23), rgb=YELLOW, size=44)


# 31.81 "Like the ocean, which stays liquid on days when the lakes freeze over."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    # mar (izquierda) con olas
    ctx.rectangle(60, 800, 450, 440); fill_ink(ctx, (0.15, 0.40, 0.75), 5)
    for k in range(4):
        y = 870 + 90 * k
        ctx.move_to(80, y)
        for i in range(8):
            ctx.line_to(80 + i * 55, y + 14 * math.sin(T * 4 + i + k))
        stroke(ctx, WHITE, 5)
    label(ctx, "OCEAN", 285, 720, pop(lt, 32.08 - 31.81), rgb=(0.45, 0.70, 1.0), size=48)
    # lago helado (derecha)
    ctx.rectangle(570, 800, 450, 440); fill_ink(ctx, ICE, 5)
    for k in range(3):
        ctx.move_to(620 + 120 * k, 900 + 80 * k); ctx.line_to(700 + 120 * k, 940 + 80 * k); stroke(ctx, WHITE, 6)
    a = pop(lt, 33.73 - 31.81)
    label(ctx, "LAKE", 795, 720, a, rgb=WHITE, size=48)
    check(ctx, 285, 450, 1.5, pop(lt, 32.84 - 31.81), ok=True)
    if T > 34.03:
        text(ctx, "FROZEN", 795, 1020, 56, (0.35, 0.60, 1.0))


# 34.57 "In other words, the salt wasn't seasoning. It was a shield."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    snowy_ground(ctx, 800, P); road(ctx, 800, 1500, wet=0.6)
    if T > 37.0:   # escudo sobre la carretera
        a = clamp((T - 37.0) / 0.3)
        ctx.move_to(W / 2, 820); ctx.line_to(W / 2 + 170, 880); ctx.line_to(W / 2 + 150, 1080); ctx.line_to(W / 2, 1180)
        ctx.line_to(W / 2 - 150, 1080); ctx.line_to(W / 2 - 170, 880); ctx.close_path(); fill_ink(ctx, (0.35, 0.60, 1.0), 6, a)
        ctx.move_to(W / 2 - 70, 1000); ctx.line_to(W / 2 - 15, 1060); ctx.line_to(W / 2 + 80, 940); stroke(ctx, WHITE, 18)
    ctx.restore()
    if T < 36.95:
        stamp(ctx, "SEASONING?", W / 2, 330, (T - 36.34) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "SHIELD", W / 2, 330, (T - 37.30) / 0.25, col=OKG, size=130)


# 37.77 "That's why the trucks on your street throw salt before a storm."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); snowy_ground(ctx, 900, P)
    for k in range(3):
        house2(ctx, 160 + 380 * k, 900, 0.8)
    road(ctx, 900, 1500, icy=0.2)
    q = clamp((T - 37.8) / 3.0)
    truck(ctx, 250 + 500 * q, 1180, 0.75, (0.95, 0.60, 0.15), "SALT")
    grains(ctx, 250 + 500 * q - 120, 1140, T, n=16, spread=300, seed=4)
    ctx.restore()
    label(ctx, "YOUR STREET", W / 2, 300, pop(lt, 38.95 - 37.77), rgb=YELLOW, size=54)
    if T > 39.48:
        icon(ctx, "🌨️", 860, 520, 140, pop(lt, 40.0 - 37.77))


# 40.98 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.48, e2), (6.26, e3), (9.25, e4), (10.69, e5), (14.52, e6), (21.42, e7), (24.23, e8),
           (31.81, e9), (34.57, e10), (37.77, e11), (40.98, e12)]

SFX = [(0.2, "squish"), (0.9, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "crack"), (3.45, "whoosh"), (5.25, "pop"),
       (7.3, "tick"), (7.72, "drum"), (9.5, "squish"), (10.0, "squish"), (10.65, "whoosh"), (12.17, "pop"), (13.2, "pop"),
       (14.5, "whoosh"), (16.0, "squish"), (17.3, "crack"), (19.6, "thud"), (21.4, "whoosh"), (22.88, "ding"),
       (23.30, "ding"), (23.96, "ding"), (24.2, "whoosh"), (25.54, "pop"), (27.6, "squish"), (28.8, "whoosh"),
       (30.36, "rise"), (31.8, "whoosh"), (32.84, "ding"), (34.03, "crack"), (34.5, "thud"), (36.34, "thud"),
       (37.30, "thud"), (37.75, "whoosh"), (40.0, "pop"), (40.95, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); mountains(ctx, 860); snowy_ground(ctx, 860, P)
    road(ctx, 860, 1900, icy=1.0)
    bucket(ctx, W / 2, 1200, 2.0, rot=-0.5)
    grains(ctx, W / 2 - 150, 1050, 0.3, n=20, spread=420)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY SALT", ("THE ROAD?", WHITE)], y=260, size=165)
