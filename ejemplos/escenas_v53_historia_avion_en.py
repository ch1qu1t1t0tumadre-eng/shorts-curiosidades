"""v53 (EN) formato «historia»: por qué las ventanillas del avión tienen un agujerito
(breather hole: la ventanilla tiene tres paneles; el exterior soporta la presión; el agujerito del panel del medio
iguala la presión entre la cabina y el hueco, así el panel interior no sufre y además no se empaña)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.40, 37.11)   # "You see" -> "ears pop."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
WALL = (0.93, 0.91, 0.86)
SKYW = (0.45, 0.70, 0.98)
FOG = (0.97, 0.97, 1.0)
AIRC = (0.55, 0.85, 1.0)


def window(ctx, x, y, s, fog=0.0, bulge=0.0, hole=True, T=0.0):
    """Ventanilla de avión vista desde la cabina. (x, y) = centro. Panel ~ 300x440 lógicos * s."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -230, -310, 460, 620, 120); fill_ink(ctx, WALL, 6)          # marco de pared
    rrect(ctx, -180, -250, 360, 500, 150); fill_ink(ctx, (0.80, 0.80, 0.78), 5)
    rrect(ctx, -150, -220, 300, 440, 140); fill_ink(ctx, SKYW, 5)          # cristal
    ctx.save(); rrect(ctx, -150, -220, 300, 440, 140); ctx.clip()
    for k in range(3):                                                     # nubes que pasan
        cx = -200 + ((T * 60 + k * 170) % 420)
        cy = -120 + k * 110
        for j in range(3):
            circle(ctx, cx + j * 38, cy + (j % 2) * -14, 34); fill(ctx, WHITE, 0.9)
    ctx.rectangle(-150, 120, 300, 120); fill(ctx, (0.35, 0.60, 0.40), 0.9)  # tierra lejos
    if fog > 0:
        ctx.rectangle(-160, -230, 320, 460); fill(ctx, FOG, 0.92 * fog)
        for k in range(6):
            circle(ctx, -90 + 36 * k, -60 + 40 * math.sin(k * 1.7), 30); fill(ctx, WHITE, 0.4 * fog)
    if bulge > 0:
        ellipse(ctx, 0, 0, 110 * bulge + 20, 160 * bulge + 30); fill(ctx, WHITE, 0.35)
        ctx.save(); ctx.translate(0, 0)
        ctx.arc(0, 0, 150 * bulge, -2.4, -0.7); stroke(ctx, WHITE, 10)
        ctx.restore()
    ctx.restore()
    ctx.move_to(-110, -170); ctx.line_to(-60, -200); stroke(ctx, WHITE, 8)  # brillo
    if hole:
        circle(ctx, 0, 175, 9); fill(ctx, INKC)
    rrect(ctx, -120, -300, 240, 40, 16); fill_ink(ctx, (0.85, 0.83, 0.78), 4)  # persiana
    ctx.restore()


def drill(ctx, x, y, s, T, spin=True):
    """Taladro de mano; (x, y) = punta de la broca, apunta a la izquierda."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(90, 0); stroke(ctx, INKC, 14); ctx.move_to(0, 0); ctx.line_to(90, 0); stroke(ctx, (0.80, 0.82, 0.88), 8)
    if spin:
        for k in range(3):
            xx = 15 + 25 * k + 8 * math.sin(T * 30 + k)
            ctx.move_to(xx, -7); ctx.line_to(xx + 10, 7); stroke(ctx, INKC, 3)
    rrect(ctx, 90, -45, 200, 90, 30); fill_ink(ctx, (0.95, 0.55, 0.15), 5)
    rrect(ctx, 200, 30, 60, 140, 20); fill_ink(ctx, (0.30, 0.30, 0.36), 5)
    ctx.restore()


def hangar(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-240, 0); ctx.line_to(-240, -300); ctx.curve_to(-240, -460, 240, -460, 240, -300); ctx.line_to(240, 0); ctx.close_path()
    fill_ink(ctx, (0.85, 0.86, 0.90), 5)
    rrect(ctx, -170, -250, 340, 250, 10); fill_ink(ctx, (0.35, 0.38, 0.45), 4)
    rrect(ctx, -200, -460, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -425, 38, WHITE, shadow=False)
    ctx.restore()
    jet(ctx, x, y - 80 * s, 0.42 * s, col)


def jet(ctx, x, y, s, col=WHITE, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-60, -40); ctx.line_to(60, -40); ctx.line_to(0, -210); ctx.close_path(); fill_ink(ctx, mix(col, WHITE, 0.4), 5)  # ala
    rrect(ctx, -300, -55, 600, 110, 55); fill_ink(ctx, WHITE, 5)
    ctx.move_to(-300, -20); ctx.line_to(-380, -150); ctx.line_to(-300, -150); ctx.line_to(-220, -40); ctx.close_path(); fill_ink(ctx, col, 5)
    for k in range(7):
        rrect(ctx, -160 + k * 50, -25, 26, 32, 12); fill(ctx, (0.35, 0.55, 0.85))
    ctx.move_to(300, -55); ctx.curve_to(360, -55, 380, 0, 300, 55); fill_ink(ctx, WHITE, 5)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico taladra un agujerito en una ventanilla gigante (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-200, 300, W + 400, 1500); fill_ink(ctx, WALL, 5)
    window(ctx, 420, 980, 1.25, T=T)
    hx, hy = 420, 980 + 175 * 1.25
    ph = 0.5 + 0.5 * math.sin(T * 9)
    drill(ctx, hx + 6 + 10 * ph, hy, 1.1, T)
    for j in range(7):       # chispas / polvo
        q = (T * 2.5 + j / 7) % 1.0
        circle(ctx, hx + 20 + 120 * q * math.cos(j * 0.9 - 0.4), hy - 60 * q * math.sin(j * 1.3 + 0.5) + 140 * q * q, 7 * (1 - q) + 2)
        fill(ctx, YELLOW if j % 2 else WHITE, 0.9)
    worker(ctx, 900, 760, 1.1, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(820, 900); ctx.line_to(hx + 250, hy + 60); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy drilled a hole in his airplane window on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: ventanilla con agujerito, clara ✓ / sin agujero, empañada y abombada ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        ctx.rectangle(-200, 520, W + 400, 1400); fill_ink(ctx, WALL, 5)
        window(ctx, 280, 980, 0.95, hole=True, T=T)
        window(ctx, 800, 980, 0.95, fog=1.0, bulge=0.8, hole=False, T=T)
        ctx.restore()
        check(ctx, 280, 600, 1.8, pop(lt, 1.85), ok=True)
        check(ctx, 800, 600, 1.8, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO PLANE WINDOWS", ("HAVE A TINY HOLE?", WHITE)], T, t_fin=2.8, size=90)


# 3.40 "See, two companies are racing to build the safest jet."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.55, 0.57, 0.62))
    hangar(ctx, 280, 1200, 0.95, KID, "KID'S JETS")
    hangar(ctx, 800, 1200, 0.95, RIV, "RIVAL JETS")
    ctx.restore()
    label(ctx, "SAFEST JET", W / 2, 300, pop(lt, 5.53 - 3.40), rgb=YELLOW, size=56)


# 6.34 "His boss sees the hole. Kid, you're letting the sky in."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-200, 500, W + 400, 1400); fill_ink(ctx, WALL, 5)
    window(ctx, 680, 1000, 1.0, T=T)
    worker(ctx, 190, 780, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.41 else "normal", look=1)
    if T > 7.41:
        thumb_circle(ctx, 680, 1000 + 175, 60, 55)
    ctx.restore()
    label(ctx, "BOSS", 190, 580, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE LETTING THE SKY IN!", W / 2, 330, pop(lt, 7.65 - 6.34), size=42)


# 9.39 "But the kid keeps drilling."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-200, 500, W + 400, 1400); fill_ink(ctx, WALL, 5)
    n = 1 + int(clamp((T - 9.45) / 1.0) * 2)
    for k in range(n):
        window(ctx, 200 + k * 300, 1000, 0.6, T=T)
    drill(ctx, 200 + (n - 1) * 300 + 8, 1000 + 105, 0.7, T)
    worker(ctx, 940, 780, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.97 "The other company makes a perfect window with no hole. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-200, 500, W + 400, 1400); fill_ink(ctx, WALL, 5)
    window(ctx, W / 2, 1000, 1.05, hole=False, T=T)
    worker(ctx, 940, 640, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.82:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1340, 100, pop(lt, 13.9 - 10.97 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "NO HOLE", W / 2, 440, pop(lt, 13.22 - 10.97), rgb=YELLOW, size=50)


# 14.93 "Then the test flights begin. Flight one, a little fog. Flight ten, the window is all white.
#        By flight fifty, the inside pane is bulging like a bubble."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 16.34 else (1 if T < 17.75 else (2 if T < 19.90 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    sky(ctx, T, P)
    ctx.rectangle(-200, 520, W + 400, 1400); fill_ink(ctx, WALL, 5)
    fog = (0.0, 0.35, 1.0, 1.0)[stage]
    if stage == 2:
        fog = 0.35 + 0.65 * ease(clamp((T - 17.8) / 0.8))
    bulge = 0.0 if stage < 3 else 0.2 + 0.8 * ease(clamp((T - 20.0) / 1.2))
    window(ctx, W / 2, 1000, 1.15, fog=fog, bulge=bulge, hole=False, T=T)
    ctx.restore()
    if stage == 0:
        jet(ctx, W / 2 - 300 + 600 * clamp((T - 14.93) / 1.4), 640, 0.45, RIV)
    if stage == 3 and T > 21.3:
        label(ctx, "BULGING", W / 2, 640, pop(lt, 22.12 - 14.93), rgb=RED, size=50)
    step = ("GO", "FLT 1", "FLT 10", "FLT 50")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S JET", step, col=RED)


# 23.29 "His boss checks the kid's jet. Clear. Calm. Not a scratch."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-200, 520, W + 400, 1400); fill_ink(ctx, WALL, 5)
    window(ctx, 650, 1000, 1.0, T=T)
    worker(ctx, 150, 800, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24.79 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S JET", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "CLEAR", 650, 560, pop(lt, 24.79 - 23.29), rgb=OKG, size=50)
    label(ctx, "CALM", 650, 1360 - 40, pop(lt, 25.21 - 23.29), rgb=OKG, size=50)
    if T > 25.59:
        check(ctx, 930, 560, 1.2, pop(lt, 25.91 - 23.29), ok=True)


# 26.40 "You see, a plane window has three panes, and the outer one is built to take all the pressure.
#        The tiny hole lets air into the gap, so the inside pane never feels the push."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    # corte lateral: fuera (izquierda) | exterior grueso | hueco | medio con agujero | hueco | interior fino | cabina (derecha)
    y0, y1 = 620, 1300
    a3 = pop(lt, 27.96 - 26.40)
    ctx.rectangle(330, y0, 70, y1 - y0); fill_ink(ctx, (0.70, 0.85, 1.0), 5, a3)      # exterior (grueso)
    ctx.rectangle(520, y0, 40, y1 - y0); fill_ink(ctx, (0.70, 0.85, 1.0), 5, a3)      # medio
    ctx.rectangle(690, y0, 20, y1 - y0); fill_ink(ctx, (0.85, 0.92, 1.0), 4, a3)      # interior (fino)
    hole_on = T > 31.19
    if hole_on:
        ctx.rectangle(512, 1170, 56, 44); fill(ctx, (0.16, 0.20, 0.40))           # agujerito en el panel del medio
        thumb_circle(ctx, 540, 1192, 55, 50)
    text(ctx, "OUTSIDE", 150, 520, 40, WHITE)
    for xx, nm in ((365, "OUTER"), (540, "MIDDLE"), (700, "INNER")):
        text(ctx, nm, xx, 600 - 20, 30, (0.80, 0.90, 1.0)) if a3 > 0.5 else None
    text(ctx, "CABIN", 920, 520, 40, WHITE)
    if T > 29.0:   # presión de fuera (cabina empuja hacia fuera)
        a = clamp((T - 29.0) / 0.4)
        for k in range(4):
            arrow(ctx, 900, 700 + 170 * k, 420, 700 + 170 * k, a * (0.35 if hole_on else 1.0), rgb=RED, w=12)
        label(ctx, "OUTER PANE TAKES IT", W / 2, 320, pop(lt, 29.02 - 26.40) * (0 if hole_on else 1), rgb=RED, size=46)
    if hole_on:
        for k in range(5):     # aire que pasa por el agujero hacia el hueco
            q = (T * 1.2 + k / 5) % 1.0
            circle(ctx, 640 - 140 * q, 1193 + 10 * math.sin(T * 6 + k), 12); fill(ctx, AIRC, 0.95)
        label(ctx, "AIR INTO THE GAP", W / 2, 320, pop(lt, 32.41 - 26.40), rgb=AIRC, size=50)
        if T > 33.59:
            check(ctx, 700, 1370 - 60, 1.0, pop(lt, 34.53 - 26.40), ok=True)
            label(ctx, "NO PUSH", 860, 1300, pop(lt, 33.87 - 26.40), rgb=OKG, size=42)


# 35.38 "Like opening your mouth when your ears pop."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    op = T > 36.1
    circle(ctx, W / 2, 900, 240); fill_ink(ctx, (0.98, 0.80, 0.65), 6)     # cara
    circle(ctx, W / 2 - 250, 900, 50); fill_ink(ctx, (0.98, 0.80, 0.65), 5)
    circle(ctx, W / 2 + 250, 900, 50); fill_ink(ctx, (0.98, 0.80, 0.65), 5)
    for sx in (-1, 1):
        circle(ctx, W / 2 + sx * 90, 840, 22); fill(ctx, INKC)
    if op:
        ellipse(ctx, W / 2, 1010, 60, 70); fill_ink(ctx, (0.55, 0.15, 0.20), 5)
        for sx in (-1, 1):
            for k in range(3):
                ctx.arc(W / 2 + sx * 300, 900, 40 + 30 * k, -0.6 + (sx < 0) * 3.14, 0.6 + (sx < 0) * 3.14); stroke(ctx, AIRC, 6)
    else:
        ctx.move_to(W / 2 - 50, 1010); ctx.line_to(W / 2 + 50, 1010); stroke(ctx, INKC, 10)
    label(ctx, "EARS POP", W / 2, 320, pop(lt, 36.56 - 35.38), rgb=YELLOW, size=56)


# 37.11 "In other words, the hole wasn't a leak. It was a valve."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    window(ctx, W / 2, 1020, 1.25, T=T)
    if T > 39.5:
        thumb_circle(ctx, W / 2, 1020 + 175 * 1.25, 60, 55)
    ctx.restore()
    if T < 39.6:
        stamp(ctx, "LEAK?", W / 2, 330, (T - 38.94) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "A VALVE", W / 2, 330, (T - 39.98) / 0.25, col=OKG, size=130)


# 40.48 "That's why the window next to your seat has a tiny hole."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-200, 450, W + 400, 1500); fill_ink(ctx, WALL, 5)
    window(ctx, 720, 860, 0.75, T=T)
    # asiento
    rrect(ctx, 120, 760, 300, 520, 60); fill_ink(ctx, (0.25, 0.35, 0.65), 6)
    rrect(ctx, 100, 1180, 360, 140, 40); fill_ink(ctx, (0.25, 0.35, 0.65), 6)
    rrect(ctx, 160, 740, 220, 90, 30); fill_ink(ctx, WHITE, 4)
    if T > 42.52:
        thumb_circle(ctx, 720, 860 + 175 * 0.75, 50, 45)
    ctx.restore()
    label(ctx, "YOUR SEAT", W / 2, 300, pop(lt, 41.83 - 40.48), rgb=YELLOW, size=54)


# 43.04 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.40, e2), (6.34, e3), (9.39, e4), (10.97, e5), (14.93, e6), (23.29, e7), (26.40, e8),
           (35.38, e9), (37.11, e10), (40.48, e11), (43.04, e12)]

SFX = [(0.2, "squish"), (1.0, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.35, "whoosh"), (5.53, "pop"),
       (7.41, "tick"), (7.65, "drum"), (9.6, "pop"), (10.2, "pop"), (10.9, "whoosh"), (13.22, "pop"), (13.9, "pop"),
       (14.9, "whoosh"), (16.34, "squish"), (17.75, "squish"), (20.0, "rise"), (23.25, "whoosh"), (24.79, "ding"),
       (25.21, "ding"), (25.91, "ding"), (26.35, "whoosh"), (27.96, "pop"), (29.0, "thud"), (31.19, "pop"),
       (32.41, "rise"), (34.53, "ding"), (35.35, "whoosh"), (36.1, "pop"), (37.05, "thud"), (38.94, "thud"),
       (39.98, "thud"), (40.45, "whoosh"), (42.52, "pop"), (43.0, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P)
    ctx.rectangle(-200, 500, W + 400, 1500); fill_ink(ctx, WALL, 5)
    window(ctx, W / 2, 1100, 1.5, T=T)
    thumb_circle(ctx, W / 2, 1100 + 175 * 1.5, 75, 70)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHAT IS", ("THIS HOLE?", WHITE)], y=260, size=165)
