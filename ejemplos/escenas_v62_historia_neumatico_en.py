"""v62 (EN) formato «historia»: por qué los neumáticos nuevos tienen «pelos» de goma
(el molde está lleno de aire; cuando la goma caliente entra, el aire necesita salir o queda atrapado y deja burbujas
y huecos en la banda; los agujeritos de ventilación del molde dejan salir el aire y la goma que se cuela por ellos
forma los pelitos: «vent spews»)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.81, 34.11)   # "You see" -> "screen protector."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
RUB = (0.14, 0.14, 0.17)
RUB_L = (0.30, 0.30, 0.34)
STEEL = (0.70, 0.72, 0.78)
STEEL_D = (0.50, 0.52, 0.58)
AIR = (0.55, 0.80, 1.0)
FLOOR = (0.42, 0.44, 0.50)


def tire(ctx, x, y, s, hairs=0.0, bald=0.0, bubbles=0.0, chunks=0.0, spin=0.0):
    """Neumático visto de lado."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(spin)
    soft_shadow(ctx, 0, 350, 300, 30, 0.3)
    circle(ctx, 0, 0, 330); fill_ink(ctx, RUB, 6)
    n = 28
    for i in range(n):
        a = i * 2 * math.pi / n
        if bald > 0 and -0.9 < a - 4.2 < 0.9 * bald + 0.1:
            continue
        if chunks > 0 and i % 5 == 2:
            continue
        ctx.save(); ctx.rotate(a)
        rrect(ctx, -22, -352, 44, 40, 6); fill_ink(ctx, RUB, 4)
        if hairs > 0:
            for j in (-12, 12):
                ctx.move_to(j, -352); ctx.line_to(j + 4, -352 - 30 * hairs); stroke(ctx, RUB_L, 4)
        ctx.restore()
    if bald > 0:
        ctx.arc(0, 0, 320, 4.2 - 0.9, 4.2 + 0.9 * bald); stroke(ctx, RUB_L, 18)
    circle(ctx, 0, 0, 200); fill_ink(ctx, RUB_L, 5)
    circle(ctx, 0, 0, 170); fill_ink(ctx, STEEL, 5)
    for i in range(5):
        a = i * 2 * math.pi / 5
        circle(ctx, 70 * math.cos(a), 70 * math.sin(a), 16); fill(ctx, STEEL_D)
    circle(ctx, 0, 0, 30); fill_ink(ctx, STEEL_D, 4)
    if bubbles > 0:
        for (bx, by, br) in ((-230, 80, 40), (180, -200, 34), (220, 150, 44), (-120, -250, 30)):
            circle(ctx, bx, by, br * bubbles); fill_ink(ctx, RUB_L, 4)
            circle(ctx, bx - br * 0.3, by - br * 0.3, br * 0.25 * bubbles); fill(ctx, WHITE, 0.4)
    ctx.restore()


def mold(ctx, x, y, s, holes=1.0):
    """Molde de acero (anillo) visto de lado; holes 0..1 = agujeritos de ventilación hechos."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 400, 360, 30, 0.3)
    circle(ctx, 0, 0, 390); fill_ink(ctx, STEEL, 7)
    circle(ctx, 0, 0, 300); fill_ink(ctx, (0.20, 0.20, 0.24), 5)      # hueco del neumático
    for i in range(28):                                                # dientes que dibujan la banda
        a = i * 2 * math.pi / 28
        ctx.save(); ctx.rotate(a); rrect(ctx, -14, -300, 28, 34, 4); fill(ctx, STEEL_D); ctx.restore()
    circle(ctx, 0, 0, 140); fill_ink(ctx, STEEL, 5)
    circle(ctx, 0, 0, 40); fill_ink(ctx, STEEL_D, 4)
    nh = int(16 * holes)
    for i in range(nh):
        a = -2.4 + i * 0.32
        circle(ctx, 345 * math.cos(a), 345 * math.sin(a), 10); fill(ctx, INKC)
    ctx.restore()


def awl(ctx, x, y, s, rot):
    """Punzón gigante; (x, y) = punta."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-12, -220); ctx.line_to(12, -220); ctx.close_path(); fill_ink(ctx, STEEL, 4)
    rrect(ctx, -40, -400, 80, 190, 30); fill_ink(ctx, (0.95, 0.65, 0.15), 5)
    ctx.restore()


def floor(ctx, y):
    ctx.rectangle(-200, y, W + 400, 900); fill_ink(ctx, FLOOR, 5)
    for k in range(8):
        ctx.move_to(-100 + k * 180, y); ctx.line_to(-300 + k * 220, y + 700); stroke(ctx, mix(FLOOR, WHITE, 0.15), 4)


def factory_bg(ctx, T, P):
    sky(ctx, T, P, sun=False)
    ctx.rectangle(-200, 300, W + 400, 1100); fill(ctx, (0.80, 0.80, 0.84))
    for k in range(6):
        rrect(ctx, 40 + k * 180, 400, 120, 160, 10); fill_ink(ctx, (0.75, 0.88, 1.0), 4)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico clava un punzón gigante en el molde del neumático (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1330)
    mold(ctx, 430, 930, 1.0, holes=1.0)
    ph = 1 - abs((T * 1.8) % 2 - 1)
    a = -0.85                                   # punto de la esquina superior derecha del molde
    tx, ty = 430 + 345 * math.cos(a), 930 + 345 * math.sin(a)
    d = 120 * ph
    awl(ctx, tx + d * 0.6, ty - d * 0.8, 1.25, rot=0.65)
    if ph < 0.15:
        for j in range(6):
            b = j * 1.05
            ctx.move_to(tx + 40 * math.cos(b), ty + 40 * math.sin(b)); ctx.line_to(tx + 90 * math.cos(b), ty + 90 * math.sin(b))
            stroke(ctx, YELLOW, 7)
    worker(ctx, 920, 760, 1.15, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(850, 900); ctx.line_to(tx + d * 0.6 + 200, ty - d * 0.8 - 220); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy poked tiny holes in his tire mold on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con agujeros sale perfecto (con pelitos) ✓ / sin agujeros, burbujas y calvas ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        factory_bg(ctx, T, P); floor(ctx, 1330); ctx.restore()
        tire(ctx, 280, 1000, 0.68, hairs=1.0)
        tire(ctx, 800, 1000, 0.68, bald=1.0, bubbles=1.0, chunks=1.0)
        check(ctx, 280, 600, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 600, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO NEW TIRES", ("HAVE HAIRS?", WHITE)], T, t_fin=2.7, size=96)


def plant(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-230, -380, 460, 380); fill_ink(ctx, (0.88, 0.86, 0.82), 5)
    for k in range(3):
        ctx.move_to(-230 + k * 153, -380); ctx.line_to(-230 + k * 153 + 76, -470); ctx.line_to(-230 + (k + 1) * 153, -380); ctx.close_path()
        fill_ink(ctx, (0.75, 0.74, 0.72), 4)
    rrect(ctx, 150, -600, 50, 220, 6); fill_ink(ctx, (0.6, 0.6, 0.62), 4)
    rrect(ctx, -120, -170, 240, 170, 8); fill_ink(ctx, col, 4)
    tire(ctx, -20, -250, 0.16)
    rrect(ctx, -200, -540 + 40, 340, 64, 14); fill_ink(ctx, col, 4)
    text(ctx, name, -30, -468 + 40, 36, WHITE, shadow=False)
    ctx.restore()


# 3.57 "See, two factories are racing to make the perfect tire."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.55, 0.55, 0.58))
    plant(ctx, 280, 1200, 0.95, KID, "KID'S FACTORY")
    plant(ctx, 800, 1200, 0.95, RIV, "RIVAL FACTORY")
    ctx.restore()
    label(ctx, "KID'S FACTORY", 280, 560, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=42)
    label(ctx, "RIVAL FACTORY", 800, 560, pop(lt, 0.35), rgb=RED, size=42)
    label(ctx, "PERFECT TIRE", W / 2, 300, pop(lt, 5.58 - 3.57), rgb=YELLOW, size=56)


# 6.42 "His boss sees the holes. Kid, you're ruining the mold."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1330)
    mold(ctx, 640, 960, 0.85, holes=1.0)
    worker(ctx, 160, 800, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.47 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 160, 600, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 7.47:
        thumb_circle(ctx, 640 + 0.85 * 345 * math.cos(-0.9), 960 + 0.85 * 345 * math.sin(-0.9), 190, 130)
    bubble(ctx, "KID, YOU'RE RUINING THE MOLD!", W / 2, 330, pop(lt, 7.89 - 6.42), size=44)


# 9.49 "But the kid keeps poking."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1330)
    mold(ctx, 430, 960, 0.85, holes=0.4 + 0.6 * clamp((T - 9.5) / 1.3))
    ph = 1 - abs((T * 2.6) % 2 - 1)
    awl(ctx, 430 + 300 * math.cos(-0.3) + 60 * ph, 960 + 300 * math.sin(-0.3) - 70 * ph, 1.0, rot=0.8)
    worker(ctx, 930, 780, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.89 "The other factory uses a smooth, perfect mold. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1330)
    mold(ctx, W / 2, 940, 0.95, holes=0.0)
    worker(ctx, 960, 760, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.68:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1280, 100, pop(lt, 13.7 - 10.89 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL FACTORY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "NO HOLES", W / 2, 440, pop(lt, 12.38 - 10.89), rgb=YELLOW, size=54)


# 14.44 "Then the rubber goes in. Tire one, a tiny dent. Tire ten, a bald spot.
#        By the end of the day, every tire is full of bubbles and missing chunks of tread."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 15.66 else (1 if T < 17.26 else (2 if T < 18.85 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1330)
    if stage == 0:
        mold(ctx, W / 2, 940, 0.95, holes=0.0)
        k = clamp((T - 14.9) / 0.8)
        ctx.save(); ctx.arc(W / 2, 940, 0.95 * 300, math.pi * (1 - k), math.pi * (2 + k)); stroke(ctx, RUB, 70); ctx.restore()
    else:
        bald = (0.0, 0.2, 1.0, 1.0)[stage]
        bub = 0.0 if stage < 3 else ease(clamp((T - 21.0) / 0.5))
        ch = 0.0 if T < 22.0 else 1.0
        tire(ctx, W / 2, 940, 0.95, bald=bald, bubbles=bub, chunks=ch)
        if stage == 1:
            thumb_circle(ctx, W / 2 + 0.95 * 330 * math.cos(4.2), 940 + 0.95 * 330 * math.sin(4.2), 90, 90)
    ctx.restore()
    if T > 21.12:
        label(ctx, "BUBBLES", 280, 1280, pop(lt, 21.12 - 14.44), rgb=RED, size=50)
    if T > 22.05:
        label(ctx, "MISSING TREAD", 760, 1280, pop(lt, 22.05 - 14.44), rgb=RED, size=46)
    step = ("START", "TIRE 1", "TIRE 10", "6 PM")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S TIRES", step, col=RED)


# 22.80 "His boss checks the kid's tires. Perfect tread. Just some funny little hairs."
def e7(ctx, lt, dur, T):
    P = pal(T)
    z = keyframes(lt, [(0, 1.0), (2.9, 1.05), (3.6, 1.55), (dur, 1.6)])
    ctx.save(); camera(ctx, z, W / 2 - 140 * clamp((T - 25.5) / 0.7), 950 - 260 * clamp((T - 25.5) / 0.7))
    factory_bg(ctx, T, P); floor(ctx, 1330)
    tire(ctx, 640, 960, 0.9, hairs=1.0)
    worker(ctx, 150, 820, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24.3 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S TIRES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T < 25.6:
        label(ctx, "PERFECT TREAD", W / 2, 440, pop(lt, 24.62 - 22.80), rgb=OKG, size=54)
    else:
        label(ctx, "LITTLE HAIRS?", W / 2, 440, pop(lt, 25.91 - 22.80), rgb=YELLOW, size=58)


def cavity(ctx, T, fillk, vents, x0=140, y0=640, w=800, h=560):
    """Corte del molde: hueco con dientes de la banda abajo, goma negra que sube desde abajo, aire arriba."""
    rrect(ctx, x0 - 40, y0 - 40, w + 80, h + 80, 30); fill_ink(ctx, STEEL, 6)
    ctx.rectangle(x0, y0, w, h); fill(ctx, AIR, 0.35)
    for i in range(6):
        ctx.rectangle(x0 + 40 + i * 130, y0 + h - 90, 60, 90); fill(ctx, STEEL)
    top = y0 + h - fillk * (h - 10)
    if not vents and fillk > 0.75:
        top = y0 + h * 0.28
    ctx.rectangle(x0, top, w, y0 + h - top); fill(ctx, RUB)
    if not vents and fillk > 0.75:   # aire atrapado: burbujas dentro de la goma
        for (bx, by, br) in ((x0 + 180, y0 + 230, 50), (x0 + 520, y0 + 200, 64), (x0 + 690, y0 + 260, 40)):
            circle(ctx, bx, by, br); fill_ink(ctx, AIR, 4)
    if vents:
        for vx in (x0 + 160, x0 + 400, x0 + 640):
            ctx.rectangle(vx - 10, y0 - 40, 20, 40); fill(ctx, INKC)
            if fillk > 0.95:
                h2 = 60 * clamp((fillk - 0.95) / 0.05)
                ctx.rectangle(vx - 7, y0 - 40 - h2, 14, h2 + 40); fill(ctx, RUB)
            elif fillk > 0.1:
                for k in range(3):
                    f = (T * 1.6 + k / 3) % 1.0
                    circle(ctx, vx, y0 - 20 - 120 * f, 14 * (1 - f) + 6); fill(ctx, AIR, 0.9 * (1 - f))


# 26.81 "You see, the mold is full of air. When the hot rubber squeezes in, that air needs a way out,
#        or it gets trapped."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    fillk = clamp((T - 29.04) / 2.4)
    vents = 30.95 <= T < 31.87
    if T >= 31.87:
        fillk = 1.0
    cavity(ctx, T, fillk if T < 31.87 else 1.0, vents)
    if T < 29.04:
        label(ctx, "AIR", W / 2, 920, pop(lt, 28.50 - 26.81), rgb=AIR, size=80)
        label(ctx, "THE MOLD", W / 2, 330, pop(lt, 0.2), rgb=YELLOW, size=56)
    elif T < 30.95:
        label(ctx, "HOT RUBBER", W / 2, 330, pop(lt, 29.04 - 26.81), rgb=YELLOW, size=56)
        arrow(ctx, W / 2, 1300, W / 2, 1150, clamp((T - 29.1) / 0.3), rgb=YELLOW, w=16)
    elif T < 31.87:
        label(ctx, "WAY OUT", W / 2, 330, pop(lt, 30.95 - 26.81), rgb=OKG, size=60)
    else:
        label(ctx, "TRAPPED", W / 2, 330, pop(lt, 31.87 - 26.81), rgb=RED, size=64)


# 32.31 "Like a bubble under a phone screen protector."  (azul)
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    rrect(ctx, 330, 560, 420, 820, 60); fill_ink(ctx, (0.15, 0.15, 0.20), 7)        # móvil genérico
    rrect(ctx, 355, 600, 370, 740, 40); fill(ctx, (0.30, 0.55, 0.85))
    for k in range(4):
        rrect(ctx, 395 + (k % 2) * 160, 660 + (k // 2) * 160, 110, 110, 24); fill(ctx, WHITE, 0.6)
    g = ease(clamp((T - 32.7) / 0.6))
    circle(ctx, 560, 1080, 80 * g); fill_ink(ctx, (0.85, 0.92, 1.0), 4)
    circle(ctx, 530, 1050, 22 * g); fill(ctx, WHITE, 0.8)
    label(ctx, "SCREEN PROTECTOR", W / 2, 300, pop(lt, 33.18 - 32.31), rgb=YELLOW, size=50)
    if T > 32.7:
        label(ctx, "TRAPPED AIR", W / 2, 1270, pop(lt, 32.9 - 32.31), rgb=RED, size=48)


# 34.11 "In other words, the hairs weren't a mistake. They were escape routes."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1450)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    tire(ctx, W / 2, 1000, 1.25, hairs=1.0)
    if T > 37.09:
        for i in range(10):
            a = -2.6 + i * 0.25
            f = (T * 1.5 + i / 10) % 1.0
            r = 1.25 * (400 + 120 * f)
            circle(ctx, W / 2 + r * math.cos(a), 1000 + r * math.sin(a), 14 * (1 - f) + 5); fill(ctx, AIR, 0.9 * (1 - f))
    ctx.restore()
    if T < 36.8:
        stamp(ctx, "MISTAKE?", W / 2, 330, (T - 35.90) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "ESCAPE ROUTES", W / 2, 330, (T - 37.09) / 0.25, col=OKG, size=95)


# 37.50 "That's why brand new tires have tiny rubber hairs."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    factory_bg(ctx, T, P); floor(ctx, 1330)
    tire(ctx, W / 2, 960, 1.0, hairs=1.0, spin=0.1 * (T - 37.5))
    ctx.restore()
    label(ctx, "BRAND NEW TIRES", W / 2, 300, pop(lt, 38.04 - 37.50), rgb=YELLOW, size=54)
    if T > 39.31:
        arrow(ctx, 980, 420, W / 2 + 230, 960 - 300, clamp((T - 39.31) / 0.25), rgb=YELLOW, w=14)


# 40.02 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.57, e2), (6.42, e3), (9.49, e4), (10.89, e5), (14.44, e6), (22.80, e7), (26.81, e8),
           (32.31, e9), (34.11, e10), (37.50, e11), (40.02, e12)]

SFX = [(0.3, "thud"), (0.85, "thud"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "squish"), (3.55, "whoosh"), (5.58, "pop"),
       (7.47, "tick"), (7.89, "drum"), (9.7, "thud"), (10.2, "thud"), (10.85, "whoosh"), (12.38, "pop"), (13.7, "pop"),
       (14.4, "whoosh"), (15.66, "pop"), (17.26, "squish"), (18.85, "thud"), (21.12, "pop"), (22.05, "crack"),
       (22.75, "whoosh"), (24.62, "ding"), (25.91, "pop"), (26.75, "whoosh"), (29.04, "rise"), (30.95, "pop"),
       (31.87, "thud"), (32.25, "whoosh"), (32.9, "pop"), (34.05, "thud"), (37.09, "thud"),
       (37.45, "whoosh"), (39.31, "pop"), (40.0, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    factory_bg(ctx, T, P); floor(ctx, 1500)
    tire(ctx, W / 2, 1120, 1.45, hairs=1.0)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("HAIRS?", WHITE)], y=260, size=175)
    thumb_circle(ctx, W / 2 + 1.45 * 352 * math.cos(-1.1), 1120 + 1.45 * 352 * math.sin(-1.1), 110, 90)
