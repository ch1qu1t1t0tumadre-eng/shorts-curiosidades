"""v60 (EN) formato «historia»: por qué los bolsillos de los vaqueros llevan remaches de metal
(un bolsillo lleno de herramientas tira sobre todo de sus dos esquinas de arriba; el hilo se rompe ahí;
los remaches de cobre refuerzan esos puntos de tensión y el bolsillo no se rasga)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.60, 33.32)   # "You see" -> "handles."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
DENIM = (0.22, 0.36, 0.62)
DENIM_D = (0.15, 0.25, 0.46)
THREAD = (0.95, 0.62, 0.20)
COPPER = (0.86, 0.52, 0.28)
MUD = (0.42, 0.30, 0.20)
BENCH = (0.58, 0.40, 0.26)


def tools_in(ctx, k):
    """Llave inglesa y mango de martillo asomando por el bolsillo (coordenadas locales del bolsillo)."""
    ctx.save(); ctx.rotate(-0.25 * k)
    rrect(ctx, -110, -330, 34, 260, 10); fill_ink(ctx, (0.70, 0.72, 0.78), 4)       # llave
    circle(ctx, -93, -340, 40); fill_ink(ctx, (0.70, 0.72, 0.78), 4)
    rrect(ctx, -110, -380, 34, 50, 6); fill(ctx, DENIM_D)
    ctx.restore()
    ctx.save(); ctx.rotate(0.22 * k)
    rrect(ctx, 50, -360, 40, 300, 12); fill_ink(ctx, WOOD, 4)                        # mango
    rrect(ctx, 10, -400, 130, 60, 12); fill_ink(ctx, (0.55, 0.57, 0.62), 4)          # cabeza
    ctx.restore()


def pocket(ctx, x, y, s, rivets=True, tear=0.0, tools=False, wob=0.0, rv=1.0):
    """Panel de vaquero con bolsillo delantero. tear 0..1 = las esquinas de arriba se rasgan; rv = cuántos remaches (0..1)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(wob)
    soft_shadow(ctx, 0, 330, 260, 30, 0.3)
    rrect(ctx, -260, -300, 520, 620, 30); fill_ink(ctx, DENIM, 6)             # tela
    ctx.save(); rrect(ctx, -254, -294, 508, 608, 26); ctx.clip()
    for k in range(-2, 9):                                                     # sarga
        ctx.move_to(-250 + k * 60, -290); ctx.line_to(-250 + k * 60 + 120, 310); stroke(ctx, DENIM_D, 3)
    ctx.restore()
    # boca del bolsillo (curva) y costuras
    ctx.move_to(-260, -200); ctx.curve_to(-120, -200, -60, -120, -40, 40); ctx.line_to(260, 40)
    ctx.line_to(260, -200); stroke(ctx, DENIM_D, 8)
    ctx.set_dash([18, 12]); ctx.move_to(-250, -175); ctx.curve_to(-130, -175, -80, -105, -62, 60)
    ctx.line_to(250, 60); stroke(ctx, THREAD, 5); ctx.set_dash([])
    if tools:
        ctx.save(); ctx.translate(110, 0); tools_in(ctx, 1); ctx.restore()
    # esquinas de arriba: (-40, 40) curva y (260, -200)... usamos los dos extremos de la boca
    corners = [(-205, -200), (230, -200)]
    if tear > 0:
        for cx, cy in corners:
            g = 90 * tear
            ctx.move_to(cx - 30, cy); ctx.line_to(cx + 10, cy + g); ctx.line_to(cx + 40, cy); ctx.close_path()
            fill_ink(ctx, (0.08, 0.08, 0.12), 4)
            for j in range(3):   # hilos sueltos
                ctx.move_to(cx - 20 + j * 20, cy); ctx.line_to(cx - 30 + j * 25, cy - 25 - 10 * j); stroke(ctx, THREAD, 3)
    if rivets:
        for i, (cx, cy) in enumerate(corners):
            if rv > i * 0.5:
                circle(ctx, cx, cy, 26); fill_ink(ctx, COPPER, 5)
                circle(ctx, cx - 7, cy - 7, 8); fill(ctx, WHITE, 0.6)
    ctx.restore()


def hammer(ctx, x, y, s, rot=0.0):
    """Martillo gigante; (x, y) = cara de golpeo."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -22, -420, 44, 380, 16); fill_ink(ctx, WOOD, 5)
    rrect(ctx, -110, -60, 220, 80, 16); fill_ink(ctx, (0.55, 0.57, 0.62), 5)
    rrect(ctx, -110, -60, 40, 80, 10); fill(ctx, (0.70, 0.72, 0.78))
    ctx.restore()


def bench(ctx, y):
    ctx.rectangle(-200, y, W + 400, 900); fill_ink(ctx, BENCH, 5)
    ctx.rectangle(-200, y, W + 400, 26); fill(ctx, mix(BENCH, WHITE, 0.25))


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    for k in range(6):
        ctx.move_to(-240 + k * 80, -420); ctx.line_to(-200 + k * 80, -330); ctx.line_to(-160 + k * 80, -420); ctx.close_path()
        fill_ink(ctx, col if k % 2 == 0 else WHITE, 3)
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    rrect(ctx, -120, -280, 110, 160, 10); fill_ink(ctx, DENIM, 4)      # vaquero en el escaparate
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico clava un remache en el bolsillo con un martillo gigante (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); bench(ctx, 1280)
    ph = 1 - abs((T * 1.8) % 2 - 1)    # onda triangular (continua en el bucle)
    pocket(ctx, 400, 1000, 1.15, rivets=True, wob=0.0)
    rx, ry = 400 + 230 * 1.15, 1000 - 200 * 1.15          # remache de la esquina derecha
    hy = ry - 30 - 130 * ph
    hammer(ctx, rx, hy, 1.0, rot=0.18 * ph)
    if ph < 0.15:
        for j in range(6):
            a = j * 1.05
            ctx.move_to(rx + 60 * math.cos(a), ry + 60 * math.sin(a)); ctx.line_to(rx + 115 * math.cos(a), ry + 115 * math.sin(a))
            stroke(ctx, YELLOW, 7)
    worker(ctx, 900, 700, 1.2, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(830, 860); ctx.line_to(rx + 30 * ph, hy - 230); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy hammered metal buttons into his jeans on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con remaches aguanta ✓ / sin remaches se rasga ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        bench(ctx, 1280); ctx.restore()
        pocket(ctx, 280, 1000, 0.85, rivets=True, tools=True)
        pocket(ctx, 800, 1000, 0.85, rivets=False, tools=True, tear=1.0)
        check(ctx, 280, 560, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 560, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO JEANS", ("HAVE RIVETS?", WHITE)], T, t_fin=2.7, size=100)


# 3.49 "See, two tailors are racing to make pants for gold miners."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.70, 0.60, 0.45))
    shop(ctx, 280, 1200, 0.95, KID, "KID'S SHOP")
    shop(ctx, 800, 1200, 0.95, RIV, "RIVAL SHOP")
    ctx.restore()
    label(ctx, "PANTS FOR", W / 2, 290, pop(lt, 5.39 - 3.49), rgb=WHITE, size=50)
    label(ctx, "GOLD MINERS", W / 2, 380, pop(lt, 5.87 - 3.49), rgb=YELLOW, size=60)
    icon(ctx, "⛏️", W / 2, 560, 130, pop(lt, 6.05 - 3.49))


# 6.59 "His boss sees the metal. Kid, these are pants, not armor."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); bench(ctx, 1280)
    pocket(ctx, 640, 960, 0.95, rivets=True)
    worker(ctx, 170, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.43 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 170, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 7.43:
        thumb_circle(ctx, 640 - 205 * 0.95, 960 - 200 * 0.95 * 1.05, 70, 70)
        thumb_circle(ctx, 640 + 230 * 0.95, 960 - 200 * 0.95 * 1.05, 70, 70)
    bubble(ctx, "KID, THESE ARE PANTS, NOT ARMOR!", W / 2, 330, pop(lt, 7.85 - 6.59), size=44)


# 9.92 "But the kid keeps hammering."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); bench(ctx, 1280)
    n = 1 + int(clamp((T - 10.0) / 1.0) * 2)
    for k in range(3):
        pocket(ctx, 190 + k * 300, 1050, 0.5, rivets=k < n)
    ph = 1 - abs((T * 2.4) % 2 - 1)
    hammer(ctx, 190 + (n - 1) * 300 - 100, 900 - 140 * ph, 0.55, rot=-0.3)
    worker(ctx, 900, 640, 0.75, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.28 "The other tailor sews smooth, perfect pockets. Everybody loves them."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); bench(ctx, 1280)
    pocket(ctx, W / 2, 960, 1.1, rivets=False)
    worker(ctx, 940, 640, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.90:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1250, 100, pop(lt, 13.95 - 11.28 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL TAILOR", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "JUST THREAD", W / 2, 440, pop(lt, 12.56 - 11.28), rgb=YELLOW, size=50)


# 14.96 "Then the miners go to work. Day one, a loose thread. Day ten, a little rip.
#        By the end of the month, every pocket is torn wide open, and the tools fall in the mud."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 16.19 else (1 if T < 17.42 else (2 if T < 18.70 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1260, P, col=MUD)
    for k in range(4):   # charcos de barro
        ellipse(ctx, 160 + k * 260, 1330, 90, 22); fill(ctx, mix(MUD, INKC, 0.3))
    tear = (0.0, 0.15, 0.45, 1.0)[stage]
    if stage == 3:
        tear = 0.45 + 0.55 * ease(clamp((T - 18.70) / 1.2))
    wob = 0.04 * math.sin(T * 7)
    fall = ease(clamp((T - 21.52) / 0.7))
    pocket(ctx, W / 2, 900, 1.0, rivets=False, tools=fall < 0.05, tear=tear, wob=wob)
    if fall >= 0.05:   # las herramientas caen al barro
        ctx.save(); ctx.translate(W / 2 + 110, 900 + 380 * fall); ctx.rotate(1.2 * fall); tools_in(ctx, 1); ctx.restore()
    if stage >= 1:
        ctx.set_dash([10, 8]); ctx.move_to(W / 2 - 205, 700); ctx.curve_to(W / 2 - 260, 640, W / 2 - 320, 700, W / 2 - 300, 620)
        stroke(ctx, THREAD, 5); ctx.set_dash([])
    ctx.restore()
    if T > 20.42:
        label(ctx, "TORN", W / 2, 1180, pop(lt, 20.42 - 14.96), rgb=RED, size=56)
    if T > 22.39:
        icon(ctx, "💦", 260, 1220, 110, pop(lt, 22.39 - 14.96))
    step = ("MINERS GO", "DAY 1", "DAY 10", "DAY 30")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S JEANS", step, col=RED)


# 22.85 "His boss checks the kid's jeans. Not one rip."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1260, P, col=MUD)
    pocket(ctx, 650, 930, 0.95, rivets=True, tools=True)
    worker(ctx, 150, 760, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24.0 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S JEANS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "NOT ONE RIP", 650, 1250, pop(lt, 24.55 - 22.85), rgb=OKG, size=60)
    check(ctx, 900, 520, 1.6, pop(lt, 25.21 - 22.85), ok=True)


# 25.60 "You see, a pocket full of tools pulls hardest on its two top corners.
#        All that weight rips the thread right there."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    tear = ease(clamp((T - 30.0) / 0.8))
    pocket(ctx, W / 2, 900, 1.15, rivets=False, tools=T > 26.9, tear=tear)
    if T > 27.2:   # peso hacia abajo
        arrow(ctx, W / 2 + 110, 1000, W / 2 + 110, 1300, clamp((T - 27.2) / 0.3), rgb=YELLOW, w=16)
        label(ctx, "WEIGHT", W / 2 + 110, 1340 - 40, clamp((T - 27.4) / 0.3), rgb=YELLOW, size=46)
    if T > 28.26:
        for cx in (W / 2 - 205 * 1.15, W / 2 + 230 * 1.15):
            circle(ctx, cx, 900 - 200 * 1.15, 70 + 8 * math.sin(T * 8)); stroke(ctx, RED, 10)
        label(ctx, "TOP CORNERS", W / 2, 330, pop(lt, 28.48 - 25.60), rgb=RED, size=58)
    if T > 30.51:
        label(ctx, "RIP!", W / 2, 470, pop(lt, 30.51 - 25.60), rgb=RED, size=70)


# 31.30 "Like a grocery bag tearing at the handles."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    g = ease(clamp((T - 32.3) / 0.5))
    # bolsa de la compra genérica
    ctx.save(); ctx.translate(W / 2, 980 + 60 * g)
    rrect(ctx, -230, -200, 460, 440, 30); fill_ink(ctx, (0.93, 0.90, 0.84), 6)
    icon(ctx, "🍎", -90, -170, 110, 1.0); icon(ctx, "🥖", 80, -190, 120, 1.0)
    for sx in (-1, 1):
        ctx.move_to(sx * 160, -200); ctx.curve_to(sx * 160, -400, sx * 40, -400, sx * 40, -200 - 40 * g)
        stroke(ctx, (0.93, 0.90, 0.84), 26)
        if g > 0.1:
            ctx.move_to(sx * 40 - 20, -200); ctx.line_to(sx * 40, -150 * g - 130); ctx.line_to(sx * 40 + 20, -200); stroke(ctx, RED, 8)
    ctx.restore()
    label(ctx, "GROCERY BAG", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=54)
    if T > 32.51:
        text(ctx, "RIIIP!", W / 2, 520, 80, RED)


# 33.32 "In other words, the buttons weren't decoration. They were bolts."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    pocket(ctx, W / 2, 1000, 1.35, rivets=True, tools=True)
    if T > 35.89:
        for cx in (W / 2 - 205 * 1.35, W / 2 + 230 * 1.35):
            circle(ctx, cx, 1000 - 200 * 1.35, 60 + 6 * math.sin(T * 9)); stroke(ctx, OKG, 10)
    ctx.restore()
    if T < 35.5:
        stamp(ctx, "DECORATION?", W / 2, 330, (T - 34.78) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "BOLTS", W / 2, 330, (T - 35.89) / 0.25, col=OKG, size=130)


# 36.48 "That's why the pockets on your jeans have tiny metal rivets."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); bench(ctx, 1280)
    pocket(ctx, W / 2, 960, 1.1, rivets=True)
    ctx.restore()
    label(ctx, "YOUR JEANS", W / 2, 300, pop(lt, 37.58 - 36.48), rgb=YELLOW, size=54)
    if T > 38.56:
        arrow(ctx, 980, 420, W / 2 + 230 * 1.1 + 30, 960 - 200 * 1.1 - 40, clamp((T - 38.56) / 0.25), rgb=YELLOW, w=14)


# 39.27 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.49, e2), (6.59, e3), (9.92, e4), (11.28, e5), (14.96, e6), (22.85, e7), (25.60, e8),
           (31.30, e9), (33.32, e10), (36.48, e11), (39.27, e12)]

SFX = [(0.3, "thud"), (0.85, "thud"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "crack"), (3.45, "whoosh"), (5.87, "pop"),
       (7.43, "tick"), (7.85, "drum"), (10.2, "thud"), (10.8, "thud"), (11.25, "whoosh"), (12.56, "pop"), (13.95, "pop"),
       (14.9, "whoosh"), (16.19, "pop"), (17.42, "squish"), (18.70, "crack"), (21.6, "thud"), (22.8, "whoosh"),
       (24.55, "ding"), (25.55, "whoosh"), (27.2, "rise"), (28.48, "pop"), (30.51, "crack"),
       (31.25, "whoosh"), (32.51, "crack"), (33.3, "thud"), (35.89, "thud"),
       (36.45, "whoosh"), (38.56, "pop"), (39.25, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); bench(ctx, 1500)
    pocket(ctx, W / 2, 1100, 1.6, rivets=True)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("METAL DOTS?", WHITE)], y=260, size=165)
    thumb_circle(ctx, W / 2 + 230 * 1.6, 1100 - 200 * 1.6, 75, 75)
