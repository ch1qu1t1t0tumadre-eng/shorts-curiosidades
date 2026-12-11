"""v78 (EN) formato «historia»: por qué los puentes tienen «dientes» metálicos (juntas de dilatación de peine).
El tablero se alarga con el calor y se acorta con el frío; sin un hueco, ese empuje lo agrieta. Las juntas de peine
son dos placas con dientes que se entrelazan y se deslizan, así el hueco se abre y se cierra y los coches pasan
por encima. Fuentes: SlashGear «Those gaps you drive over on highway bridges», Wikipedia «Expansion joint»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(23.79, 36.86)   # "You see" -> "...between fingers."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ASPH = (0.32, 0.32, 0.36)
STEEL = (0.68, 0.71, 0.78)
CONC = (0.78, 0.76, 0.72)
WATER = (0.25, 0.55, 0.85)


def finger_joint(ctx, x, y, s, opn=0.5, col=STEEL, road=True, n=8):
    """Junta de peine vista desde arriba: placa izquierda y derecha con dientes que se entrelazan.
    opn 0..1 = cuánto se separan las placas (los dientes se solapan menos)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 150 + 170 * opn          # distancia entre placas
    F = 240                      # largo de cada diente
    P = 170                      # ancho de cada placa
    if road:
        ctx.rectangle(-900, -420, 900 - w / 2 - P, 840); fill(ctx, ASPH)
        ctx.rectangle(w / 2 + P, -420, 900, 840); fill(ctx, ASPH)
    ctx.rectangle(-w / 2, -420, w, 840); fill(ctx, (0.06, 0.06, 0.08))       # hueco
    ctx.rectangle(-w / 2 - P, -420, P, 840); fill_ink(ctx, col, 4)
    ctx.rectangle(w / 2, -420, P, 840); fill_ink(ctx, col, 4)
    tw = 840 / n
    for i in range(n):
        yy = -420 + i * tw + tw * 0.12
        h = tw * 0.76
        if i % 2 == 0:
            rrect(ctx, -w / 2 - 10, yy, F + 10, h, 14); fill_ink(ctx, col, 4)
        else:
            rrect(ctx, w / 2 - F, yy, F + 10, h, 14); fill_ink(ctx, col, 4)
    for sx in (-1, 1):
        for k in range(4):
            circle(ctx, sx * (w / 2 + P / 2), -330 + k * 220, 12); fill(ctx, mix(col, INKC, 0.4))
    ctx.restore()


def bridge_side(ctx, x, y, s, joint=True, bend=0.0, crack=0.0, col=CONC, glow=0.0):
    """Puente de perfil sobre el río. bend = abombamiento del tablero; crack 0..1 = grieta en el centro."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-700, 120, 1400, 600); fill(ctx, WATER)
    for px in (-300, 300):
        ctx.rectangle(px - 40, 30, 80, 400); fill_ink(ctx, mix(col, INKC, 0.15), 4)
    n = 40
    pts = [(-560 + 1120 * i / n, -bend * 160 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    ctx.move_to(pts[0][0], pts[0][1] - 40)
    for p in pts:
        ctx.line_to(p[0], p[1] - 40)
    for p in reversed(pts):
        ctx.line_to(p[0], p[1] + 30)
    ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.move_to(pts[0][0], pts[0][1] - 40)
    for p in pts:
        ctx.line_to(p[0], p[1] - 40)
    stroke(ctx, ASPH, 14)
    rrect(ctx, -620, -60, 70, 200, 10); fill_ink(ctx, mix(col, INKC, 0.1), 4)
    rrect(ctx, 550, -60, 70, 200, 10); fill_ink(ctx, mix(col, INKC, 0.1), 4)
    if joint:
        for jx in (0,):
            ctx.rectangle(jx - 14, -52, 28, 86); fill_ink(ctx, STEEL, 3)
            for k in range(4):
                ctx.move_to(jx - 14, -44 + k * 20); ctx.line_to(jx + 14, -34 + k * 20); stroke(ctx, INKC, 3)
            if glow > 0:
                circle(ctx, jx, -10, 70); stroke(ctx, YELLOW, 10, glow)
    if crack > 0:
        yb = -bend * 160
        crack_path(ctx, partial(zig(0, yb - 40, 20, yb + 30, 6, 14, 5), crack), 8, col=INKC)
    ctx.restore()


def car_top(ctx, x, y, s, col=(0.30, 0.55, 0.90), rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -90, -170, 180, 340, 50); fill_ink(ctx, col, 5)
    rrect(ctx, -70, -110, 140, 90, 20); fill(ctx, (0.75, 0.88, 1.0))
    rrect(ctx, -70, 50, 140, 70, 20); fill(ctx, (0.75, 0.88, 1.0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            rrect(ctx, sx * 95 - 18, sy * 110 - 35, 36, 70, 10); fill(ctx, (0.12, 0.12, 0.15))
    ctx.restore()


def car_side(ctx, x, y, s, col=(0.30, 0.55, 0.90), tilt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    rrect(ctx, -200, -90, 400, 110, 40); fill_ink(ctx, col, 5)
    ctx.move_to(-110, -90); ctx.line_to(-60, -170); ctx.line_to(90, -170); ctx.line_to(140, -90); ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.move_to(-85, -95); ctx.line_to(-50, -150); ctx.line_to(90, -150); ctx.line_to(115, -95); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    for wx in (-120, 120):
        circle(ctx, wx, 25, 45); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
    ctx.restore()


def saw(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(320, 0); ctx.line_to(320, 70); ctx.line_to(0, 40); ctx.close_path(); fill_ink(ctx, (0.80, 0.82, 0.88), 4)
    for k in range(14):
        ctx.move_to(20 + k * 22, 40 + 30 * k / 14); ctx.line_to(31 + k * 22, 56 + 30 * k / 14); ctx.line_to(42 + k * 22, 42 + 30 * k / 14); fill(ctx, (0.55, 0.57, 0.62))
    rrect(ctx, -110, -20, 120, 90, 30); fill_ink(ctx, WOOD, 4)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -110, -200, 220, 200, 8); fill_ink(ctx, (0.55, 0.55, 0.60), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico sierra dientes gigantes en una placa de acero del puente (vista desde arriba, acción en el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.45, 0.70, 0.40))
    finger_joint(ctx, W / 2, 1000, 1.05, opn=0.5)
    ph = math.sin(T * 9)
    saw(ctx, 520 + 60 * ph, 880, 1.15, rot=0.55)
    for j in range(6):   # virutas
        q = (T * 2.5 + j / 6) % 1.0
        circle(ctx, 560 - 40 * j * q, 980 + 160 * q, 7); fill(ctx, (0.95, 0.96, 1.0), 1 - q)
    worker(ctx, 860, 470, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.4 + 0.3 * ph)
    ctx.restore()


# 0.03 "This guy cut giant metal teeth into his bridge on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con junta, recto ✓ / sin junta, abombado y agrietado ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        P = pal(T); sky(ctx, T, P)
        bridge_side(ctx, W / 2, 640, 0.80, joint=True)
        bridge_side(ctx, W / 2, 1120, 0.80, joint=False, bend=0.35, crack=clamp((T - 1.9) / 0.6))
        ctx.restore()
        check(ctx, 960, 560, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 960, 1000, 1.2, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY DO BRIDGES", ("HAVE TEETH?", WHITE)], T, t_fin=2.8, size=86)


# 3.56 "See, two crews are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S CREW")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL CREW")
    ctx.restore()
    label(ctx, "BEST BRIDGE", W / 2, 300, pop(lt, 4.00 - 3.56), rgb=YELLOW, size=56)


# 4.96 "His boss sees the gap. Kid, cars will fall in."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.45, 0.70, 0.40))
    finger_joint(ctx, 640, 1000, 0.75, opn=0.6)
    worker(ctx, 180, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.79 else "normal", look=1)
    if T > 5.79:
        thumb_circle(ctx, 640, 1000, 140, 330)
    ctx.restore()
    label(ctx, "BOSS", 180, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, CARS WILL FALL IN!", W / 2, 330, pop(lt, 6.26 - 4.96), size=50)


# 7.61 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P)
    for k in range(3):
        bridge_side(ctx, 380, 520 + k * 320, 0.42, joint=T > 7.97 + 0.3 * k)
    worker(ctx, 880, 760, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 8.88 "The other crew pours one smooth, perfect bridge. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P)
    bridge_side(ctx, W / 2, 900, 0.85, joint=False, col=(0.90, 0.86, 0.82))
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 300, 700, 90 + 30 * tw, 1.0)
    icon(ctx, "✨", 780, 680, 70 + 30 * (1 - tw), 1.0)
    if T > 11.76:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1300, 100, pop(lt, 11.76 - 8.88 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SMOOTH & PERFECT", W / 2, 420, pop(lt, 10.43 - 8.88), rgb=YELLOW, size=50)


# 12.80 "Then summer comes."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (1.0, 0.80, 0.45))
    sun(ctx, W / 2, 700, 260, T)
    ctx.restore()
    label(ctx, "SUMMER", W / 2, 330, pop(lt, 13.09 - 12.80), rgb=RED, size=66)
    pill(ctx, "100°F", W / 2, 1150, pop(lt, 13.27 - 12.80), size=70, rgb=RED)


# 13.73 "Day one, a tiny crack. Week one, the road starts to bend. By August, the bridge is cracking in half,
#        and drivers slam on their brakes."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.27 else (1 if T < 17.11 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (1.0, 0.84, 0.55))
    bend = (0.05, 0.25, 0.45)[stage]
    crack = (clamp((T - 14.41) / 0.4) * 0.35, 0.5, 0.5 + 0.5 * clamp((T - 18.34) / 0.5))[stage]
    bridge_side(ctx, W / 2, 1000, 0.92, joint=False, bend=bend, crack=crack, col=(0.90, 0.86, 0.82))
    if stage == 2:
        stop = ease(clamp((T - 19.67) / 0.6))
        car_side(ctx, 120 + 140 * stop, 900 - 0.92 * 0, 0.6, tilt=-0.12 * stop)
        if T > 19.99:
            for k in range(3):
                ctx.move_to(0 - 40 * k, 920 + 12 * k); ctx.line_to(-140 - 40 * k, 920 + 12 * k); stroke(ctx, WHITE, 8)
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "AUGUST")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S BRIDGE", step, col=RED)
    if stage == 0 and T > 14.41:
        label(ctx, "TINY CRACK", W / 2, 1290, pop(lt, 14.41 - 13.73), rgb=RED, size=56)
    if stage == 1:
        label(ctx, "BENDING", W / 2, 1290, pop(lt, 16.56 - 13.73), rgb=RED, size=58)
    if stage == 2 and T > 19.99:
        stamp(ctx, "BRAKES!", W / 2, 1270, (T - 19.99) / 0.25, col=RED, size=100)


# 21.00 "His boss checks the kid's bridge. Smooth as glass."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (1.0, 0.84, 0.55))
    bridge_side(ctx, W / 2, 1000, 0.92, joint=True)
    cx = -150 + 900 * clamp((T - 21.0) / 2.5)
    car_side(ctx, cx, 905, 0.55)
    worker(ctx, 880, 560, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 22.22 else "normal")
    ctx.restore()
    label(ctx, "THE KID'S BRIDGE", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "SMOOTH AS GLASS", W / 2, 1300, pop(lt, 22.79 - 21.00), rgb=OKG, size=56)


# 23.79 "You see, a long bridge grows in the heat and shrinks in the cold."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    hot = T < 25.72
    L = 1.0 + (0.10 * clamp((T - 24.9) / 0.6) if hot else 0.10 - 0.20 * clamp((T - 25.9) / 0.6))
    ctx.save(); ctx.translate(W / 2, 900); ctx.scale(L, 1)
    rrect(ctx, -380, -45, 760, 90, 12); fill_ink(ctx, CONC, 5)
    ctx.restore()
    if hot:
        icon(ctx, "☀️", W / 2, 600, 220, 1.0)
        arrow(ctx, W / 2 + 380 * L - 40, 1060, W / 2 + 380 * L + 120, 1060, 1.0, rgb=RED, w=12)
        arrow(ctx, W / 2 - 380 * L + 40, 1060, W / 2 - 380 * L - 120, 1060, 1.0, rgb=RED, w=12)
    else:
        icon(ctx, "❄️", W / 2, 600, 220, 1.0)
        arrow(ctx, W / 2 + 380 * L + 120, 1060, W / 2 + 380 * L - 40, 1060, 1.0, rgb=(0.5, 0.8, 1.0), w=12)
        arrow(ctx, W / 2 - 380 * L - 120, 1060, W / 2 - 380 * L + 40, 1060, 1.0, rgb=(0.5, 0.8, 1.0), w=12)
    ctx.restore()
    if hot:
        label(ctx, "HEAT = LONGER", W / 2, 330, pop(lt, 25.15 - 23.79), rgb=RED, size=56)
    else:
        label(ctx, "COLD = SHORTER", W / 2, 330, pop(lt, 25.90 - 23.79), rgb=(0.5, 0.8, 1.0), size=56)


# 26.87 "With no gap, all that push has nowhere to go, so the concrete cracks."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, 40, 700, 120, 400, 10); fill_ink(ctx, (0.55, 0.55, 0.60), 5)
    rrect(ctx, 920, 700, 120, 400, 10); fill_ink(ctx, (0.55, 0.55, 0.60), 5)
    b = 0.6 * ease(clamp((T - 27.6) / 2.0))
    n = 30
    pts = [(160 + 760 * i / n, 900 - b * 160 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    ctx.move_to(pts[0][0], pts[0][1] - 45)
    for p in pts:
        ctx.line_to(p[0], p[1] - 45)
    for p in reversed(pts):
        ctx.line_to(p[0], p[1] + 45)
    ctx.close_path(); fill_ink(ctx, CONC, 5)
    for sx in (1, -1):
        x0 = 220 if sx > 0 else 860
        arrow(ctx, x0, 1060, x0 + sx * 140, 1060, pop(lt, 27.84 - 26.87), rgb=RED, w=12)
    if T > 29.92:
        crack_path(ctx, partial(zig(540, 900 - b * 160 - 45, 560, 900 - b * 160 + 45, 6, 14, 5), clamp((T - 29.92) / 0.3)), 10, col=INKC)
    ctx.restore()
    label(ctx, "NO GAP", W / 2, 330, pop(lt, 27.05 - 26.87), rgb=RED, size=58)
    if T > 28.52:
        label(ctx, "NOWHERE TO GO", W / 2, 1290, pop(lt, 28.52 - 26.87), rgb=RED, size=54)


# 30.43 "The teeth slide in and out, so the gap can open and close, while your tires roll right over."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.05)]), W / 2, 950)
    bg_dark(ctx, T)
    o = 0.5 + 0.5 * math.sin((T - 30.43) * 2.2)
    finger_joint(ctx, W / 2, 950, 0.9, opn=o)
    if T > 33.40:
        cy = 1600 - 1300 * clamp((T - 33.4) / 1.5)
        car_top(ctx, W / 2, cy, 0.8)
    ctx.restore()
    label(ctx, "SLIDE IN & OUT", W / 2, 300, pop(lt, 31.01 - 30.43), rgb=YELLOW, size=54)
    label(ctx, "OPEN" if o > 0.5 else "CLOSE", W / 2, 420, pop(lt, 32.30 - 30.43), rgb=OKG, size=50)


# 35.00 "Like fingers sliding between fingers."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    o = 0.5 + 0.5 * math.sin((T - 35.0) * 3)
    finger_joint(ctx, W / 2, 950, 0.8, opn=o, col=(0.98, 0.82, 0.68), road=False, n=5)
    ctx.restore()
    label(ctx, "LIKE FINGERS", W / 2, 330, pop(lt, 35.15 - 35.00), rgb=YELLOW, size=58)


# 36.86 "In other words, the gap wasn't a mistake. It was breathing room."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.45, 0.70, 0.40))
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    o = 0.5 + 0.5 * math.sin((T - 36.86) * 2)
    finger_joint(ctx, W / 2, 1000, 0.85, opn=o)
    ctx.restore()
    if T < 38.97:
        stamp(ctx, "A MISTAKE?", W / 2, 330, (T - 38.04) / 0.25, col=RED, size=105)
    else:
        stamp(ctx, "BREATHING ROOM", W / 2, 330, (T - 39.32) / 0.25, col=OKG, size=80)


# 39.98 "That's why bridges have metal teeth."
def e14(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P)
    bridge_side(ctx, W / 2, 1000, 0.92, joint=True, glow=pop(lt, 40.95 - 39.98))
    car_side(ctx, 260 + 200 * clamp((T - 40.0) / 2), 905, 0.55, col=(0.95, 0.55, 0.20))
    ctx.restore()
    label(ctx, "YOUR BRIDGE", W / 2, 300, pop(lt, 40.41 - 39.98), rgb=YELLOW, size=58)


# 41.89 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.56, e2), (4.96, e3), (7.61, e4), (8.88, e5), (12.80, e6), (13.73, e7), (21.00, e8),
           (23.79, e9), (26.87, e10), (30.43, e11), (35.00, e12), (36.86, e13), (39.98, e14), (41.89, e15)]

SFX = [(0.3, "crack"), (0.95, "crack"), (1.55, "crack"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "crack"),
       (3.5, "whoosh"), (4.00, "pop"), (4.9, "whoosh"), (5.79, "tick"), (6.26, "drum"), (7.55, "whoosh"),
       (7.97, "crack"), (8.27, "crack"), (8.57, "crack"), (8.85, "whoosh"), (10.43, "pop"), (11.76, "pop"),
       (12.75, "whoosh"), (13.09, "rise"), (13.7, "whoosh"), (14.41, "crack"), (15.27, "tick"), (16.56, "thud"),
       (17.11, "tick"), (18.34, "crack"), (19.99, "drum"), (20.95, "whoosh"), (22.79, "ding"), (23.75, "whoosh"),
       (25.15, "rise"), (25.90, "pop"), (26.8, "whoosh"), (28.52, "thud"), (29.92, "crack"), (30.4, "whoosh"),
       (32.30, "pop"), (33.4, "whoosh"), (34.95, "whoosh"), (38.04, "thud"), (39.32, "thud"), (39.95, "whoosh"),
       (40.95, "pop"), (41.85, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.45, 0.70, 0.40))
    finger_joint(ctx, W / 2, 1080, 1.1, opn=0.6)
    thumb_circle(ctx, W / 2, 1080, 220, 420)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY DO BRIDGES", ("HAVE TEETH?", WHITE)], y=260, size=130)
