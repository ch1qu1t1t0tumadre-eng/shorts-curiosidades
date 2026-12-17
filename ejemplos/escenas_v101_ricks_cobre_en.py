"""v101 (EN) — FORMATO «RICKS CLIPS»: por qué los barcos de madera se forraban de cobre (contra la broma/teredo
y los percebes; la Royal Navy forró toda la flota en 1778; de ahí «copper-bottomed»)."""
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

KIDC = (0.15, 0.45, 0.78)
REDC = (0.82, 0.18, 0.16)
ADMC = (0.14, 0.18, 0.36)
GOLD = (1.0, 0.80, 0.20)
OK = (0.30, 0.85, 0.40)
COPPER = (0.88, 0.42, 0.14)

SFX = [
    (0.25, "sfx/hammer.mp3"),
    (2.0, "sfx/hammer.mp3"),
    (6.08, "sfx/laugh.mp3"),
    (7.49, "pop"),
    (9.39, "thud"),
    (10.51, "pop"), (11.26, "pop"),
    (13.61, "pop"), (14.27, "pop"), (14.71, "pop"),
    (17.76, "ding"),
    (19.11, "tick"), (19.53, "tick"), (21.07, "thud"), (21.89, "thud"),
    (24.87, "squish"),
    (27.6, "sfx/leak.mp3"),
    (31.13, "sfx/cheer.mp3"),
    (34.16, "rise"),
    (36.45, "pop"), (37.0, "pop"),
    (39.22, "ding"),
    (42.67, "bell"),
    (44.30, "ding"),
]


def kid(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=KIDC, hat="cap", hatcol=(0.10, 0.12, 0.25), k=1, **kw)


def rival(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "smug")
    egg(ctx, x, y, s, T, coat=REDC, hat="cap", hatcol=(0.25, 0.06, 0.06), k=5, **kw)


def admiral(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "angry")
    egg(ctx, x, y, s, T, coat=ADMC, hat="bicorne", hatcol=(0.08, 0.08, 0.10), mustache=True, k=3, **kw)


def sailor(ctx, x, y, s, T, k=0, **kw):
    cols = [(0.90, 0.90, 0.92), (0.35, 0.50, 0.80), (0.75, 0.30, 0.30), (0.40, 0.65, 0.45)]
    kw.setdefault("mood", "normal")
    egg(ctx, x, y, s, T, coat=cols[k % 4], hat="beanie", hatcol=(0.15, 0.20, 0.45) if k % 2 else (0.85, 0.20, 0.20), k=k, **kw)


def zk(lt, dur, z0, z1):
    return keyframes(lt, [(0, z0), (max(dur, 0.1), z1)])


def ap(lt, t0, d=0.3):
    return pop(lt, t0, d)


# casco del barco en b1 (dique seco), coordenadas 1080x1920
HULL = [(330, 1000), (760, 1000), (735, 1180), (690, 1330), (600, 1430), (545, 1450), (490, 1430), (400, 1330), (355, 1180)]


def hull_path(ctx):
    ctx.new_path(); ctx.move_to(*HULL[0])
    for p in HULL[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def copper_plates(ctx, frac, shine=0.0):
    """Planchas de cobre que cubren el casco de abajo arriba (frac 0..1)."""
    if frac <= 0:
        return
    ctx.save(); hull_path(ctx); ctx.clip()
    top = 1450 - 470 * frac
    for r in range(14):
        y = 1450 - r * 36
        if y < top:
            break
        for c in range(14):
            x = 320 + c * 34 + (r % 2) * 17
            rrect(ctx, x, y - 32, 34, 34, 5)
            k = 0.85 + 0.15 * math.sin(c * 1.7 + r)
            ctx.set_source_rgb(COPPER[0] * k, COPPER[1] * k, COPPER[2] * k); ctx.fill_preserve(); ctx.set_source_rgb(0.40, 0.18, 0.06); ctx.set_line_width(3); ctx.stroke()
    if shine > 0:
        g = cairo.LinearGradient(300, 1000, 800, 1450)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 0.95, 0.8, 0.15 * shine); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.rectangle(300, 950, 500, 520); ctx.set_source(g); ctx.fill()
    ctx.restore()


def hammer(ctx, x, y, s, T):
    a = 0.5 + 0.5 * math.sin(T * 12)
    th = math.radians(20 + 70 * a)
    hx, hy = x + 70 * s, y - 330 * s
    ex, ey = hx + math.cos(th) * 150 * s, hy - math.sin(th) * 150 * s
    ctx.move_to(hx, hy); ctx.line_to(ex, ey); stroke(ctx, (0.55, 0.35, 0.18), 16 * s)
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(-th)
    rrect(ctx, -20 * s, -45 * s, 40 * s, 90 * s, 8 * s); fill_ink(ctx, (0.55, 0.58, 0.64), 5)
    ctx.restore()


def e1(ctx, lt, dur, T):   # 0.00 nailed copper sheets all over the bottom of his wooden ship
    z = zk(lt, dur, 1.25, 1.10)
    ctx.save(); ctx.translate(545, 1250); ctx.scale(z, z); ctx.translate(-545, -1250)
    bg(ctx, B[1], zoom=1.0)
    copper_plates(ctx, keyframes(lt, [(0, 0.35), (3.6, 0.85)]))
    ctx.restore()
    kid(ctx, 800, 1890, 1.05, T, arm2=0.3, look=-0.6)
    hammer(ctx, 800, 1890, 1.05, T)
e1.cap_y = 700


def e2(ctx, lt, dur, T):   # 3.66 The part nobody ever sees.
    z = zk(lt, dur, 1.25, 1.45)
    ctx.save(); ctx.translate(545, 1250); ctx.scale(z, z); ctx.translate(-545, -1250)
    bg(ctx, B[1], zoom=1.0)
    copper_plates(ctx, 1.0, shine=0.5 + 0.5 * math.sin(T * 3))
    ctx.restore()
    # línea de flotación: todo lo de abajo queda bajo el agua
    wl = 1080
    ctx.rectangle(0, wl, W, H - wl); ctx.set_source_rgba(0.10, 0.35, 0.60, 0.35 * ap(lt, 0.2)); ctx.fill()
    ctx.move_to(0, wl); ctx.line_to(W, wl); stroke(ctx, WHITE, 8, ap(lt, 0.2))
    if T >= 4.42:
        label(ctx, "UNDERWATER", 540, wl + 90, ap(lt, 4.42 - 3.66), rgb=(0.40, 0.75, 1.0), size=56)
        icon(ctx, "👀", 880, 700, 140, ap(lt, 4.42 - 3.66))
        check(ctx, 1000, 700, 0.9, ap(lt, 4.6 - 3.66), ok=False)
e2.cap_y = 640


def e3(ctx, lt, dur, T):   # 5.18 The whole harbor laughed.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.06, 1.16), cx=540, cy=1500)
    lau = T >= 6.08
    for i, (x, y, s) in enumerate([(180, 1870, 0.70), (420, 1760, 0.58), (660, 1780, 0.60), (900, 1880, 0.72)]):
        hop = abs(math.sin(T * 14 + i)) * 18 if lau else 0
        sailor(ctx, x, y - hop, s, T, k=i, mood="happy" if lau else "normal", arm=0.8 if lau else 0.1, look=0.5 if x < 540 else -0.5)
        if lau:
            icon(ctx, "😂", x, y - 560 * s - 110, 100, ap(lt, 6.08 - 5.18 + i * 0.07))


def bill(ctx, x, y, a, T):
    if a <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a); ctx.rotate(0.05 * math.sin(T * 2))
    h = 520 * clamp(a * 1.2)
    rrect(ctx, -170, -40, 340, h, 10); fill_ink(ctx, (0.97, 0.93, 0.80), 5)
    for j in range(6):
        if 20 + j * 70 < h - 40:
            ctx.move_to(-130, 20 + j * 70); ctx.line_to(60, 20 + j * 70); stroke(ctx, (0.55, 0.50, 0.40), 6)
            text(ctx, "£", 110, 36 + j * 70, 46, (0.70, 0.15, 0.10), shadow=False)
    ctx.restore()


def e4(ctx, lt, dur, T):   # 6.54 His admiral saw the bill.
    bg(ctx, B[9], zoom=zk(lt, dur, 1.10, 1.22), cx=540, cy=1400)
    admiral(ctx, 380, 1900, 1.15, T, mood="shock" if T >= 7.49 else "normal", arm2=0.55)
    if T >= 7.28:
        bill(ctx, 780, 1100, ap(lt, 7.28 - 6.54, 0.5), T)
        label(ctx, "THE BILL", 780, 1000, ap(lt, 7.49 - 6.54), rgb=RED, size=54)
e4.cap_y = 640


def e5(ctx, lt, dur, T):   # 7.74 Kid, you just sank a fortune underwater. Copper is for pots, not boats.
    bg(ctx, B[9], zoom=zk(lt, dur, 1.18, 1.10), cx=540, cy=1400)
    admiral(ctx, 330, 1890, 1.0, T, talk=True, arm2=0.6, look=0.7)
    kid(ctx, 800, 1890, 0.82, T, mood="sad", look=-0.6)
    if T >= 8.91 and T < 9.93:
        icon(ctx, "💰", 560, 1150 + 260 * ease(clamp((T - 9.0) / 0.9)), 160, ap(lt, 8.91 - 7.74))
    if T >= 10.51:
        icon(ctx, "🍲", 360, 1180, 150, ap(lt, 10.51 - 7.74))
        check(ctx, 470, 1100, 0.8, ap(lt, 10.6 - 7.74), ok=True)
    if T >= 11.26:
        icon(ctx, "⛵", 760, 1180, 150, ap(lt, 11.26 - 7.74))
        check(ctx, 870, 1100, 0.8, ap(lt, 11.35 - 7.74), ok=False)
e5.cap_y = 700


def e6(ctx, lt, dur, T):   # 11.70 The rival captain kept his hull bare. Smooth, cheap, and lighter. Everybody bet on him.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.12, 1.02), cx=540, cy=1400)
    rival(ctx, 540, 1900, 1.15, T, arm2=0.7 if T >= 15.05 else 0.2)
    for (t0, s, y) in [(13.61, "SMOOTH", 1000), (14.27, "CHEAP", 1100), (14.71, "LIGHTER", 1200)]:
        if T >= t0:
            label(ctx, s, 870, y, ap(lt, t0 - 11.70), rgb=GOLD, size=50)
    if T >= 15.05:
        for i in range(3):
            icon(ctx, "💰", 150 + i * 90, 1250 - i * 60, 100, ap(lt, 15.05 - 11.70 + i * 0.1))
e6.cap_y = 700


def e7(ctx, lt, dur, T):   # 16.06 Then they both sailed south, into warm water.
    z = zk(lt, dur, 1.05, 1.15)
    ctx.save(); ctx.translate(0, 12 * math.sin(T * 1.6))
    bg(ctx, B[3], zoom=z, cx=540, cy=1000)
    ctx.restore()
    label(ctx, "KID", 230, 1250, ap(lt, 0.2), rgb=KIDC, size=56)
    label(ctx, "RIVAL", 850, 1250, ap(lt, 0.35), rgb=REDC, size=56)
    if T >= 17.76:
        icon(ctx, "🌡️", 540, 420, 170, ap(lt, 17.76 - 16.06))
        label(ctx, "WARM WATER", 540, 560, ap(lt, 17.9 - 16.06), rgb=(1.0, 0.55, 0.25), size=52)
e7.cap_y = 1500


def e8(ctx, lt, dur, T):   # 18.44 Month one, nothing. Month three, the rival's ship got slower.
    z = zk(lt, dur, 1.15, 1.35)
    bg(ctx, B[3], zoom=z, cx=820, cy=1000)
    m = "MONTH 1" if T < 19.53 else "MONTH 3"
    cal(ctx, 220, 420, 1.2, m.split()[0], m.split()[1], col=RED)
    lvl = 0.9 if T < 19.53 else keyframes(T - 19.53, [(0, 0.85), (2.0, 0.35)])
    gauge(ctx, 820, 1500, 1.1, lvl, label="SPEED", a=ap(lt, 0.3))
    if T >= 21.07:
        label(ctx, "SLOWER", 820, 1250, ap(lt, 21.07 - 18.44), rgb=RED, size=56)
e8.cap_y = 760


def e9(ctx, lt, dur, T):   # 21.54 And slower.
    bg(ctx, B[4], zoom=zk(lt, dur, 1.0, 1.25), cx=600, cy=900)
    label(ctx, "BARNACLES", 540, 1500, ap(lt, 0.2), rgb=OK, size=60)
e9.cap_y = 1700


def e10(ctx, lt, dur, T):  # 22.41 Month six, his crew found holes in the planks. Tiny worms were eating the ship from the inside.
    bg(ctx, B[5], zoom=zk(lt, dur, 1.0, 1.3), cx=500, cy=800)
    cal(ctx, 220, 420, 1.2, "MONTH", "6", col=RED)
    if T >= 23.83:
        ring(ctx, 560, 560, 160, ap(lt, 23.83 - 22.41))
    if T >= 24.87:
        label(ctx, "SHIPWORMS", 540, 1300, ap(lt, 24.87 - 22.41), rgb=RED, size=62)
    sailor(ctx, 860, 1930, 0.9, T, k=0, mood="shock", arm=1, arm2=1)
e10.cap_y = 1500


def e11(ctx, lt, dur, T):  # 27.17 On the way home, it leaked so badly they barely made port.
    bg(ctx, B[6], zoom=zk(lt, dur, 1.05, 1.15), cx=540, cy=1300, shake=0.8, T=T)
    for i, x in enumerate((300, 760)):
        bob = abs(math.sin(T * 8 + i * 2)) * 30
        sailor(ctx, x, 1820 - bob, 0.75, T, k=i + 1, mood="shock", arm=0.9 if (T * 2 + i) % 2 < 1 else 0.3, arm2=0.9)
    ctx.rectangle(0, 1700, W, 220); ctx.set_source_rgba(0.15, 0.40, 0.65, 0.55); ctx.fill()
    if T >= 28.01:
        label(ctx, "LEAKING", 540, 520, ap(lt, 28.01 - 27.17), rgb=RED, size=62)
e11.cap_y = 760


def e12(ctx, lt, dur, T):  # 30.04 The kid's ship came back fast, and clean.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.15, 1.05), cx=540, cy=1400)
    cheer = T >= 31.13
    for i, x in enumerate((140, 940)):
        hop = abs(math.sin(T * 12 + i)) * 20 if cheer else 0
        sailor(ctx, x, 1800 - hop, 0.55, T, k=i + 2, mood="happy", arm=0.95 if cheer else 0.2, arm2=0.95 if cheer else 0.2)
    kid(ctx, 540, 1900, 1.1, T, arm=0.9, arm2=0.9, mood="happy")
    if T >= 31.13:
        stamp(ctx, "FAST", 300, 500, (T - 31.13) / 0.25, col=OK, size=110)
    if T >= 31.76:
        stamp(ctx, "CLEAN", 780, 640, (T - 31.76) / 0.25, col=OK, size=110)


def haze(ctx, T, a):
    """Película verdosa (veneno de cobre) pegada a las planchas."""
    if a <= 0.01:
        return
    for i in range(18):
        x = (i * 73 + T * 60) % 1200 - 60
        y = 1180 + 60 * math.sin(i * 1.3 + T)
        g = cairo.RadialGradient(x, y, 10, x, y, 160)
        g.add_color_stop_rgba(0, 0.30, 0.95, 0.60, 0.35 * a); g.add_color_stop_rgba(1, 0.30, 0.95, 0.60, 0)
        ctx.set_source(g); ctx.arc(x, y, 160, 0, math.tau); ctx.fill()


def e13(ctx, lt, dur, T):  # 32.16 copper slowly gives off a thin poison right against the hull.
    bg(ctx, B[7], zoom=zk(lt, dur, 1.0, 1.15), cx=540, cy=1300)
    haze(ctx, T, keyframes(T, [(33.0, 0.0), (34.2, 1.0)]))
    if T >= 34.16:
        label(ctx, "THIN POISON", 540, 1550, ap(lt, 34.16 - 32.16), rgb=OK, size=62)
e13.cap_y = 720


def e14(ctx, lt, dur, T):  # 35.56 Worms and barnacles can't settle on it, so the bottom stays smooth,
    bg(ctx, B[7], zoom=zk(lt, dur, 1.15, 1.30), cx=540, cy=1300)
    haze(ctx, T, 0.8)
    for i, (em, x0) in enumerate((("🐛", 260), ("🦪", 560), ("🐛", 840))):
        t0 = 35.7 + i * 0.35
        if T >= t0:
            p = clamp((T - t0) / 0.6)
            back = clamp((T - t0 - 0.6) / 0.5)
            y = 900 + 380 * ease(p) - 300 * ease(back)
            icon(ctx, em, x0, y, 210, 1.0)
            if back > 0:
                check(ctx, x0 + 90, y - 80, 0.7, back, ok=False)
    if T >= 38.27:
        label(ctx, "SMOOTH", 540, 560, ap(lt, 38.27 - 35.56), rgb=GOLD, size=64)
e14.cap_y = 720


def e15(ctx, lt, dur, T):  # 38.60 like a non-stick pan.
    bg(ctx, B[8], zoom=zk(lt, dur, 1.05, 1.25), cx=610, cy=1450)
    arrow(ctx, 520, 1330, 760, 1300, GOLD, 14, ap(lt, 0.25))
    if T >= 38.74:
        label(ctx, "NON-STICK", 540, 560, ap(lt, 38.74 - 38.60), rgb=GOLD, size=64)
e15.cap_y = 760


def e16(ctx, lt, dur, T):  # 39.53 the best thing you can call something is copper-bottomed.
    z = zk(lt, dur, 1.05, 1.18)
    ctx.save(); ctx.translate(545, 1250); ctx.scale(z, z); ctx.translate(-545, -1250)
    bg(ctx, B[1], zoom=1.0)
    copper_plates(ctx, 1.0, shine=0.5 + 0.5 * math.sin(T * 4))
    ctx.restore()
    if T >= 42.67:
        stamp(ctx, "COPPER-BOTTOMED", 540, 520, (T - 42.67) / 0.25, col=GOLD, size=95)
e16.cap_y = 760


def e17(ctx, lt, dur, T):  # 43.51 The kid's fortune paid for itself.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.05, 1.15), cx=540, cy=1400)
    kid(ctx, 540, 1900, 1.25, T, mood="smug", arm2=0.6)
    rng = random.Random(3)
    for i in range(6):
        t0 = 44.0 + i * 0.1
        if T >= t0:
            p = clamp((T - t0) / 0.8)
            icon(ctx, "🪙", 150 + rng.random() * 780, 300 + 600 * ease(p), 90, 1.0)
e17.cap_y = 640


ESCENAS = [(0.0, e1), (3.66, e2), (5.18, e3), (6.54, e4), (7.74, e5), (11.70, e6), (16.06, e7), (18.44, e8),
           (21.54, e9), (22.41, e10), (27.17, e11), (30.04, e12), (32.16, e13), (35.56, e14), (38.60, e15),
           (39.53, e16), (43.51, e17)]


def MINIATURA(ctx):
    T = 0.3
    ctx.save(); ctx.translate(545, 1250); ctx.scale(1.2, 1.2); ctx.translate(-545, -1250)
    bg(ctx, B[1], zoom=1.0)
    copper_plates(ctx, 1.0, shine=0.2)
    ctx.restore()
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY DID SHIPS", ("WEAR COPPER", WHITE), "UNDERWATER?"], y=300, size=125)
    thumb_circle(ctx, 545, 1260, 330, 300)
