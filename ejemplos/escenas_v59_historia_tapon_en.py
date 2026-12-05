"""v59 (EN) formato «historia»: por qué los tapones de botella tienen estrías
(los dedos agarran empujando contra algo; en plástico liso y mojado no hay nada contra lo que empujar y resbalan;
las estrías dan bordes donde apoyar las yemas, como la suela de unas zapatillas)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.32, 35.18)   # "You see" -> "your sneakers."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
CAPK = (0.20, 0.55, 0.95)    # tapón del chico
CAPR = (0.92, 0.28, 0.28)    # tapón del rival
SODA = (0.55, 0.30, 0.15)
SAND = (0.96, 0.86, 0.62)
SEA = (0.25, 0.60, 0.85)
WATERC = (0.55, 0.80, 1.0)


def cap(ctx, x, y, s, ridged=True, col=CAPK, rot=0.0, n=13, shine=False):
    """Tapón visto de lado. (x, y) = centro."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -150, -90, 300, 180, 26); fill_ink(ctx, col, 6)
    ellipse(ctx, 0, -90, 150, 30); fill_ink(ctx, mix(col, WHITE, 0.25), 5)
    if ridged:
        for k in range(n):
            xx = -130 + k * (260 / (n - 1))
            ctx.move_to(xx, -55); ctx.line_to(xx, 80); stroke(ctx, mix(col, INKC, 0.55), 7)
    if shine:
        rrect(ctx, -110, -60, 40, 130, 20); fill(ctx, WHITE, 0.45)
    ctx.restore()


def bottle(ctx, x, y, s, capped=True, ridged=True, col=CAPK, open_=0.0):
    """Botella de refresco: (x, y) = centro del tapón."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 90); ctx.line_to(-70, 160); ctx.curve_to(-70, 260, -200, 300, -200, 420); ctx.line_to(-200, 1000)
    ctx.curve_to(-200, 1060, 200, 1060, 200, 1000); ctx.line_to(200, 420); ctx.curve_to(200, 300, 70, 260, 70, 160)
    ctx.line_to(70, 90); ctx.close_path(); fill_ink(ctx, (0.80, 0.92, 0.95), 6, 0.9)
    ctx.rectangle(-196, 500, 392, 495); fill(ctx, SODA, 0.85)
    ctx.rectangle(-200, 600, 400, 160); fill_ink(ctx, col, 4)
    text(ctx, "SODA", 0, 680, 70, WHITE, shadow=False)
    ctx.restore()
    if capped:
        cap(ctx, x, y - 260 * open_ * s, 0.5 * s, ridged=ridged, col=col, rot=0.6 * open_)


def file_tool(ctx, x, y, s, rot=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -20, -260, 40, 230, 8); fill_ink(ctx, (0.78, 0.80, 0.85), 4)
    for k in range(10):
        ctx.move_to(-18, -250 + k * 22); ctx.line_to(18, -240 + k * 22); stroke(ctx, INKC, 2)
    rrect(ctx, -26, -30, 52, 140, 20); fill_ink(ctx, (0.65, 0.40, 0.22), 4)
    ctx.restore()


def hand(ctx, x, y, s, rot=0.0, a=1.0, wet=False, T=0.0):
    """Mano simple (palma + 4 dedos) que agarra desde un lado."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -80, -60, 160, 200, 60); fill_ink(ctx, SKIN, 5, a)
    for k in range(4):
        rrect(ctx, -75 + k * 40, -170, 34, 130, 17); fill_ink(ctx, SKIN, 4, a)
    rrect(ctx, 70, -40, 90, 40, 20); fill_ink(ctx, SKIN, 4, a)
    if wet:
        for j in range(5):
            q = (T * 1.5 + j / 5) % 1.0
            ctx.save(); ctx.translate(-60 + j * 30, 140 + 160 * q); ctx.scale(1, 1.4); circle(ctx, 0, 0, 10); ctx.restore(); fill(ctx, WATERC, a * (1 - q))
        for j in range(8):
            circle(ctx, -60 + 17 * j, -20 + 30 * math.sin(j * 2.3), 5); fill(ctx, SAND)
    ctx.restore()


def beach_bg(ctx, T, P):
    sky(ctx, T, P)
    ctx.rectangle(-200, 900, W + 400, 250); fill(ctx, SEA)
    for k in range(5):
        ctx.move_to(-100 + k * 260, 960 + 20 * math.sin(T * 2 + k)); ctx.line_to(60 + k * 260, 960 + 20 * math.sin(T * 2 + k)); stroke(ctx, WHITE, 5, 0.7)
    ctx.rectangle(-200, 1150, W + 400, 1000); fill_ink(ctx, SAND, 5)


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    for k in range(6):
        ctx.move_to(-240 + k * 80, -420); ctx.line_to(-200 + k * 80, -330); ctx.line_to(-160 + k * 80, -420); ctx.close_path()
        fill_ink(ctx, col if k % 2 == 0 else WHITE, 3)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 38, WHITE, shadow=False)
    ctx.restore()
    bottle(ctx, x - 70 * s, y - 280 * s, 0.22 * s, ridged=(col == KID), col=col)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico lima estrías en un tapón gigante (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    beach_bg(ctx, T, P)
    ph = 1 - abs((T * 2.0) % 2 - 1)
    cap(ctx, 440, 1050, 1.6, ridged=True, n=13)
    # virutas de plástico
    for j in range(8):
        q = (T * 2.5 + j / 8) % 1.0
        circle(ctx, 300 + 220 * ph - 120 * q * math.cos(j), 1000 - 220 * q + 300 * q * q, 9); fill(ctx, CAPK, 1 - q)
    file_tool(ctx, 300 + 300 * ph, 1060, 1.5, rot=-1.1)
    worker(ctx, 880, 640, 1.1, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    ctx.move_to(790, 800); ctx.line_to(470 + 300 * ph, 760); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy carved tiny ridges all around his bottle caps on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con estrías gira ✓ / liso y mojado resbala ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); beach_bg(ctx, T, P); ctx.restore()
        q = clamp((T - 1.8) / 0.8)
        cap(ctx, 280, 1000, 0.9, ridged=True, rot=-0.4 * q)
        hand(ctx, 280, 1180, 0.9, rot=-0.4 * q)
        arrow(ctx, 160, 820, 400, 820, pop(lt, 2.0), rgb=OKG, w=12)
        cap(ctx, 800, 1000, 0.9, ridged=False, col=CAPR, shine=True)
        hand(ctx, 800 + 40 * math.sin(T * 18), 1180, 0.9, wet=True, T=T)
        check(ctx, 280, 640, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 640, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO BOTTLE CAPS", ("HAVE RIDGES?", WHITE)], T, t_fin=2.8, size=96)


# 3.70 "See, two companies are racing to sell the best soda at the beach."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    beach_bg(ctx, T, P)
    shop(ctx, 280, 1300, 0.95, KID, "KID'S SODA")
    shop(ctx, 800, 1300, 0.95, RIV, "RIVAL SODA")
    ctx.restore()
    label(ctx, "BEST SODA", W / 2, 300, pop(lt, 5.83 - 3.70), rgb=YELLOW, size=56)


# 6.84 "His boss sees the ridges. Kid, you scratched them all."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    beach_bg(ctx, T, P)
    cap(ctx, 660, 1000, 1.3, ridged=True)
    if T > 7.71:
        thumb_circle(ctx, 660, 1010, 230, 150)
    worker(ctx, 180, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.71 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 180, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU SCRATCHED THEM ALL!", W / 2, 330, pop(lt, 8.34 - 6.84), size=44)


# 9.66 "But the kid keeps carving."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    beach_bg(ctx, T, P)
    n = 1 + int(clamp((T - 9.7) / 1.0) * 3)
    for k in range(n):
        cap(ctx, 170 + k * 220, 1200, 0.6, ridged=True)
    ph = 1 - abs((T * 2.4) % 2 - 1)
    file_tool(ctx, 120 + (n - 1) * 220 + 120 * ph, 1210, 0.9, rot=-1.1)
    worker(ctx, 900, 700, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.03 "The other company makes smooth, shiny caps. Everybody loves them."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    beach_bg(ctx, T, P)
    cap(ctx, W / 2, 1050, 1.5, ridged=False, col=CAPR, shine=True)
    a = 0.5 + 0.5 * math.sin(T * 5)
    ctx.move_to(370, 880); ctx.line_to(370, 960); stroke(ctx, WHITE, 6, a); ctx.move_to(330, 920); ctx.line_to(410, 920); stroke(ctx, WHITE, 6, a)
    worker(ctx, 930, 600, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.58:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1300, 100, pop(lt, 13.65 - 11.03 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SMOOTH & SHINY", W / 2, 440, pop(lt, 12.58 - 11.03), rgb=YELLOW, size=50)


# 14.45 "Then the beach day begins. Bottle one, a little slip. Bottle ten, wet, sandy hands.
#        By noon, nobody on the beach can open a single smooth cap."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 15.76 else (1 if T < 16.99 else (2 if T < 18.96 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    beach_bg(ctx, T, P)
    if stage == 0:
        icon(ctx, "☀️", 820, 560, 200, 1.0)
        for k in range(3):
            bottle(ctx, 260 + k * 280, 820, 0.42, ridged=False, col=RIV)
    elif stage in (1, 2):
        cap(ctx, W / 2, 900, 1.2, ridged=False, col=CAPR, shine=True)
        hand(ctx, W / 2 + (30 if stage == 1 else 60) * math.sin(T * 16), 1150, 1.2, wet=(stage == 2), T=T)
        if stage == 1:
            text(ctx, "SLIP!", 830, 700, 70, RED)
    else:
        for k in range(3):
            x = 220 + k * 320
            bottle(ctx, x, 980, 0.3, ridged=False, col=RIV)
            worker(ctx, x + 60, 780, 0.55, T, col=(0.55, 0.75, 0.45) if k != 1 else (0.95, 0.65, 0.30), k=k, mood="triste", hat_kind="none")
    ctx.restore()
    step = ("BEACH", "#1", "#10", "NOON")[stage]
    cal(ctx, W / 2, 330, 0.7, "SMOOTH CAPS", step, col=RED)


# 21.97 "His boss checks the kid's bottles. One twist. Open. Every time."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    beach_bg(ctx, T, P)
    op = ease(clamp((T - 24.32) / 0.4))
    bottle(ctx, 620, 650, 0.75, ridged=True, open_=op)
    if T > 24.32:
        for j in range(8):
            q = (T * 2 + j / 8) % 1.0
            circle(ctx, 620 + 60 * math.sin(j * 2.1) * q, 620 - 260 * q, 12 + 8 * q); fill(ctx, WHITE, 0.8 * (1 - q))
    worker(ctx, 150, 760, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 23.6 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S BOTTLES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 23.54:
        label(ctx, "ONE TWIST", 860, 460, pop(lt, 23.75 - 21.97), rgb=OKG, size=46)
    if T > 24.32:
        label(ctx, "OPEN!", 860, 560, pop(lt, 24.32 - 21.97), rgb=OKG, size=50)


# 25.32 "You see, your fingers grip by pushing against something. On wet, smooth plastic, there's nothing to push on,
#        so they just slide. Ridges give your fingertips tiny edges to grab."  (azul)
def finger(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -60, -380, 120, 420, 60); fill_ink(ctx, SKIN, 6)
    ellipse(ctx, 0, -320, 40, 30); fill(ctx, WHITE, 0.5)
    ctx.restore()


def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    ridged = T > 31.21 or T < 27.84
    # superficie del tapón en primer plano (perfil)
    ctx.rectangle(80, 1050, 920, 200); fill_ink(ctx, CAPK if ridged else CAPR, 6)
    if ridged:
        for k in range(10):
            ctx.rectangle(100 + k * 92, 1010, 46, 44); fill_ink(ctx, CAPK, 4)
    else:
        for j in range(6):
            circle(ctx, 160 + j * 150, 1040, 14); fill(ctx, WATERC, 0.9)
    if T < 27.84:
        finger(ctx, 520, 1000, 1.0, rot=-0.9)
        arrow(ctx, 380, 900, 560, 980, pop(lt, 26.73 - 25.32), rgb=YELLOW, w=14)
        label(ctx, "PUSH", W / 2, 330, pop(lt, 26.73 - 25.32), rgb=YELLOW, size=60)
    elif not ridged:
        q = (T - 29.0) % 1.2 / 1.2 if T > 29.0 else 0.0
        finger(ctx, 300 + 500 * q, 1040, 1.0, rot=-0.9)
        arrow(ctx, 300, 880, 860, 880, pop(lt, 29.98 - 25.32), rgb=RED, w=14)
        label(ctx, "NOTHING TO PUSH", W / 2, 330, pop(lt, 29.63 - 25.32), rgb=RED, size=54)
        if T > 30.93:
            check(ctx, 880, 620, 1.3, pop(lt, 30.93 - 25.32), ok=False)
    else:
        finger(ctx, 560, 1000, 1.0, rot=-0.9)
        label(ctx, "EDGES TO GRAB", W / 2, 330, pop(lt, 32.80 - 25.32), rgb=OKG, size=56)
        check(ctx, 880, 620, 1.3, pop(lt, 33.15 - 25.32), ok=True)


# 33.60 "Like the tread on the bottom of your sneakers."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    # suela de zapatilla vista desde abajo
    ctx.save(); ctx.translate(W / 2, 950); ctx.rotate(0.15)
    ctx.move_to(-150, -380); ctx.curve_to(-180, -480, 180, -480, 150, -380); ctx.line_to(170, 120)
    ctx.curve_to(190, 400, -190, 400, -170, 120); ctx.close_path(); fill_ink(ctx, (0.95, 0.95, 0.97), 7)
    for k in range(12):
        yy = -380 + k * 60
        ctx.move_to(-130, yy); ctx.line_to(0, yy + 30); ctx.line_to(130, yy); stroke(ctx, (0.35, 0.38, 0.45), 14)
    ctx.restore()
    label(ctx, "SNEAKER TREAD", W / 2, 330, pop(lt, 34.08 - 33.60), rgb=YELLOW, size=58)


# 35.18 "In other words, the ridges weren't scratches. They were handles."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    cap(ctx, W / 2, 1020, 2.4, ridged=True)
    ctx.restore()
    if T < 37.7:
        stamp(ctx, "SCRATCHES?", W / 2, 330, (T - 36.73) / 0.25, col=RED, size=104)
    else:
        stamp(ctx, "HANDLES", W / 2, 330, (T - 38.05) / 0.25, col=OKG, size=130)


# 38.29 "That's why the cap on your bottle has tiny ridges."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ctx.rectangle(-200, 1250, W + 400, 900); fill_ink(ctx, (0.66, 0.46, 0.28), 5)
    bottle(ctx, W / 2, 560, 0.72, ridged=True, col=(0.30, 0.70, 0.45))
    if T > 40.08:
        thumb_circle(ctx, W / 2, 565, 140, 90)
    ctx.restore()
    label(ctx, "YOUR BOTTLE", W / 2, 300, pop(lt, 39.22 - 38.29), rgb=YELLOW, size=54)


# 40.53 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.70, e2), (6.84, e3), (9.66, e4), (11.03, e5), (14.45, e6), (21.97, e7), (25.32, e8),
           (33.60, e9), (35.18, e10), (38.29, e11), (40.53, e12)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "squish"), (3.65, "whoosh"), (5.83, "pop"),
       (7.71, "tick"), (8.34, "drum"), (9.9, "pop"), (10.4, "pop"), (11.0, "whoosh"), (12.58, "pop"), (13.65, "pop"),
       (14.4, "whoosh"), (15.76, "squish"), (16.99, "squish"), (18.96, "thud"), (21.95, "whoosh"), (23.75, "tick"),
       (24.32, "pop"), (25.3, "whoosh"), (26.73, "pop"), (29.98, "squish"), (30.93, "thud"), (32.80, "ding"),
       (33.55, "whoosh"), (35.1, "thud"), (36.73, "thud"), (38.05, "thud"), (38.25, "whoosh"), (40.08, "pop"),
       (40.5, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    beach_bg(ctx, T, P)
    cap(ctx, W / 2, 1100, 2.4, ridged=True)
    thumb_circle(ctx, W / 2 + 120, 1110, 130, 200)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("RIDGES?", WHITE)], y=260, size=175)
