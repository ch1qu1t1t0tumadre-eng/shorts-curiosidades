"""v100 (EN) — FORMATO «RICKS CLIPS» (17/12/2026, orden del dueño: copiar todo lo de @RicksClips3000).
Por qué los soldados rompen el paso al cruzar un puente (resonancia; puente de Broughton, 1831).
Estilo: personajes de cabeza blanca y brazos de palo (egghead) sobre fondos 3D ricos (Seedream 4.5),
un plano nuevo cada ~2,5 s, cámara siempre moviéndose, UNA palabra en el centro, un sonido en cada corte
(whoosh) + efectos reales (risas, ovación, pasos, crujido y chapuzón) de ElevenLabs."""
import math
import os
import random
from kit import *  # noqa
from estilo_v3 import *  # noqa
from egghead import *  # noqa
from egghistoria import ring, arrow, mp  # noqa

FLASH = False
WHOOSH = True                 # Ricks: un sonido en casi cada corte
MUSICA_GAIN = 0.30
FX_GAIN = 0.34
ESTILO_SUBTITULO = "limpio"   # una palabra, blanca, contorno negro, en el CENTRO
Y_SUBTITULO = 960
TAM_SUBTITULO = 118
COLA = 0.6

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg")
B = {i: os.path.join(D, f"b{i}_hd.jpg") for i in range(1, 9)}

GREENC = (0.20, 0.42, 0.26)   # el chico (fusileros, casaca verde)
REDC = (0.82, 0.16, 0.16)     # «la mejor unidad»
GENC = (0.16, 0.20, 0.38)     # el general
GOLD = (1.0, 0.80, 0.20)
OK = (0.30, 0.85, 0.40)

SFX = [
    (7.37, "sfx/laugh.mp3"),
    (9.34, "thud"),
    (15.6, "sfx/march.mp3"),
    (20.85, "sfx/cheer.mp3"),
    (25.66, "pop"), (26.24, "pop"), (26.92, "pop"),
    (28.9, "sfx/march.mp3"),
    (32.45, "sfx/crash.mp3"),
    (38.91, "tick"), (40.2, "tick"), (41.5, "tick"),
    (43.0, "thud"), (43.5, "thud"), (44.0, "thud"), (44.5, "thud"),
    (47.09, "ding"),
    (49.62, "pop"),
    (51.36, "ding"),
]


def kid(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=GREENC, hat="shako", hatcol=(0.10, 0.12, 0.10), k=1, **kw)


def redcoat(ctx, x, y, s, T, k=0, **kw):
    kw.setdefault("mood", "smug")
    egg(ctx, x, y, s, T, coat=REDC, hat="shako", hatcol=(0.08, 0.08, 0.10), k=k, **kw)


def greencoat(ctx, x, y, s, T, k=0, **kw):
    kw.setdefault("mood", "normal")
    egg(ctx, x, y, s, T, coat=GREENC, hat="shako", hatcol=(0.10, 0.12, 0.10), k=k, **kw)


def general(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "angry")
    egg(ctx, x, y, s, T, coat=GENC, hat="bicorne", hatcol=(0.08, 0.08, 0.10), mustache=True, k=3, **kw)


def zk(lt, dur, z0, z1):
    return keyframes(lt, [(0, z0), (max(dur, 0.1), z1)])


def ap(lt, t0, d=0.3):
    return pop(lt, t0, d)


# ---------- tropas ----------
def column_b1(ctx, T, who, insync, n_rows=5, bounce=0.0, near=1820, far=1180, spread=1.0, mood=None):
    """Columna de soldados que cruza el puente de b1 (perspectiva hacia el punto de fuga ~ (540, 880))."""
    rng = random.Random(7)
    items = []
    for r in range(n_rows):
        y = far + (near - far) * (r / max(1, n_rows - 1))
        s = 0.10 + 0.55 * ((y - 950) / 870) ** 1.6
        half = 210 * ((y - 880) / 1040) * spread
        for c in (-1, 1):
            ph = T * 7.0 if insync else T * (5.0 + rng.random() * 3.5) + rng.random() * 6
            items.append((y, 540 + c * half * 0.55, s, ph, rng.random()))
    for (y, x, s, ph, rr) in sorted(items):
        dy = bounce * math.sin(T * 7.0) * (y - 880) / 1040 * 40
        kw = {"step": ph, "rifle": True, "look": -0.2}
        if mood:
            kw["mood"] = mood
        who(ctx, x, y + dy, s, T, k=int(rr * 9), **kw)


def stomp_lines(ctx, x, y, s, a):
    if a <= 0.02:
        return
    for i in (-1, 0, 1):
        ctx.move_to(x + i * 50 * s, y + 10 * s); ctx.line_to(x + i * 90 * s, y + 40 * s)
        stroke(ctx, WHITE, 6 * s + 1, a)


# ---------- escenas ----------
def e1(ctx, lt, dur, T):   # 0.00 el chico manda cruzar el puente «completamente fuera de paso»
    bg(ctx, B[1], zoom=zk(lt, dur, 1.16, 1.04), cx=540, cy=1100)
    column_b1(ctx, T, greencoat, insync=False, n_rows=4, near=1500, far=1120)
    kid(ctx, 820, 1880, 1.12, T, arm2=0.85, talk=True, look=-0.6, step=T * 3)
e1.cap_y = 860


def e2(ctx, lt, dur, T):   # 3.97 Left, right, whatever. Every man on his own beat.
    bg(ctx, B[1], zoom=zk(lt, dur, 1.32, 1.42), cx=540, cy=1500)
    xs = [(300, 1830, 0.62, 5.1, 0.0, "LEFT", 3.97), (560, 1700, 0.50, 7.9, 2.1, "RIGHT", 4.37), (800, 1800, 0.60, 6.2, 4.0, "WHATEVER", 4.68)]
    for (x, y, s, f, p0, lab, t0) in xs:
        greencoat(ctx, x, y, s, T, step=T * f + p0, rifle=True, mood="happy")
        if T >= t0:
            label(ctx, lab, x, y - 640 * s, ap(lt, t0 - 3.97), rgb=GOLD if lab != "WHATEVER" else RED, size=46)
    if T >= 5.20:
        for i, (x, y, s, f, p0, lab, t0) in enumerate(xs):
            icon(ctx, "🎵", x + 90, y - 760 * s + 20 * math.sin(T * f), 90, ap(lt, 5.2 - 3.97 + i * 0.12))
e2.cap_y = 760


def e3(ctx, lt, dur, T):   # 6.59 The other officers laughed.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.06, 1.14), cx=540, cy=1500)
    for i, (x, y, s) in enumerate([(230, 1850, 0.80), (540, 1780, 0.72), (850, 1860, 0.82)]):
        lau = T >= 7.37
        hop = abs(math.sin(T * 14 + i)) * 18 if lau else 0
        redcoat(ctx, x, y - hop, s, T, k=i, mood="happy" if lau else "smug", arm=0.75 if lau else 0.1,
                arm2=0.2, look=(0.5 if x < 540 else -0.5))
        if lau:
            icon(ctx, "😂", x, y - 560 * s - 120, 110, ap(lt, 7.37 - 6.59 + i * 0.08))


def e4(ctx, lt, dur, T):   # 7.88 The general shook his head. Sloppy.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.25, 1.36), cx=330, cy=1250)
    sh = math.sin(T * 13) * 0.9 if T < 9.3 else 0
    general(ctx, 540, 1900, 1.25, T, look=sh, mood="angry")
    if T >= 9.34:
        stamp(ctx, "SLOPPY", 540, 500, (T - 9.34) / 0.25, col=RED, size=120)


def e5(ctx, lt, dur, T):   # 10.07 Kid, an army marches together.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.12, 1.2), cx=540, cy=1400)
    general(ctx, 330, 1880, 1.05, T, talk=True, arm2=0.55, look=0.7)
    kid(ctx, 800, 1880, 0.85, T, mood="sad", look=-0.6)
    if T >= 11.03:
        for i in range(3):
            redcoat(ctx, 160 + i * 120, 1380, 0.22, T, k=i, step=T * 7, rifle=True)
        label(ctx, "TOGETHER", 300, 1180, ap(lt, 11.03 - 10.07), rgb=GOLD, size=44)
e5.cap_y = 780


def e6(ctx, lt, dur, T):   # 11.97 He sent him to the back of the parade.
    bg(ctx, B[2], zoom=zk(lt, dur, 1.0, 1.08), cx=540, cy=1500)
    for r in range(2):
        for c in range(4):
            redcoat(ctx, 200 + c * 230, 1560 + r * 170, 0.34 + r * 0.06, T, k=r * 4 + c, step=T * 7, rifle=True)
    kx = keyframes(lt, [(0, 700), (1.2, 940)])
    kid(ctx, kx, 1900, 0.62, T, mood="sad", step=T * 4)
    if T >= 12.71:
        arrow(ctx, 760, 1330, kx + 20, 1480, RED, 16, ap(lt, 12.71 - 11.97))
        label(ctx, "BACK", 700, 1270, ap(lt, 12.71 - 11.97), rgb=RED, size=48)
e6.cap_y = 760


def e7(ctx, lt, dur, T):   # 13.52 The next morning, the best unit in the country marched over the same bridge.
    bg(ctx, B[7], zoom=zk(lt, dur, 1.05, 1.18), cx=700, cy=1200)
    off = keyframes(lt, [(0, -80), (dur, 220)])
    for r in range(3):
        for c in range(2):
            redcoat(ctx, 250 + c * 150 + off * (0.6 + 0.2 * r), 1500 + r * 150, 0.30 + r * 0.08, T, k=r * 2 + c,
                    step=T * 7, rifle=True, look=0.5)
    if T >= 14.59:
        stamp(ctx, "BEST UNIT", 540, 520, (T - 14.59) / 0.25, col=GOLD, size=110)


def e8(ctx, lt, dur, T):   # 17.31 Perfect step. Every boot hitting the planks at the exact same moment.
    bg(ctx, B[1], zoom=zk(lt, dur, 1.10, 1.22), cx=540, cy=1350)
    column_b1(ctx, T, redcoat, insync=True, n_rows=5, near=1830, far=1150, bounce=0.25)
    hit = max(0.0, math.cos(T * 7.0))   # cuando las botas tocan a la vez
    if T >= 18.34:
        for (x, y, s) in [(420, 1830, 0.65), (660, 1830, 0.65)]:
            stomp_lines(ctx, x, y, s, hit)
    if T >= 19.52:
        label(ctx, "SAME MOMENT", 540, 560, ap(lt, 19.52 - 17.31), rgb=GOLD, size=56)
e8.cap_y = 760


def e9(ctx, lt, dur, T):   # 20.75 The crowd cheered.
    bg(ctx, B[7], zoom=zk(lt, dur, 1.15, 1.05), cx=400, cy=1500)
    cols = [(0.85, 0.55, 0.20), (0.35, 0.55, 0.85), (0.70, 0.30, 0.60), (0.30, 0.65, 0.45), (0.90, 0.75, 0.30)]
    for i in range(7):
        x = 110 + i * 145
        y = 1760 + (i % 2) * 120
        up = T >= 21.41
        hop = abs(math.sin(T * 12 + i)) * 22 if up else 0
        egg(ctx, x, y - hop, 0.42 + (i % 2) * 0.08, T, coat=cols[i % 5], hat=None, mood="happy",
            arm=0.95 if up else 0.2, arm2=0.95 if up else 0.2, k=i)
    if T >= 21.41:
        for i in range(4):
            icon(ctx, "🎉", 200 + i * 230, 1200 - 40 * (i % 2), 90, ap(lt, 21.41 - 20.75 + i * 0.07))


def dip_bg(ctx, lt, dur, T, z, cx, cy, amp):
    """Fondo b3 que «bota»: se desplaza arriba y abajo al ritmo del paso."""
    ctx.save(); ctx.translate(0, amp * math.sin(T * 7.0))
    bg(ctx, B[3], zoom=z, cx=cx, cy=cy)
    ctx.restore()


def deck_b3(t):
    """Punto del tablero de b3 (t = 0 torre lejana … 1 torre cercana), coordenadas 1080×1920."""
    return 330 + (780 - 330) * t, 880 + (1380 - 880) * t


def e10(ctx, lt, dur, T):  # 22.08 Then the general noticed something.
    z = zk(lt, dur, 1.0, 1.08)
    bg(ctx, B[3], zoom=z, cx=540, cy=1100)
    for i in range(8):
        x, y = deck_b3(0.15 + i * 0.09)
        x, y = mp(x, y, z, 540, 1100)
        redcoat(ctx, x, y, 0.13 * z, T, k=i, step=T * 7, rifle=True)
    general(ctx, 250, 1950, 1.0, T, mood="shock" if T >= 23.0 else "normal", look=0.8)
    if T >= 23.0:
        x, y = mp(*deck_b3(0.5), z, 540, 1100)
        ring(ctx, x, y, 230 * z, ap(lt, 23.0 - 22.08))
        icon(ctx, "❗", 250, 1050, 130, ap(lt, 23.0 - 22.08))
e10.cap_y = 640


def e11(ctx, lt, dur, T):  # 24.13 With every step, the bridge dipped. An inch. Then a hand. Then a whole foot.
    k = 0 if T < 25.66 else 1 if T < 26.24 else 2 if T < 26.92 else 3
    amp = [6, 14, 30, 60][k]
    z = zk(lt, dur, 1.30, 1.42)
    dip_bg(ctx, lt, dur, T, z, 560, 1130, amp)
    dy = amp * math.sin(T * 7.0)
    for i in range(7):
        x, y = deck_b3(0.22 + i * 0.09)
        x, y = mp(x, y, z, 560, 1130)
        redcoat(ctx, x, y + dy, 0.17 * z, T, k=i, step=T * 7, rifle=True)
    # regla: cuánto baja
    rx = 940
    rrect(ctx, rx - 22, 1250, 44, 420, 10); fill_ink(ctx, (0.95, 0.85, 0.55), 4)
    for j in range(9):
        ctx.move_to(rx - 22, 1270 + j * 48); ctx.line_to(rx, 1270 + j * 48); stroke(ctx, LINE, 4)
    h = [20, 60, 180, 380][k] * (0.5 + 0.5 * math.sin(T * 7.0))
    arrow(ctx, rx - 80, 1260, rx - 80, 1260 + h + 30, RED, 14)
    for (t0, s, yy) in [(25.66, "AN INCH", 1150), (26.24, "A HAND", 1150), (26.92, "A WHOLE FOOT", 1150)]:
        if T >= t0 and (k == [25.66, 26.24, 26.92].index(t0) + 1):
            label(ctx, s, 640, yy, ap(lt, t0 - 24.13), rgb=GOLD if s != "A WHOLE FOOT" else RED, size=58)
e11.cap_y = 620


def e12(ctx, lt, dur, T):  # 27.94 The soldiers thought it was fun. They started whistling and stomping to the beat.
    ctx.save(); ctx.translate(0, 26 * math.sin(T * 7.0))
    bg(ctx, B[1], zoom=zk(lt, dur, 1.18, 1.30), cx=540, cy=1450)
    ctx.restore()
    column_b1(ctx, T, redcoat, insync=True, n_rows=4, near=1850, far=1300, bounce=0.9, mood="happy")
    if T >= 29.76:
        for i in range(3):
            icon(ctx, "🎵", 250 + i * 290, 1150 - 60 * math.sin(T * 5 + i), 100, ap(lt, 29.76 - 27.94 + i * 0.1))
    if T >= 30.35:
        stomp_lines(ctx, 420, 1850, 0.8, max(0.0, math.cos(T * 7.0)))
        stomp_lines(ctx, 660, 1850, 0.8, max(0.0, math.cos(T * 7.0)))
e12.cap_y = 760


def e13(ctx, lt, dur, T):  # 31.36 [gasps] Then a bolt snapped.
    snap = T >= 32.61
    bg(ctx, B[5], zoom=zk(lt, dur, 1.0, 1.25), cx=330, cy=900, shake=1.4 if snap else 0.3, T=T)
    if snap:
        a = clamp((T - 32.61) / 0.15)
        crack_path(ctx, zig(200, 700, 420, 1100, 7, 40, 3), 12, (0.05, 0.02, 0.02), a)
        crack_path(ctx, zig(300, 850, 120, 1150, 5, 30, 8), 9, (0.05, 0.02, 0.02), a)
        ring(ctx, 300, 900, 300, ap(lt, 32.61 - 31.36))
        stamp(ctx, "SNAP!", 640, 520, (T - 32.61) / 0.25, col=RED, size=130)


def e14(ctx, lt, dur, T):  # 33.01 The whole bridge dropped into the river, with forty soldiers on it.
    bg(ctx, B[4], zoom=zk(lt, dur, 1.12, 1.0), cx=540, cy=1100, shake=keyframes(lt, [(0, 2.0), (1.5, 0.4)]), T=T)
    rng = random.Random(4)
    for i in range(9):
        x0 = 150 + rng.random() * 780
        fall = clamp((lt - i * 0.08) / 0.9)
        y = 700 + rng.random() * 300 + 650 * ease(fall)
        redcoat(ctx, x0, y, 0.22, T, k=i, mood="shock", arm=1, arm2=1, rot=(rng.random() - 0.5) * 2 * fall)
    if T >= 35.24:
        label(ctx, "40 SOLDIERS", 540, 560, ap(lt, 35.24 - 33.01), rgb=RED, size=64)
e14.cap_y = 960


def wave(ctx, x0, x1, y, amp, freq, T, col, w=12, a=1.0):
    ctx.new_path()
    for i in range(121):
        x = x0 + (x1 - x0) * i / 120
        yy = y + amp * math.sin(freq * i / 120 * math.tau - T * 6)
        (ctx.move_to if i == 0 else ctx.line_to)(x, yy)
    stroke(ctx, col, w, a)


def e15(ctx, lt, dur, T):  # 36.32 You see, every bridge has its own rhythm,
    z = zk(lt, dur, 1.06, 1.16)
    ctx.save(); ctx.translate(0, 10 * math.sin(T * 4.0))
    bg(ctx, B[3], zoom=z, cx=560, cy=1100)
    ctx.restore()
    wave(ctx, 120, 960, 560, 70, 2, T, GOLD, 14, ap(lt, 0.3))
    if T >= 37.72:
        label(ctx, "ITS OWN RHYTHM", 540, 420, ap(lt, 37.72 - 36.32), rgb=GOLD, size=56)
e15.cap_y = 1500


def e16(ctx, lt, dur, T):  # 38.35 like a swing. Push a swing at just the right moment, and every little push sends it higher.
    z = zk(lt, dur, 1.0, 1.08)
    ctx.save(); ctx.translate(545, 1300); ctx.scale(z, z); ctx.translate(-545, -1300)
    bg(ctx, B[6], zoom=1.0)
    amp = keyframes(lt, [(0, 0.08), (1.2, 0.18), (2.6, 0.32), (4.1, 0.55)])
    th = amp * math.sin(T * 4.6)
    px, py, L = 545, 610, 880
    sx, sy = px + L * math.sin(th), py + L * math.cos(th)
    for d in (-65, 65):
        ctx.move_to(px + d, py); ctx.line_to(sx + d * math.cos(th), sy - d * math.sin(th)); stroke(ctx, (0.25, 0.20, 0.15), 7)
    ctx.save(); ctx.translate(sx, sy); ctx.rotate(-th)
    rrect(ctx, -130, -14, 260, 36, 10); fill_ink(ctx, (0.62, 0.40, 0.20), 5)
    ctx.restore()
    egg(ctx, sx, sy + 6, 0.50, T, coat=(0.95, 0.55, 0.25), hat=None, mood="happy", arm=0.9, arm2=0.9, rot=-th, k=2)
    ctx.restore()
    kid(ctx, 170, 1900, 0.78, T, arm2=0.5 + 0.4 * max(0, -math.sin(T * 4.6)), look=0.6)
    if T >= 38.91 and math.sin(T * 4.6) < -0.8:
        label(ctx, "PUSH", 330, 1200, 1.0, rgb=GOLD, size=60)
    if T >= 42.43:
        label(ctx, "HIGHER", 540, 520, ap(lt, 42.43 - 38.35), rgb=OK, size=70)
e16.cap_y = 260


def troops_b3(ctx, T, z, cx, cy, insync, who, dy=0.0, arrows=True):
    rng = random.Random(11)
    for i in range(8):
        x, y = deck_b3(0.18 + i * 0.085)
        x, y = mp(x, y, z, cx, cy)
        ph = T * 7.0 if insync else T * (5 + rng.random() * 3.5) + rng.random() * 6
        who(ctx, x, y + dy, 0.17 * z, T, k=i, step=ph, rifle=True)
        if arrows:
            down = max(0.0, math.cos(ph))
            if down > 0.4:
                arrow(ctx, x, y + dy - 150 * z, x, y + dy - 40 * z, RED if insync else (0.95, 0.95, 0.95), 9, down)


def e17(ctx, lt, dur, T):  # 42.74 Hundreds of boots in perfect step push the bridge at its rhythm.
    z = zk(lt, dur, 1.25, 1.35)
    amp = keyframes(lt, [(0, 8), (dur, 40)])
    dy = amp * math.sin(T * 7.0)
    ctx.save(); ctx.translate(0, dy)
    bg(ctx, B[3], zoom=z, cx=560, cy=1130)
    ctx.restore()
    troops_b3(ctx, T, z, 560, 1130, True, redcoat, dy)
    check(ctx, 900, 480, 1.2, ap(lt, 0.4), ok=False)
    label(ctx, "IN STEP", 540, 480, ap(lt, 0.2), rgb=RED, size=60)
e17.cap_y = 1560


def e18(ctx, lt, dur, T):  # 45.59 Out of step, the pushes cancel out.
    z = zk(lt, dur, 1.35, 1.25)
    bg(ctx, B[3], zoom=z, cx=560, cy=1130)
    troops_b3(ctx, T, z, 560, 1130, False, greencoat)
    check(ctx, 900, 480, 1.2, ap(lt, 0.4), ok=True)
    label(ctx, "OUT OF STEP", 520, 480, ap(lt, 0.2), rgb=OK, size=60)
    if T >= 47.09:
        wave(ctx, 140, 940, 1600, 4, 2, T, OK, 10, ap(lt, 47.09 - 45.59))
e18.cap_y = 1500


def sign(ctx, x, y, a, txt1, txt2):
    if a <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.move_to(0, 0); ctx.line_to(0, 420); stroke(ctx, (0.55, 0.57, 0.62), 22)
    rrect(ctx, -250, -170, 500, 260, 26); fill_ink(ctx, (0.98, 0.82, 0.10), 8)
    rrect(ctx, -228, -148, 456, 216, 18); ink(ctx, 6)
    text(ctx, txt1, 0, -60, 62, (0.08, 0.08, 0.08), shadow=False)
    text(ctx, txt2, 0, 30, 62, (0.08, 0.08, 0.08), shadow=False)
    ctx.restore()


def e19(ctx, lt, dur, T):  # 47.34 That's why, to this day, soldiers break step on bridges.
    bg(ctx, B[8], zoom=zk(lt, dur, 1.04, 1.16), cx=540, cy=1300)
    rng = random.Random(5)
    for i in range(6):
        r, c = divmod(i, 2)
        y = 1450 + r * 170
        x = 430 + c * 220 + (r - 1) * 10
        egg(ctx, x, y, 0.28 + r * 0.07, T, coat=(0.40, 0.45, 0.28), hat="helmet", hatcol=(0.36, 0.40, 0.25),
            step=T * (5 + rng.random() * 3) + rng.random() * 6, k=i, mood="normal")
    if T >= 49.62:
        sign(ctx, 830, 1050, ap(lt, 49.62 - 47.34), "BREAK STEP", "ON BRIDGES")
e19.cap_y = 640


def e20(ctx, lt, dur, T):  # 50.87 The sloppy kid was the only one who got it.
    bg(ctx, B[1], zoom=zk(lt, dur, 1.10, 1.22), cx=540, cy=1300)
    column_b1(ctx, T, greencoat, insync=False, n_rows=3, near=1450, far=1150)
    kid(ctx, 540, 1900, 1.25, T, mood="smug", arm2=0.6)
    if T >= 51.36:
        stamp(ctx, "GOT IT", 540, 500, (T - 51.36) / 0.25, col=OK, size=120)
e20.cap_y = 760


ESCENAS = [(0.0, e1), (3.97, e2), (6.59, e3), (7.88, e4), (10.07, e5), (11.97, e6), (13.52, e7), (17.31, e8),
           (20.75, e9), (22.08, e10), (24.13, e11), (27.94, e12), (31.36, e13), (33.01, e14), (36.32, e15),
           (38.35, e16), (42.74, e17), (45.59, e18), (47.34, e19), (50.87, e20)]


def MINIATURA(ctx):
    T = 0.3
    bg(ctx, B[1], zoom=1.10, cx=540, cy=1350)
    column_b1(ctx, T, redcoat, insync=True, n_rows=5, near=1830, far=1150)
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY DO SOLDIERS", ("BREAK STEP", WHITE), "ON BRIDGES?"], y=300, size=125)
    thumb_circle(ctx, 540, 1560, 330, 330)
