"""v35 (EN) estilo «EGGHEAD»: por qué las pelotas de golf tienen hoyuelos (la capa límite turbulenta se queda
pegada más tiempo, la estela de aire detrás es mucho más pequeña y hay menos resistencia)."""
import os
from kit import *  # noqa
from estilo_v3 import *  # noqa
from egghead import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
ESTILO_SUBTITULO = "limpio"
Y_SUBTITULO = 1450
TAM_SUBTITULO = 120

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg")
B = {i: os.path.join(D, f"b{i}_hd.jpg") for i in range(1, 9)}

KID = (0.22, 0.48, 0.88)
RIVC = (0.85, 0.22, 0.22)
BOSSC = (0.45, 0.32, 0.22)
NAVY = (0.15, 0.20, 0.35)
GREEN = (0.30, 0.88, 0.45)
CYAN = (0.35, 0.85, 1.0)


def kid(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=KID, hat="cap", hatcol=(1.0, 0.80, 0.20), k=1, **kw)


def boss(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=BOSSC, hat="cap", hatcol=NAVY, mustache=True, tie=(0.80, 0.10, 0.10), k=3, **kw)


def rival(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=RIVC, hat="beanie", hatcol=(0.95, 0.95, 0.97), k=5, **kw)


def zk(lt, dur, z0, z1):
    return keyframes(lt, [(0, z0), (dur, z1)])


def mp(x, y, zoom, cx, cy):
    """Punto del fondo -> punto en pantalla tras bg(zoom, cx, cy)."""
    return cx + zoom * (x - cx), cy + zoom * (y - cy)


def hand(x, y, s, a):
    th = math.radians(-65 + 150 * a)
    return x + s * (72 + math.cos(th) * 125), y + s * (-275 - math.sin(th) * 125), th


def hammer(ctx, x, y, s, a):
    hx, hy, th = hand(x, y, s, a)
    dx, dy = math.cos(th), -math.sin(th)
    ex, ey = hx + dx * 190 * s, hy + dy * 190 * s
    ctx.new_path(); ctx.move_to(hx, hy); ctx.line_to(ex, ey); stroke(ctx, (0.55, 0.35, 0.18), 20 * s)
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(math.atan2(dy, dx) + math.pi / 2)
    rrect(ctx, -85 * s, -40 * s, 170 * s, 80 * s, 14 * s); fill_ink(ctx, (0.55, 0.58, 0.64), 6)
    ctx.restore()
    return ex, ey


def smooth_ball(ctx, x, y, r, a=1.0):
    """Pelota lisa y brillante (tapa los hoyuelos que dibuja la IA)."""
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, r * 0.05, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.6, 0.94, 0.95, 0.97, a)
    g.add_color_stop_rgba(1, 0.70, 0.72, 0.78, a)
    circle(ctx, x, y, r); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(x - r * 0.35, y - r * 0.42); ctx.scale(1, 0.6)
    circle(ctx, 0, 0, r * 0.28); fill(ctx, WHITE, 0.85 * a); ctx.restore()


def dents(ctx, x, y, r, n):
    pts = [(-0.35, -0.3), (0.25, -0.35), (0.0, 0.05), (-0.4, 0.25), (0.35, 0.2), (0.05, -0.6), (-0.1, 0.5), (0.5, -0.05)]
    for i in range(min(n, len(pts))):
        px, py = pts[i]
        ctx.save(); ctx.translate(x + px * r, y + py * r); ctx.scale(1, 0.8)
        circle(ctx, 0, 0, r * 0.13); fill(ctx, (0.45, 0.47, 0.52), 0.85)
        circle(ctx, -r * 0.03, -r * 0.03, r * 0.08); fill(ctx, (0.30, 0.32, 0.36), 0.6)
        ctx.restore()


def swirls(ctx, x, y, rad, T, col, a, n=5, seed=0):
    for i in range(n):
        ang = seed + i * 2.399
        px = x + math.cos(ang) * rad * 0.55
        py = y + abs(math.sin(ang)) * rad * 0.7
        rr = rad * (0.22 + 0.08 * (i % 3))
        ctx.save(); ctx.translate(px, py); ctx.rotate(T * (3 + i) * (1 if i % 2 else -1))
        for k in range(3):
            ctx.new_sub_path(); ctx.arc(0, 0, rr * (0.4 + 0.3 * k), 0, math.pi * 1.4)
            stroke(ctx, col, 7, a * (0.9 - 0.2 * k))
        ctx.restore()


HOOK_HITS = [0.15, 0.55, 0.95]


def hook_frame(ctx, lt, T, zoom):
    cx, cy = 540, 1150
    bg(ctx, B[1], zoom=zoom, cx=cx, cy=cy)
    bx, by = mp(558, 1307, zoom, cx, cy)
    r = 155 * zoom
    hits = sum(1 for h in HOOK_HITS if T >= h)
    dents(ctx, bx, by, r, hits * 2)
    # martillo: arriba y abajo, golpe en cada HOOK_HITS
    ph = min([T - h for h in HOOK_HITS if T >= h] + [9])
    up = 1.0 if T < HOOK_HITS[0] - 0.15 else (0.45 + 0.55 * ease(clamp(ph / 0.3)) if ph < 9 else 0.45)
    if T < HOOK_HITS[0]:
        up = 1.0 - 0.55 * ease(clamp((T - (HOOK_HITS[0] - 0.15)) / 0.15))
    kx = 130
    kid(ctx, kx, 1700, 1.1, T, arm2=up, look=0.6, mood="happy")
    hammer(ctx, kx, 1700, 1.1, up)
    for h in HOOK_HITS:
        if 0 <= T - h < 0.3:
            stamp(ctx, "BONK!", bx + 150, by - 230, (T - h) / 0.12, col=YELLOW, size=70)


# 0.03 "This guy smashed dents into his golf ball on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.10:
        hook_frame(ctx, lt, T, zk(lt, 1.10, 1.08, 1.0))
    else:   # "dents" -> corte: primer plano de la pelota abollada
        z = keyframes(lt - 1.10, [(0, 1.45), (dur - 1.10, 1.3)])
        bg(ctx, B[3], zoom=z, cx=484, cy=800)
        a = pop(lt, 1.18)
        ctx.save(); ctx.set_line_width(12); ctx.set_source_rgba(1, 0.2, 0.2, a)
        ctx.arc(484, 790, 300 * (0.6 + 0.4 * a), 0, math.tau); ctx.stroke(); ctx.restore()
    gancho(ctx, ["WHY DO GOLF BALLS", ("HAVE DENTS?", WHITE)], T, t_fin=2.95, size=96)


# 3.18 "See, two companies are racing to make the golf ball that flies the farthest."
def e2(ctx, lt, dur, T):
    bg(ctx, B[2], zoom=zk(lt, dur, 1.15, 1.02), cx=540, cy=800)
    label(ctx, "THE KID", 300, 380, pop(lt, 0.2), rgb=KID, size=50)
    label(ctx, "RIVAL", 800, 380, pop(lt, 0.4), rgb=RIVC, size=50)
    if T > 5.80:
        label(ctx, "FARTHEST BALL WINS", W / 2, 250, pop(lt, 5.80 - 3.18), rgb=YELLOW, size=48)


# 6.80 "His boss grabs the ball. Kid, you ruined it. It looks like the moon."
def e3(ctx, lt, dur, T):
    bg(ctx, B[3], zoom=zk(lt, dur, 1.05, 1.15), cx=484, cy=800, blur=3)
    if T > 9.65:
        icon(ctx, "🌕", 484, 790, 330, pop(lt, 9.65 - 6.80))
    boss(ctx, 230, 1700, 1.1, T, mood="shock" if T > 9.3 else "angry", arm2=0.55 if T > 7.3 else 0.0, look=0.6,
         talk=8.1 < T < 10.4)
    kid(ctx, 870, 1700, 0.95, T, mood="normal", look=-0.6)
    bubble(ctx, "KID, YOU RUINED IT!", W / 2, 300, pop(lt, 8.16 - 6.80), size=46)


# 10.40 "The other company makes a perfect, smooth, shiny ball. Polished. Flawless. Everybody loves it."
def e4(ctx, lt, dur, T):
    z = zk(lt, dur, 1.0, 1.1)
    bg(ctx, B[4], zoom=z, cx=536, cy=780)
    smooth_ball(ctx, 536, 780, 200 * z)
    for k in range(4):
        tw = 0.6 + 0.4 * math.sin(T * 6 + k * 1.7)
        icon(ctx, "✨", 536 + math.cos(k * 1.6) * 260 * z, 780 + math.sin(k * 1.6) * 240 * z, 90 * tw, 1.0)
    rival(ctx, 820, 1700, 1.1, T, mood="smug", arm=0.8 if T > 11.69 else 0.1, look=-0.5)
    if T > 12.27:
        label(ctx, "SMOOTH", 260, 300, pop(lt, 12.27 - 10.40), rgb=RIVC, size=50)
    if T > 13.39:
        label(ctx, "POLISHED", 260, 420, pop(lt, 13.39 - 10.40), rgb=WHITE, size=46)
    if T > 14.03:
        label(ctx, "FLAWLESS", 260, 540, pop(lt, 14.03 - 10.40), rgb=YELLOW, size=46)
    if T > 14.73:
        for k in range(3):
            icon(ctx, "❤️", 330 + k * 150, 1150 - 30 * math.sin(T * 3 + k), 110, pop(lt, 14.73 - 10.40 + 0.15 * k))


# 15.83 "Then the big contest."
def e5(ctx, lt, dur, T):
    bg(ctx, B[5], zoom=zk(lt, dur, 1.05, 1.2), cx=540, cy=1100, shake=0.3, T=T)
    label(ctx, "THE BIG CONTEST", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=56)
    rival(ctx, 230, 1720, 0.9, T, mood="smug", arm2=0.9)
    kid(ctx, 850, 1720, 0.9, T, mood="happy", arm=0.9)


# 17.33 "The smooth ball flies a hundred yards and drops."
def e6(ctx, lt, dur, T):
    z = zk(lt, dur, 1.35, 1.45)
    cx, cy = 562, 1900
    bg(ctx, B[6], zoom=z, cx=cx, cy=cy, shake=0.5 if T > 19.6 else 0.0, T=T)
    bx, by = mp(562, 1440, z, cx, cy)
    smooth_ball(ctx, bx, by, 275 * z)
    if T > 18.43:
        label(ctx, "100 YARDS", W / 2, 300, pop(lt, 18.43 - 17.33), rgb=WHITE, size=56)
    if T > 19.60:
        stamp(ctx, "DROPS", W / 2, 520, (T - 19.60) / 0.25, size=90)


# 19.79 "The kid's dented ball keeps going. Almost twice as far."
def e7(ctx, lt, dur, T):
    bg(ctx, B[7], zoom=zk(lt, dur, 1.0, 1.15), cx=549, cy=834, shake=0.2, T=T)
    label(ctx, "THE KID'S BALL", W / 2, 260, pop(lt, 0.2), rgb=KID, size=50)
    kid(ctx, 260, 1720, 1.0, T, arm=0.95, arm2=0.9 + 0.08 * math.sin(T * 8), mood="happy")
    if T > 21.91:
        stamp(ctx, "2X FARTHER", 700, 1230, (T - 21.91) / 0.25, col=(0.30, 0.78, 0.40), size=86)


# 22.83 "You see, a smooth ball leaves a huge pocket of swirling air behind it, and that pocket drags it back.
#        The dents make the air hug the ball longer, so the pocket gets tiny."
def e8(ctx, lt, dur, T):
    bg(ctx, B[8], zoom=1.0, cx=540, cy=960)
    bx, by, r = 531, 1115, 130
    dimples = T > 28.02
    if not dimples:
        smooth_ball(ctx, bx, by, r)
        label(ctx, "SMOOTH BALL", W / 2, 260, pop(lt, 23.37 - 22.83), rgb=RIVC, size=50)
        if T > 24.69:
            a = pop(lt, 24.69 - 22.83)
            swirls(ctx, bx, by + r + 40, 260 * a, T, RED, a, n=6)
        if T > 27.02:
            a = pop(lt, 27.02 - 22.83)
            ctx.new_path(); ctx.move_to(bx + 220, by - 60); ctx.line_to(bx + 220, by + 200); stroke(ctx, RED, 18, a)
            ctx.move_to(bx + 190, by + 160); ctx.line_to(bx + 220, by + 210); ctx.line_to(bx + 250, by + 160)
            stroke(ctx, RED, 18, a)
            label(ctx, "DRAG", bx + 220, by - 120, a, rgb=RED, size=50)
    else:
        label(ctx, "DIMPLED BALL", W / 2, 260, pop(lt, 28.02 - 22.83), rgb=GREEN, size=50)
        sz = 1.0 - 0.65 * ease(clamp((T - 29.2) / 1.2))
        swirls(ctx, bx, by + r + 10, 260 * sz, T, GREEN, 0.95, n=4, seed=1)
        if T > 28.91:   # el aire "abraza" la pelota
            a = pop(lt, 28.91 - 22.83)
            ctx.new_path(); ctx.arc(bx, by, r + 24, -math.pi, 0.0); stroke(ctx, CYAN, 10, a)
            ctx.new_path(); ctx.arc(bx, by, r + 24, 0.0, 0.9); stroke(ctx, CYAN, 10, a)
            ctx.new_path(); ctx.arc_negative(bx, by, r + 24, math.pi, math.pi - 0.9); stroke(ctx, CYAN, 10, a)
            label(ctx, "AIR HUGS THE BALL", W / 2, 380, a, rgb=CYAN, size=46)
        if T > 30.80:
            stamp(ctx, "TINY", bx + 240, by + 200, (T - 30.80) / 0.25, col=(0.30, 0.78, 0.40), size=80)


def boat(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -70); ctx.curve_to(40, -30, 40, 50, 30, 70); ctx.line_to(-30, 70); ctx.curve_to(-40, 50, -40, -30, 0, -70)
    ctx.close_path(); fill_ink(ctx, WHITE, 5)
    rrect(ctx, -18, -10, 36, 40, 6); fill(ctx, (0.25, 0.48, 0.88))
    ctx.restore()


# 31.17 "Like a boat with a small wake instead of a giant one."
def e9(ctx, lt, dur, T):
    bg(ctx, B[8], zoom=1.0, cx=540, cy=960, blur=6, dark=0.5)
    ctx.set_source_rgba(0.05, 0.25, 0.45, 0.55); ctx.paint()
    label(ctx, "LIKE A BOAT", W / 2, 250, pop(lt, 0.15), rgb=WHITE, size=54)
    p = ease(clamp((T - 31.4) / 1.2))
    for (x, spread, col, txt, t0) in ((300, 230, RED, "GIANT WAKE", 32.96), (780, 55, GREEN, "SMALL WAKE", 31.89)):
        a = pop(lt, t0 - 31.17)
        for sx in (-1, 1):
            ctx.new_path(); ctx.move_to(x, 700); ctx.line_to(x + sx * spread * p, 640 + 600 * p); stroke(ctx, col, 12, a)
        boat(ctx, x, 600, 1.7)
        label(ctx, txt, x, 400, a, rgb=col, size=42)


# 33.48 "In other words, the dents weren't damage. They were distance."
def e10(ctx, lt, dur, T):
    bg(ctx, B[7], zoom=punch(lt, big=1.5, end=1.3, dur=dur), cx=549, cy=834)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    if T > 35.26:
        stamp(ctx, "NOT DAMAGE", W / 2, 320, (T - 35.26) / 0.25, size=96)
    if T > 36.24:
        stamp(ctx, "DISTANCE", W / 2, 1250, (T - 36.24) / 0.25, col=(0.30, 0.78, 0.40), size=110)


# 36.49 "That's why every golf ball is covered in dimples."
def e11(ctx, lt, dur, T):
    bg(ctx, B[1], zoom=zk(lt, dur, 1.6, 1.9), cx=540, cy=1300)
    label(ctx, "EVERY GOLF BALL", W / 2, 300, pop(lt, 36.89 - 36.49), rgb=YELLOW, size=54)
    if T > 38.22:
        label(ctx, "300+ DIMPLES", W / 2, 420, pop(lt, 38.22 - 36.49), rgb=GREEN, size=54)


# 38.74 "Because, just like" -> bucle (mismo encuadre que el fotograma 0, el martillo arriba)
def e12(ctx, lt, dur, T):
    hook_frame(ctx, lt, -1.0, 1.08)


ESCENAS = [(0.0, e1), (3.18, e2), (6.80, e3), (10.40, e4), (15.83, e5), (17.33, e6), (19.79, e7), (22.83, e8),
           (31.17, e9), (33.48, e10), (36.49, e11), (38.74, e12)]

SFX = [(0.15, "thud"), (0.55, "thud"), (0.95, "thud"), (1.10, "whoosh"), (1.2, "pop"), (3.1, "whoosh"), (3.4, "pop"),
       (3.6, "pop"), (5.8, "ding"), (6.75, "whoosh"), (8.16, "drum"), (9.65, "pop"), (10.35, "whoosh"),
       (12.27, "ding"), (13.39, "pop"), (14.03, "pop"), (14.73, "pop"), (15.8, "whoosh"), (16.2, "rise"),
       (17.3, "whoosh"), (18.43, "tick"), (19.60, "thud"), (19.75, "whoosh"), (20.2, "rise"), (21.91, "ding"),
       (22.8, "whoosh"), (24.69, "rise"), (27.02, "thud"), (28.0, "pop"), (28.91, "ding"), (30.80, "thud"),
       (31.15, "whoosh"), (31.89, "pop"), (32.96, "pop"), (33.45, "whoosh"), (35.26, "thud"), (36.24, "thud"),
       (36.45, "whoosh"), (38.22, "pop"), (38.7, "whoosh")]


def MINIATURA(ctx):
    bg(ctx, B[3], zoom=1.35, cx=484, cy=800)
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY DO GOLF BALLS", ("HAVE DENTS?", WHITE)], y=260, size=130)
    thumb_circle(ctx, 484, 795, 300, 300)
