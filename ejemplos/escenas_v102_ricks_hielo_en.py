"""v102 (EN) — FORMATO «RICKS CLIPS»: por qué guardaban el hielo enterrado en serrín (bolsas de aire quieto =
aislante; el hielo de invierno duraba todo el verano; como la espuma de una nevera de playa)."""
import math
import os
import random
from kit import *  # noqa
from estilo_v3 import *  # noqa
from egghead import *  # noqa
from egghistoria import ring, arrow, mp  # noqa

FLASH = False
WHOOSH = True
MUSICA_GAIN = 0.30
FX_GAIN = 0.34
ESTILO_SUBTITULO = "limpio"
Y_SUBTITULO = 960
TAM_SUBTITULO = 118
COLA = 0.6

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg")
B = {i: os.path.join(D, f"b{i}_hd.jpg") for i in range(1, 10)}

KIDC = (0.85, 0.55, 0.20)
REDC = (0.55, 0.20, 0.45)
ICEC = (0.40, 0.42, 0.48)
GOLD = (1.0, 0.80, 0.20)
OK = (0.30, 0.85, 0.40)
ICE = (0.62, 0.85, 1.0)
SAW = (0.88, 0.70, 0.40)

SFX = [
    (0.3, "sfx/shovel.mp3"),
    (3.53, "pop"), (4.04, "pop"), (4.45, "pop"),
    (6.38, "sfx/laugh.mp3"),
    (9.54, "thud"),
    (11.44, "thud"),
    (14.13, "pop"), (14.95, "pop"), (16.14, "pop"),
    (19.26, "rise"),
    (21.52, "tick"), (22.91, "squish"), (24.42, "squish"),
    (26.05, "pop"), (26.59, "pop"), (27.21, "pop"),
    (28.32, "sfx/shovel.mp3"),
    (30.80, "sfx/cheer.mp3"),
    (33.44, "ding"),
    (37.72, "tick"),
    (40.40, "pop"),
    (42.98, "ding"),
    (44.63, "ding"),
]


def kid(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=KIDC, hat="cap", hatcol=(0.45, 0.30, 0.15), k=1, **kw)


def rival(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "smug")
    egg(ctx, x, y, s, T, coat=REDC, hat="bicorne", hatcol=(0.12, 0.10, 0.12), k=5, **kw)


def iceman(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "angry")
    egg(ctx, x, y, s, T, coat=ICEC, hat="beanie", hatcol=(0.20, 0.30, 0.55), mustache=True, k=3, **kw)


def towns(ctx, x, y, s, T, k=0, **kw):
    cols = [(0.35, 0.50, 0.80), (0.75, 0.30, 0.30), (0.40, 0.65, 0.45), (0.70, 0.55, 0.30), (0.55, 0.40, 0.70)]
    kw.setdefault("mood", "normal")
    egg(ctx, x, y, s, T, coat=cols[k % 5], hat=None, k=k, **kw)


def zk(lt, dur, z0, z1):
    return keyframes(lt, [(0, z0), (max(dur, 0.1), z1)])


def ap(lt, t0, d=0.3):
    return pop(lt, t0, d)


def shovel(ctx, x, y, s, T, load=True):
    a = 0.5 + 0.5 * math.sin(T * 5)
    th = math.radians(-30 + 80 * a)
    hx, hy = x - 70 * s, y - 300 * s
    ex, ey = hx - math.cos(th) * 260 * s, hy + math.sin(th) * 200 * s
    ctx.move_to(hx + 40 * s, hy - 60 * s); ctx.line_to(ex, ey); stroke(ctx, (0.55, 0.35, 0.18), 14 * s)
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(-th)
    rrect(ctx, -55 * s, -30 * s, 110 * s, 70 * s, 14 * s); fill_ink(ctx, (0.60, 0.62, 0.68), 5)
    if load:
        circle(ctx, 0, -30 * s, 40 * s); fill(ctx, SAW)
    ctx.restore()
    return ex, ey


def flakes(ctx, x, y, T, n=14, a=1.0, seed=2):
    rng = random.Random(seed)
    for i in range(n):
        p = (T * 1.3 + rng.random()) % 1.0
        fx = x + (rng.random() - 0.5) * 260 + 160 * p
        fy = y - 120 * math.sin(p * math.pi) + 220 * p
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(T * 3 + i)
        rrect(ctx, -9, -4, 18, 8, 3); fill(ctx, SAW, a * (1 - p))
        ctx.restore()


def ice_block(ctx, x, y, w, a=1.0):
    rrect(ctx, x - w / 2, y - w, w, w * 0.9, 12); fill_keep(ctx, ICE, a); stroke(ctx, (0.25, 0.45, 0.65), 5, a)
    ctx.move_to(x - w * 0.3, y - w * 0.8); ctx.line_to(x - w * 0.1, y - w * 0.6); stroke(ctx, WHITE, 6, 0.8 * a)


def e1(ctx, lt, dur, T):   # 0.00 This farmer buried a whole winter of ice in sawdust.
    bg(ctx, B[1], zoom=zk(lt, dur, 1.22, 1.08), cx=420, cy=1250)
    kid(ctx, 820, 1880, 1.05, T, look=-0.6, arm=0.6)
    ex, ey = shovel(ctx, 820, 1880, 1.05, T)
    flakes(ctx, ex - 60, ey, T, 18)
e1.cap_y = 700


def e2(ctx, lt, dur, T):   # 3.53 Dirty, cheap, leftover sawdust from the mill.
    bg(ctx, B[7], zoom=zk(lt, dur, 1.0, 1.2), cx=540, cy=1000)
    for (t0, s, y, col) in [(3.53, "DIRTY", 1250, (0.70, 0.50, 0.30)), (4.04, "CHEAP", 1380, GOLD), (4.45, "LEFTOVER", 1510, RED)]:
        if T >= t0:
            label(ctx, s, 540, y, ap(lt, t0 - 3.53), rgb=col, size=60)
e2.cap_y = 640


def e3(ctx, lt, dur, T):   # 5.86 His neighbors laughed.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.06, 1.16), cx=540, cy=1500)
    lau = T >= 6.38
    for i, (x, y, s) in enumerate([(180, 1870, 0.70), (420, 1760, 0.58), (660, 1780, 0.60), (900, 1880, 0.72)]):
        hop = abs(math.sin(T * 14 + i)) * 18 if lau else 0
        towns(ctx, x, y - hop, s, T, k=i, mood="happy" if lau else "normal", arm=0.8 if lau else 0.1, look=0.5 if x < 540 else -0.5)
        if lau:
            icon(ctx, "😂", x, y - 560 * s - 60, 100, ap(lt, 6.38 - 5.86 + i * 0.07))


def e4(ctx, lt, dur, T):   # 6.85 The iceman shook his head. Kid, you don't wrap ice in garbage. Ice needs clean, cold stone.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.25, 1.15), cx=540, cy=1400)
    sh = math.sin(T * 13) * 0.9 if T < 7.95 else 0.7
    iceman(ctx, 330, 1890, 1.05, T, look=sh, talk=T >= 8.0, arm2=0.6 if T >= 8.0 else 0)
    if T >= 8.0:
        kid(ctx, 800, 1890, 0.82, T, mood="sad", look=-0.6)
    if T >= 9.54:
        icon(ctx, "🗑️", 560, 1180, 150, ap(lt, 9.54 - 6.85))
        check(ctx, 670, 1100, 0.8, ap(lt, 9.6 - 6.85), ok=False)
    if T >= 11.19:
        icon(ctx, "🪨", 300, 1180, 150, ap(lt, 11.19 - 6.85))
        check(ctx, 410, 1100, 0.8, ap(lt, 11.3 - 6.85), ok=True)
e4.cap_y = 700


def e5(ctx, lt, dur, T):   # 11.87 The rival built a beautiful stone ice house. Thick walls, clean blocks, not a speck of sawdust.
    bg(ctx, B[3], zoom=zk(lt, dur, 1.05, 1.18), cx=540, cy=900)
    rival(ctx, 800, 1900, 1.0, T, arm=0.6)
    for (t0, s, y) in [(14.13, "THICK WALLS", 1250), (14.95, "CLEAN BLOCKS", 1370)]:
        if T >= t0:
            label(ctx, s, 330, y, ap(lt, t0 - 11.87), rgb=GOLD, size=52)
    if T >= 16.14:
        label(ctx, "NO SAWDUST", 330, 1490, ap(lt, 16.14 - 11.87), rgb=RED, size=52)
e5.cap_y = 640


def e6(ctx, lt, dur, T):   # 17.09 The whole town stored their ice with him.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.12, 1.05), cx=540, cy=1450)
    off = keyframes(lt, [(0, 0), (dur, 260)])
    for i in range(5):
        x = 40 + i * 210 + off
        y = 1820 - (i % 2) * 70
        towns(ctx, x, y, 0.55, T, k=i, step=T * 6 + i, arm=0.55, arm2=0.55, look=0.6)
        ice_block(ctx, x, y - 330, 120)
    arrow(ctx, 600, 1300, 980, 1300, GOLD, 16, ap(lt, 0.3))
e6.cap_y = 760


def e7(ctx, lt, dur, T):   # 18.98 Then summer came.
    bg(ctx, B[5], zoom=zk(lt, dur, 1.0, 1.12), cx=540, cy=1200)
    icon(ctx, "☀️", 780, 420, 260 * (1 + 0.05 * math.sin(T * 4)), ap(lt, 0.1))
    label(ctx, "SUMMER", 540, 1500, ap(lt, 0.3), rgb=(1.0, 0.55, 0.20), size=70)


def drips(ctx, x0, x1, y, T, a):
    for i in range(8):
        x = x0 + (x1 - x0) * i / 7
        p = (T * 1.2 + i * 0.37) % 1.0
        circle(ctx, x, y + p * 260, 12); fill(ctx, (0.45, 0.75, 1.0), a * (1 - p))


def e8(ctx, lt, dur, T):   # 19.89 June, both houses still full. July, the stone house was dripping.
    bg(ctx, B[3], zoom=zk(lt, dur, 1.15, 1.30), cx=540, cy=800)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1.0, 0.6, 0.2, 0.12 + (0.12 if T >= 21.52 else 0)); ctx.fill()
    m = "JUNE" if T < 21.52 else "JULY"
    cal(ctx, 200, 420, 1.2, m, "☀", col=RED)
    if T >= 20.64 and T < 21.52:
        label(ctx, "STILL FULL", 700, 1500, ap(lt, 20.64 - 19.89), rgb=OK, size=56)
    if T >= 21.52:
        drips(ctx, 380, 700, 820, T, 1.0)
    if T >= 22.91:
        label(ctx, "DRIPPING", 700, 1500, ap(lt, 22.91 - 19.89), rgb=RED, size=60)
e8.cap_y = 1700


def e9(ctx, lt, dur, T):   # 23.34 By August, it was a puddle.
    bg(ctx, B[4], zoom=zk(lt, dur, 1.0, 1.15), cx=520, cy=1300)
    cal(ctx, 200, 420, 1.2, "AUGUST", "☀", col=RED)
    if T >= 24.42:
        stamp(ctx, "PUDDLE", 640, 560, (T - 24.42) / 0.25, col=RED, size=110)


def e10(ctx, lt, dur, T):  # 24.74 The town had no ice for milk, for meat, for the sick.
    bg(ctx, B[5], zoom=zk(lt, dur, 1.12, 1.02), cx=540, cy=1300)
    for i, x in enumerate((220, 540, 860)):
        towns(ctx, x, 1880 - (i % 2) * 40, 0.75, T, k=i, mood="sad")
    for (t0, em, x) in [(26.05, "🥛", 220), (26.59, "🥩", 540), (27.21, "🤒", 860)]:
        if T >= t0:
            icon(ctx, em, x, 1180, 160, ap(lt, t0 - 24.74))
            check(ctx, x + 90, 1100, 0.7, ap(lt, t0 - 24.74 + 0.1), ok=False)
e10.cap_y = 700


def e11(ctx, lt, dur, T):  # 27.56 Then the kid opened his shed. Under the sawdust, the blocks were still solid.
    bg(ctx, B[6], zoom=zk(lt, dur, 1.15, 1.30), cx=420, cy=1250)
    kid(ctx, 840, 1900, 1.0, T, mood="happy" if T >= 30.0 else "normal", arm=0.9 if T >= 30.8 else 0.2, arm2=0.9 if T >= 30.8 else 0.2)
    if T >= 30.80:
        stamp(ctx, "SOLID", 420, 560, (T - 30.80) / 0.25, col=OK, size=120)
e11.cap_y = 760


def e12(ctx, lt, dur, T):  # 31.23 You see, sawdust is full of tiny pockets of trapped air,
    bg(ctx, B[7], zoom=zk(lt, dur, 1.2, 1.45), cx=540, cy=1100)
    if T >= 32.68:
        rng = random.Random(9)
        for i in range(12):
            x, y = 150 + rng.random() * 780, 700 + rng.random() * 900
            r = 30 + rng.random() * 30
            a = ap(lt, 32.68 - 31.23 + i * 0.06)
            ctx.new_path(); ctx.arc(x, y, r * (0.8 + 0.1 * math.sin(T * 3 + i)), 0, math.tau)
            ctx.set_source_rgba(0.75, 0.92, 1.0, 0.35 * a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.9 * a)
            ctx.set_line_width(5); ctx.stroke()
    if T >= 33.44:
        label(ctx, "TRAPPED AIR", 540, 560, ap(lt, 33.44 - 31.23), rgb=(0.55, 0.85, 1.0), size=64)
e12.cap_y = 1700


def e13(ctx, lt, dur, T):  # 34.15 and still air is terrible at carrying heat. So the summer heat crawls in so slowly...
    bg(ctx, B[6], zoom=zk(lt, dur, 1.35, 1.45), cx=300, cy=1300)
    cx, cy = 300, 1300
    for i in range(6):
        ang = math.pi * (0.9 + 0.25 * i)
        R0, R1 = 620, 330
        p = clamp((T - 34.4 - i * 0.15) / 4.0)
        r = R0 - (R0 - R1) * ease(p) * 0.55
        x0, y0 = cx + math.cos(ang) * R0, cy + math.sin(ang) * R0 * 0.8
        x1, y1 = cx + math.cos(ang) * r, cy + math.sin(ang) * r * 0.8
        arrow(ctx, x0 + 300, y0, x1 + 300, y1, (1.0, 0.35, 0.20), 16, 0.95)
    icon(ctx, "🔥", 900, 520, 150, ap(lt, 0.2))
    if T >= 37.72:
        label(ctx, "SO SLOWLY", 540, 700, ap(lt, 37.72 - 34.15), rgb=GOLD, size=64)
e13.cap_y = 1700


def puffy(ctx, x, y, s, T):
    egg(ctx, x, y, s, T, coat=(0.20, 0.55, 0.95), hat="beanie", hatcol=(0.90, 0.25, 0.25), mood="happy", k=2, arm=0.3, arm2=0.3)
    for j in range(4):   # bandas acolchadas del plumífero
        yy = y - (180 + j * 40) * s
        ctx.save(); ctx.translate(x, yy); ctx.scale(1, 0.35)
        circle(ctx, 0, 0, 105 * s); fill_keep(ctx, (0.25, 0.62, 1.0)); stroke(ctx, LINE, 5)
        ctx.restore()


def e14(ctx, lt, dur, T):  # 39.65 Like a puffy winter jacket, but for ice.
    bg(ctx, B[8], zoom=zk(lt, dur, 1.05, 1.15), cx=540, cy=1400)
    puffy(ctx, 540, 1880, 1.25, T)
    if T >= 40.40:
        label(ctx, "PUFFY JACKET", 540, 560, ap(lt, 40.40 - 39.65), rgb=(0.40, 0.75, 1.0), size=64)
e14.cap_y = 760


def e15(ctx, lt, dur, T):  # 41.37 That's why your cooler is filled with foam. It's just trapped air, like the kid's sawdust.
    bg(ctx, B[9], zoom=zk(lt, dur, 1.05, 1.22), cx=520, cy=1300)
    if T >= 42.98:
        label(ctx, "FOAM", 300, 1700, ap(lt, 42.98 - 41.37), rgb=WHITE, size=64)
    if T >= 44.08:
        label(ctx, "= TRAPPED AIR", 640, 1820, ap(lt, 44.08 - 41.37), rgb=(0.55, 0.85, 1.0), size=56)
    if T >= 44.63:
        kid(ctx, 900, 1300, 0.55, T, mood="smug", arm2=0.6)
e15.cap_y = 640


ESCENAS = [(0.0, e1), (3.53, e2), (5.86, e3), (6.85, e4), (11.87, e5), (17.09, e6), (18.98, e7), (19.89, e8),
           (23.34, e9), (24.74, e10), (27.56, e11), (31.23, e12), (34.15, e13), (39.65, e14), (41.37, e15)]


def MINIATURA(ctx):
    bg(ctx, B[6], zoom=1.2, cx=420, cy=1250)
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY DID THEY", ("BURY ICE", WHITE), "IN SAWDUST?"], y=300, size=125)
    thumb_circle(ctx, 600, 1150, 330, 280)
