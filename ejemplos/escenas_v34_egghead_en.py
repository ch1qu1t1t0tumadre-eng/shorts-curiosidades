"""v34 (EN) PRUEBA estilo «EGGHEAD» (fondos 3D con IA + personajes 2D de cabeza de huevo, como los Shorts de
Timeless Momentz que pidió copiar el dueño el 28/11): por qué los barcos grandes tienen una «nariz» (proa de bulbo)."""
import os
from kit import *  # noqa
from estilo_v3 import *  # noqa
from egghead import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
ESTILO_SUBTITULO = "limpio"   # palabra blanca con contorno negro, como en la referencia
Y_SUBTITULO = 1450
TAM_SUBTITULO = 120

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg")
B = {i: os.path.join(D, f"b{i}_hd.jpg") for i in range(1, 9)}

KID = (0.22, 0.48, 0.88)
RIVC = (0.85, 0.22, 0.22)
BOSSC = (0.45, 0.32, 0.22)
NAVY = (0.15, 0.20, 0.35)


def kid(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=KID, hat="helmet", hatcol=(1.0, 0.80, 0.20), k=1, **kw)


def boss(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=BOSSC, hat="cap", hatcol=NAVY, mustache=True, tie=(0.80, 0.10, 0.10), k=3, **kw)


def rival(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=RIVC, hat="beanie", hatcol=(0.95, 0.95, 0.97), k=5, **kw)


def zk(lt, dur, z0, z1):
    return keyframes(lt, [(0, z0), (dur, z1)])


# 0.00 "This guy put a giant nose on his ship on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.36:
        bg(ctx, B[1], zoom=zk(lt, 1.36, 1.22, 1.12), cx=540, cy=1150)
        kid(ctx, 330, 1640, 1.15, T, arm2=0.75, look=0.5)
    else:   # "nose" -> corte: la nariz bajo el agua (corte de casco)
        bg(ctx, B[7], zoom=keyframes(lt - 1.36, [(0, 1.5), (dur - 1.36, 1.35)]), cx=560, cy=1450)
        a = pop(lt, 1.45)
        ctx.save(); ctx.set_line_width(12); ctx.set_source_rgba(1, 0.2, 0.2, a)
        ctx.arc(560, 1460, 260 * (0.6 + 0.4 * a), 0, math.tau); ctx.stroke(); ctx.restore()
    gancho(ctx, ["WHY DO GIANT SHIPS", ("HAVE A NOSE?", WHITE)], T, t_fin=2.9, size=96)


# 3.11 "See, two shipyards are racing to build the fastest cargo ship."
def e2(ctx, lt, dur, T):
    bg(ctx, B[2], zoom=zk(lt, dur, 1.15, 1.02), cx=540, cy=900)
    label(ctx, "THE KID", 290, 420, pop(lt, 0.2), rgb=KID, size=50)
    label(ctx, "RIVAL", 820, 420, pop(lt, 0.4), rgb=RIVC, size=50)
    if T > 5.29:
        label(ctx, "FASTEST SHIP WINS", W / 2, 300, pop(lt, 5.29 - 3.11), rgb=YELLOW, size=48)


# 6.34 "His boss sees the bump under the water. Kid, it looks like a clown nose."
def e3(ctx, lt, dur, T):
    bg(ctx, B[1], zoom=zk(lt, dur, 1.05, 1.15), cx=540, cy=1100, blur=3)
    if T > 9.32:   # nariz de payaso encima del bulbo
        a = pop(lt, 9.32 - 6.34)
        circle(ctx, 545, 1060, 120 * a); fill_ink(ctx, (0.92, 0.12, 0.12), 6)
        circle(ctx, 510, 1020, 30 * a); fill(ctx, WHITE, 0.5)
    boss(ctx, 215, 1700, 1.1, T, mood="shock" if T > 8.2 else "angry", arm2=0.55 if T > 7.0 else 0.0, look=0.6,
         talk=8.2 < T < 10.1)
    kid(ctx, 880, 1700, 0.95, T, mood="normal", look=-0.6)
    bubble(ctx, "KID, IT LOOKS LIKE A CLOWN NOSE!", W / 2, 300, pop(lt, 8.21 - 6.34), size=42)


# 10.16 "The other shipyard builds a perfect, knife-sharp bow. Sleek. Beautiful. Everybody loves it."
def e4(ctx, lt, dur, T):
    bg(ctx, B[3], zoom=zk(lt, dur, 1.0, 1.12), cx=540, cy=900)
    rival(ctx, 790, 1680, 1.15, T, mood="smug", arm=0.8 if T > 12.09 else 0.1, look=-0.5)
    if T > 12.09:
        label(ctx, "KNIFE-SHARP", 330, 300, pop(lt, 12.09 - 10.16), rgb=RIVC, size=50)
    if T > 13.01:
        label(ctx, "SLEEK", 330, 420, pop(lt, 13.01 - 10.16), rgb=WHITE, size=46)
    if T > 14.23:
        for k in range(3):
            icon(ctx, "❤️", 230 + k * 150, 1150 - 30 * math.sin(T * 3 + k), 110, pop(lt, 14.23 - 10.16 + 0.15 * k))


# 15.24 "Then the race begins. Day one, they're neck and neck."
def e5(ctx, lt, dur, T):
    bg(ctx, B[4], zoom=zk(lt, dur, 1.05, 1.18), cx=540, cy=900, shake=0.4, T=T)
    label(ctx, "THE RACE", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=56)
    if T > 16.67:
        cal(ctx, 860, 520, 0.6, "DAY", "1", col=(0.25, 0.55, 0.95))


# 18.17 "Day five, the sharp ship is burning way more fuel."
def e6(ctx, lt, dur, T):
    bg(ctx, B[5], zoom=zk(lt, dur, 1.05, 1.15), cx=540, cy=800, shake=0.8, T=T)
    cal(ctx, 860, 330, 0.6, "DAY", "5", col=RED)
    gauge(ctx, 220, 1130, 1.0, 0.75 - 0.4 * ease(clamp((T - 19.0) / 1.6)), a=pop(lt, 0.3))
    if T > 19.69:
        label(ctx, "BURNING FUEL", 220, 920, pop(lt, 19.69 - 18.17), rgb=RED, size=44)


# 20.88 "Day ten, its tanks run dry. Stuck in the middle of the ocean."
def e7(ctx, lt, dur, T):
    bg(ctx, B[6], zoom=zk(lt, dur, 1.0, 1.12), cx=540, cy=1000)
    cal(ctx, 860, 330, 0.6, "DAY", "10", col=RED)
    gauge(ctx, 220, 1130, 1.0, 0.35 * (1 - ease(clamp((T - 21.3) / 1.0))), a=1.0)
    if T > 22.09:
        stamp(ctx, "EMPTY", 220, 1330, (T - 22.09) / 0.25, size=80)
    if T > 22.84:
        label(ctx, "STUCK", W / 2, 520, pop(lt, 22.84 - 20.88), rgb=WHITE, size=56)


# 24.34 "The kid's ship sails right past."
def e8(ctx, lt, dur, T):
    bg(ctx, B[4], zoom=zk(lt, dur, 1.6, 1.75), cx=560, cy=560, shake=0.3, T=T)
    kid(ctx, 300, 1660, 1.05, T, arm2=0.9 + 0.08 * math.sin(T * 8))
    label(ctx, "THE KID'S SHIP", W / 2, 300, pop(lt, 0.2), rgb=KID, size=50)
    check(ctx, 820, 1250, 1.1, pop(lt, 25.0 - 24.34), ok=True)


# 26.08 "You see, every ship shoves a big wave in front of it, and pushing that wave eats fuel.
#        The bulb makes its own wave that cancels it out."
def e9(ctx, lt, dur, T):
    bg(ctx, B[7], zoom=zk(lt, dur, 1.0, 1.08), cx=540, cy=900)
    wl = 925   # línea del agua en el fondo (aprox.)
    if T > 27.56:   # ola de proa (roja) delante del barco
        a = pop(lt, 27.56 - 26.08) * (1 - ease(clamp((T - 31.84) / 0.8)))
        ctx.move_to(300, wl); ctx.curve_to(420, wl - 150 * a, 660, wl - 150 * a, 780, wl)
        stroke(ctx, RED, 16, a)
        label(ctx, "BIG WAVE = FUEL", W / 2, 300, a, rgb=RED, size=48)
    if T > 30.44:   # ola del bulbo (azul) en contra
        b = pop(lt, 30.44 - 26.08)
        flat = ease(clamp((T - 31.84) / 0.8))
        ctx.move_to(300, wl); ctx.curve_to(420, wl + 150 * b * (1 - flat), 660, wl + 150 * b * (1 - flat), 780, wl)
        stroke(ctx, (0.35, 0.85, 1.0), 16, b)
        label(ctx, "BULB WAVE", W / 2, 1250, b, rgb=(0.35, 0.85, 1.0), size=46)
        if T > 31.84:
            ctx.move_to(300, wl); ctx.line_to(780, wl); stroke(ctx, (0.3, 0.9, 0.45), 14, flat)
            label(ctx, "CANCELED", W / 2, 300, flat, rgb=(0.3, 0.9, 0.45), size=52)


# 32.56 "Like two ripples crashing into each other and going flat."
def e10(ctx, lt, dur, T):
    bg(ctx, B[7], zoom=1.0, cx=540, cy=900, blur=6, dark=0.45)
    p = clamp((T - 32.8) / 2.0)
    for (cx, sg) in ((300, 1), (780, -1)):
        for i in range(4):
            r = 60 + i * 70 + 160 * p
            fade = 1 - ease(clamp((T - 34.4) / 0.8))
            ctx.save(); ctx.translate(cx, 960); ctx.scale(1, 0.45)
            ctx.arc(0, 0, r, 0, math.tau); ctx.restore()
            stroke(ctx, WHITE, 8, (0.9 - i * 0.18) * fade)
    if T > 34.71:
        label(ctx, "FLAT", W / 2, 960, pop(lt, 34.71 - 32.56), rgb=(0.3, 0.9, 0.45), size=70)
    label(ctx, "TWO RIPPLES", W / 2, 300, pop(lt, 33.05 - 32.56), rgb=WHITE, size=52)


# 35.30 "In other words, the nose wasn't ugly. It was free fuel."
def e11(ctx, lt, dur, T):
    bg(ctx, B[1], zoom=punch(lt, big=1.55, end=1.35, dur=dur), cx=545, cy=960)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    if T > 36.59:
        stamp(ctx, "NOT UGLY", W / 2, 320, (T - 36.59) / 0.25, size=100)
    if T > 37.83:
        stamp(ctx, "FREE FUEL", W / 2, 1250, (T - 37.83) / 0.25, col=(0.30, 0.78, 0.40), size=110)


# 38.51 "That's why giant ships have a bulb under the water."
def e12(ctx, lt, dur, T):
    bg(ctx, B[8], zoom=zk(lt, dur, 1.0, 1.15), cx=760, cy=820)
    label(ctx, "GIANT SHIPS", W / 2, 300, pop(lt, 38.91 - 38.51), rgb=YELLOW, size=54)
    if T > 39.91:
        label(ctx, "ALL HAVE A BULB", W / 2, 1250, pop(lt, 39.91 - 38.51), rgb=(0.3, 0.9, 0.45), size=50)


# 40.85 "Because, just like" -> bucle (mismo encuadre que el fotograma 0)
def e13(ctx, lt, dur, T):
    bg(ctx, B[1], zoom=zk(lt, dur, 1.12, 1.22), cx=540, cy=1150)
    kid(ctx, 330, 1640, 1.15, T, arm2=0.75, look=0.5)


ESCENAS = [(0.0, e1), (3.11, e2), (6.34, e3), (10.16, e4), (15.24, e5), (18.17, e6), (20.88, e7), (24.34, e8),
           (26.08, e9), (32.56, e10), (35.30, e11), (38.51, e12), (40.85, e13)]

SFX = [(0.1, "squish"), (1.36, "thud"), (1.5, "pop"), (3.05, "whoosh"), (3.4, "pop"), (3.6, "pop"), (6.3, "whoosh"),
       (8.21, "drum"), (9.32, "squish"), (10.1, "whoosh"), (12.09, "ding"), (14.23, "pop"), (15.2, "whoosh"),
       (15.9, "rise"), (16.67, "tick"), (18.1, "whoosh"), (18.32, "tick"), (19.7, "thud"), (20.8, "whoosh"),
       (21.1, "tick"), (22.09, "thud"), (22.84, "bell"), (24.3, "whoosh"), (25.0, "ding"), (26.0, "whoosh"),
       (27.56, "rise"), (29.6, "thud"), (30.44, "pop"), (31.84, "ding"), (32.5, "whoosh"), (34.71, "ding"),
       (35.25, "thud"), (36.59, "thud"), (37.83, "thud"), (38.45, "whoosh"), (39.91, "pop"), (40.8, "whoosh")]


def MINIATURA(ctx):
    bg(ctx, B[1], zoom=1.25, cx=545, cy=1000)
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY DO SHIPS", ("HAVE A NOSE?", WHITE)], y=260, size=150)
    thumb_circle(ctx, 545, 1000, 280, 330)
