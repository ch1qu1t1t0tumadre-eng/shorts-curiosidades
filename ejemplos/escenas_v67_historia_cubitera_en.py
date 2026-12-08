"""v64 (EN) formato «historia»: por qué las cubiteras tienen muescas en las paredes
(el agua busca el mismo nivel: las muescas dejan que pase de un hueco al siguiente,
así llenas uno y los demás se llenan solos; como una fuente de varios platos que rebosan al siguiente)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.56, 35.91)   # "You see" -> "In other words"

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TRAY = (0.62, 0.86, 0.80)
TRAYD = (0.42, 0.66, 0.62)
WATER = (0.30, 0.62, 1.0)
WALLK = (0.90, 0.95, 0.88)
COUNTER = (0.82, 0.62, 0.42)
KNIFE = (0.82, 0.84, 0.90)


def kitchen(ctx, wall=(0.92, 0.95, 0.88), top=1180):
    ctx.rectangle(-300, -300, W + 600, top + 300); fill(ctx, wall)
    for y in range(-120, top, 110):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 110):
        ctx.move_to(x, -300); ctx.line_to(x, top); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, top, W + 600, 60); fill_ink(ctx, mix(COUNTER, WHITE, 0.2), 5)
    ctx.rectangle(-300, top + 60, W + 600, 1200); fill_ink(ctx, COUNTER, 5)


def tray(ctx, x, y, w, n, h, levels, gaps=True, col=TRAY, wall=14):
    """Cubitera de perfil (corte). (x, y) = centro de la base. levels: lista 0..1 por hueco.
    gaps: las paredes interiores tienen una muesca (más bajas en el centro)."""
    cw = w / n
    x0 = x - w / 2
    top = y - h
    # agua
    for i in range(n):
        lv = clamp(levels[i] if i < len(levels) else 0)
        if lv > 0.001:
            lh = (h - 18) * lv
            ctx.rectangle(x0 + i * cw + wall / 2 + 2, y - 10 - lh, cw - wall - 4, lh); fill(ctx, WATER, 0.9)
            ctx.rectangle(x0 + i * cw + wall / 2 + 2, y - 10 - lh, cw - wall - 4, 8); fill(ctx, mix(WATER, WHITE, 0.5), 0.9)
    # base y paredes exteriores
    rrect(ctx, x0 - wall, y - 10, w + 2 * wall, 24, 10); fill_ink(ctx, col, 5)
    for xx in (x0 - wall, x0 + w):
        rrect(ctx, xx, top - 12, wall + 2, h + 22, 6); fill_ink(ctx, col, 5)
    # paredes interiores
    for i in range(1, n):
        xx = x0 + i * cw - wall / 2
        if gaps:
            d = h * 0.32
            ctx.move_to(xx, y - 6); ctx.line_to(xx, top); ctx.line_to(xx + wall * 0.2, top)
            ctx.line_to(xx + wall * 0.35, top + d); ctx.line_to(xx + wall * 0.65, top + d)
            ctx.line_to(xx + wall * 0.8, top); ctx.line_to(xx + wall, top); ctx.line_to(xx + wall, y - 6)
            ctx.close_path(); fill_ink(ctx, col, 4)
        else:
            rrect(ctx, xx, top, wall, h + 4, 4); fill_ink(ctx, col, 4)


def tray_dips(ctx, x, y, w, n, h, levels, col=TRAY):
    """Versión con muescas anchas en V (se ven bien en primer plano)."""
    cw = w / n
    x0 = x - w / 2
    top = y - h
    for i in range(n):
        lv = clamp(levels[i] if i < len(levels) else 0)
        if lv > 0.001:
            lh = (h - 18) * lv
            ctx.rectangle(x0 + i * cw + 9, y - 10 - lh, cw - 18, lh); fill(ctx, WATER, 0.9)
            ctx.rectangle(x0 + i * cw + 9, y - 10 - lh, cw - 18, 8); fill(ctx, mix(WATER, WHITE, 0.5), 0.9)
    rrect(ctx, x0 - 18, y - 10, w + 36, 26, 10); fill_ink(ctx, col, 5)
    for xx in (x0 - 18, x0 + w):
        rrect(ctx, xx, top - 12, 20, h + 22, 6); fill_ink(ctx, col, 5)
    for i in range(1, n):
        xx = x0 + i * cw
        d = h * 0.35
        ctx.move_to(xx - 9, y - 6); ctx.line_to(xx - 9, top); ctx.line_to(xx - 30, top)
        ctx.line_to(xx - 6, top + d); ctx.line_to(xx + 6, top + d); ctx.line_to(xx + 30, top)
        ctx.line_to(xx + 9, top); ctx.line_to(xx + 9, y - 6); ctx.close_path()
        ctx.move_to(xx - 9, y - 6); ctx.line_to(xx - 9, top + 2); ctx.line_to(xx - 30, top + 2)
        ctx.line_to(xx - 6, top + d); ctx.line_to(xx + 6, top + d); ctx.line_to(xx + 30, top + 2)
        ctx.line_to(xx + 9, top + 2); ctx.line_to(xx + 9, y - 6); ctx.close_path()
        fill_ink(ctx, col, 4)


def pitcher(ctx, x, y, s, pour=True, T=0.0):
    """Jarra inclinada; (x, y) = pico. El chorro cae hasta y+pour_len."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.55); ctx.scale(s, s)
    ctx.move_to(-20, 0); ctx.line_to(170, -20); ctx.line_to(190, 230); ctx.line_to(30, 250); ctx.close_path()
    fill_ink(ctx, (0.80, 0.92, 1.0), 5)
    ctx.rectangle(40, 60, 140, 170); fill(ctx, WATER, 0.6)
    ctx.move_to(175, 40); ctx.curve_to(270, 40, 270, 190, 185, 190); stroke(ctx, INKC, 22)
    ctx.move_to(175, 40); ctx.curve_to(260, 45, 260, 185, 185, 185); stroke(ctx, (0.80, 0.92, 1.0), 12)
    ctx.restore()


def stream(ctx, x, y0, y1, T, a=1.0):
    if a <= 0.01:
        return
    wob = 4 * math.sin(T * 20)
    ctx.move_to(x - 14 + wob, y0); ctx.line_to(x + 14 + wob, y0); ctx.line_to(x + 10, y1); ctx.line_to(x - 10, y1); ctx.close_path()
    fill(ctx, WATER, 0.85 * a)
    for j in range(4):
        ph = (T * 3 + j / 4) % 1.0
        circle(ctx, x + 18 * math.sin(j * 2.3 + T * 4), y1 - 10 * ph, 9); fill(ctx, mix(WATER, WHITE, 0.4), a * (1 - ph))


def knife(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-10, 0); ctx.line_to(260, -10); ctx.curve_to(300, -10, 300, 30, 260, 35); ctx.line_to(-10, 35); ctx.close_path()
    fill_ink(ctx, KNIFE, 4)
    rrect(ctx, -170, -10, 170, 55, 20); fill_ink(ctx, (0.25, 0.22, 0.30), 4)
    ctx.restore()


def company(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210, -560, 420, 560); fill_ink(ctx, (0.90, 0.92, 0.95), 5)
    for r in range(4):
        for c in range(3):
            rrect(ctx, -170 + c * 120, -520 + r * 110, 90, 70, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -60, -100, 120, 100, 8); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -650, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -615, 38, WHITE, shadow=False)
    # cubitera gigante en el tejado
    ctx.translate(0, -670); ctx.scale(0.55, 0.55)
    tray(ctx, 0, 0, 360, 4, 110, [0.6, 0.6, 0.6, 0.6], gaps=True)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico corta una muesca en la pared de una cubitera GIGANTE (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    kitchen(ctx, top=1260)
    tray(ctx, 450, 1250, 820, 2, 640, [0.3, 0.3], gaps=False, wall=130)
    # muesca que va apareciendo en la pared central (corte en curso)
    cx = 450
    ty = 1250 - 640
    ph = 1 - abs((T * 2.2) % 2 - 1)
    d = 90 + 60 * clamp(T / 1.6)
    ctx.move_to(cx - 60, ty - 2); ctx.line_to(cx - 6, ty + d); ctx.line_to(cx + 6, ty + d); ctx.line_to(cx + 60, ty - 2)
    ctx.close_path(); fill(ctx, (0.92, 0.95, 0.88))
    ctx.move_to(cx - 60, ty); ctx.line_to(cx - 6, ty + d); ctx.line_to(cx + 6, ty + d); ctx.line_to(cx + 60, ty); stroke(ctx, INKC, 6)
    for j in range(8):   # virutas de plástico
        q = (T * 2.5 + j / 8) % 1.0
        circle(ctx, cx + 90 * math.sin(j * 2.1) + 30 * ph, ty + 40 - 200 * q, 12); fill_ink(ctx, TRAY, 2, a=1 - q)
    kx, ky = cx - 40 + 25 * ph, ty - 240 + 40 * ph
    ctx.move_to(840, 730); ctx.line_to(kx - 20, ky - 80); stroke(ctx, INKC, 16)
    knife(ctx, kx, ky, 0.95, rot=1.35)
    worker(ctx, 900, 560, 1.15, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    ctx.restore()


# 0.03 "This guy cut gaps in his ice tray on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con muescas todo lleno ✓ / sin muescas, uno lleno y el resto vacío ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.08), (dur - 1.65, 1.0)]), W / 2, 900)
        kitchen(ctx, top=1260)
        tray_dips(ctx, 275, 1250, 420, 2, 420, [0.85, 0.85])
        tray(ctx, 805, 1250, 420, 2, 420, [1.0, 0.0], gaps=False, wall=24)
        ctx.restore()
        check(ctx, 275, 640, 1.8, pop(lt, 1.8), ok=True)
        check(ctx, 805, 640, 1.8, pop(lt, 2.0), ok=False)
    gancho(ctx, ["WHY DO ICE TRAYS", ("HAVE GAPS?", WHITE)], T, t_fin=2.7, size=96)


# 2.90 "See, two companies are racing to sell the best ice tray."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    company(ctx, 280, 1250, 0.9, KID, "KID'S CO.")
    company(ctx, 800, 1250, 0.9, RIV, "RIVAL CO.")
    ctx.restore()
    label(ctx, "BEST ICE TRAY", W / 2, 300, pop(lt, 5.07 - 2.90), rgb=YELLOW, size=56)


# 5.84 "His boss sees the gaps. Kid, you broke the walls."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen(ctx)
    tray_dips(ctx, 650, 1170, 600, 3, 420, [0, 0, 0])
    worker(ctx, 190, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.76 else "normal", look=1)
    if T > 6.76:
        thumb_circle(ctx, 650 - 300 + 200, 820, 80, 90)
        thumb_circle(ctx, 650 - 300 + 400, 820, 80, 90)
    ctx.restore()
    label(ctx, "BOSS", 190, 520, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU BROKE THE WALLS!", W / 2, 330, pop(lt, 7.40 - 5.84), size=46)


# 9.06 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    kitchen(ctx)
    n = 1 + int(clamp((T - 9.1) / 0.9) * 2)
    for k in range(n):
        tray(ctx, 300, 1170 - k * 150, 440, 3, 130, [0, 0, 0], gaps=True)
    worker(ctx, 860, 760, 0.9, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    knife(ctx, 640, 920, 0.8, rot=-0.3 + 0.2 * math.sin(T * 10))
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.48 "The other company makes perfect, solid walls. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen(ctx)
    tray(ctx, W / 2, 1170, 760, 3, 480, [0, 0, 0], gaps=False, wall=22)
    worker(ctx, 930, 520, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    ctx.restore()
    if T > 12.97:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 620, 100, pop(lt, 12.97 - 10.48 + 0.15 * k))
    label(ctx, "RIVAL CO.", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SOLID WALLS", W / 2, 420, pop(lt, 12.24 - 10.48), rgb=YELLOW, size=48)


# 13.96 "Then people start filling them. Cube one, full. Cube two, half.
#        By the end of the row, there's water all over the counter, and half the cubes are still empty."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 15.41 else (1 if T < 16.44 else (2 if T < 17.61 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen(ctx)
    n = 4
    w = 860
    f1 = ease(clamp((T - 14.4) / 1.0))
    f2 = ease(clamp((T - 16.5) / 0.8)) * 0.5
    levels = [f1, f2, 0, 0]
    tray(ctx, W / 2, 1170, w, n, 420, levels, gaps=False)
    # jarra sobre el hueco que toca
    cell = 0 if stage < 2 else 1
    px = W / 2 - w / 2 + w / n * (cell + 0.5)
    pitcher(ctx, px - 20, 600, 0.9)
    stream(ctx, px, 660, 1150 - 400 * levels[cell], T, a=1.0 if stage < 3 else 0.6)
    if stage == 3:   # agua por toda la encimera
        sp = ease(clamp((T - 17.7) / 1.2))
        ellipse(ctx, W / 2, 1215, 520 * sp + 10, 40 * sp + 4); fill(ctx, WATER, 0.75)
        for j in range(5):
            ph = (T * 1.5 + j / 5) % 1.0
            circle(ctx, 120 + j * 200, 1240 + 120 * ph, 14); fill(ctx, WATER, 0.8 * (1 - ph))
    ctx.restore()
    if stage == 3:
        label(ctx, "EMPTY", W / 2 + w / 4 + 40, 780, pop(lt, 21.54 - 13.96), rgb=RED, size=54)
        label(ctx, "SPILL!", 300, 1050, pop(lt, 19.03 - 13.96), rgb=RED, size=54)
    step = ("FILL UP", "CUBE 1", "CUBE 2", "CUBE 4")[stage]
    top = ("FULL", "FULL", "HALF", "EMPTY")[stage] if stage else "RIVAL'S TRAY"
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S TRAY", step, col=RED)


# 21.95 "His boss tries the kid's tray. One pour, and every cube is full."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen(ctx)
    w = 760
    t0 = 23.6
    levels = [ease(clamp((T - t0 - 0.18 * i) / 1.0)) * 0.85 for i in range(4)]
    tray_dips(ctx, 600, 1170, w, 4, 400, levels)
    px = 600 - w / 2 + w / 8
    if T > 23.4:
        pitcher(ctx, px - 20, 600, 0.8)
        stream(ctx, px, 620, 1150 - 380 * levels[0], T, a=1.0 if T < 25.0 else 0.0)
    worker(ctx, 150, 700, 0.75, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24.6 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S TRAY", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "ONE POUR", W / 2, 420, pop(lt, 23.52 - 21.95), rgb=YELLOW, size=50)
    if T > 25.0:
        label(ctx, "ALL FULL", 600, 1000 - 40, pop(lt, 25.01 - 21.95), rgb=OKG, size=56)


# 25.56 "You see, water always wants to sit at the same level."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    kitchen(ctx, wall=(0.70, 0.76, 0.88))
    # dos vasos unidos por un tubo: el nivel se iguala
    e = ease(clamp((T - 26.2) / 1.6))
    la = 0.9 - 0.3 * e
    lb = 0.3 * e
    for x, lv in ((330, la), (750, lb + 0.3 * e * 0)):
        pass
    for x, lv in ((330, la), (750, 0.6 * e)):
        rrect(ctx, x - 130, 620, 260, 520, 20); fill(ctx, (0.85, 0.93, 1.0), 0.5)
        hh = 480 * lv
        ctx.rectangle(x - 120, 1130 - hh, 240, hh); fill(ctx, WATER, 0.9)
        rrect(ctx, x - 130, 620, 260, 520, 20); ink(ctx, 6)
    ctx.rectangle(455, 1060, 170, 50); fill(ctx, WATER, 0.9)
    ctx.rectangle(455, 1060, 170, 50); ink(ctx, 5)
    if e > 0.05:
        arrow(ctx, 470, 1085, 610, 1085, 1.0, rgb=WHITE, w=10)
    ctx.restore()
    if T > 27.7:
        yl = 1130 - 480 * 0.6
        ctx.move_to(150, yl); ctx.line_to(930, yl); stroke(ctx, YELLOW, 8)
    label(ctx, "WATER", W / 2, 330, pop(lt, 26.0 - 25.56), rgb=WHITE, size=52)
    label(ctx, "SAME LEVEL", W / 2, 470, pop(lt, 27.73 - 25.56), rgb=YELLOW, size=56)


# 28.27 "The gaps let it spill from cube to cube, so you fill one, and the rest fill themselves."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    kitchen(ctx, wall=(0.70, 0.76, 0.88))
    t0 = 28.4
    levels = [min(0.75, 0.75 * ease(clamp((T - t0) / 0.8)) + 0.25 * ease(clamp((T - t0 - 2.6) / 1.0)))]
    for i in range(1, 4):
        levels.append(ease(clamp((T - t0 - 0.7 - 0.55 * i) / 0.9)))
    levels = [min(1.0, l) for l in levels]
    w = 900
    tray_dips(ctx, W / 2, 1170, w, 4, 460, levels)
    px = W / 2 - w / 2 + w / 8
    pitcher(ctx, px - 20, 600, 0.8)
    stream(ctx, px, 620, 1150 - 440 * levels[0], T, a=1.0)
    # flechas por encima de cada muesca
    for i in range(1, 4):
        xx = W / 2 - w / 2 + i * w / 4
        a = clamp((T - t0 - 0.4 - 0.55 * i) / 0.4) * (1 - clamp((T - t0 - 1.6 - 0.55 * i) / 0.5))
        if a > 0.01:
            arrow(ctx, xx - 70, 770, xx + 70, 800, a, rgb=WHITE, w=12)
    ctx.restore()
    label(ctx, "CUBE TO CUBE", W / 2, 330, pop(lt, 29.61 - 28.27), rgb=YELLOW, size=54)
    if T > 30.95:
        label(ctx, "FILL ONE", 300, 470, pop(lt, 30.95 - 28.27), rgb=WHITE, size=48)
    if T > 31.9:
        label(ctx, "THE REST FILL", 720, 580, pop(lt, 31.91 - 28.27), rgb=OKG, size=48)


# 32.95 "Like a fountain where every bowl overflows into the next one."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False); ground(ctx, 1300, P, col=(0.55, 0.62, 0.55))
    STONE = (0.85, 0.83, 0.78)
    rrect(ctx, W / 2 - 40, 520, 80, 780, 20); fill_ink(ctx, STONE, 5)
    for k, (y, r) in enumerate(((560, 150), (820, 260), (1120, 400))):
        f = ease(clamp((T - 33.3 - 0.6 * k) / 0.6))
        ellipse(ctx, W / 2, y, r, 50); fill_ink(ctx, STONE, 5)
        ellipse(ctx, W / 2, y - 6, r - 18, 32); fill(ctx, WATER, 0.9 * max(0.2, f))
        if f > 0.5 and k < 2:   # rebosa al de abajo
            nxt = (820, 1120)[k]
            for sx in (-1, 1):
                ctx.move_to(W / 2 + sx * (r - 10), y + 10)
                ctx.curve_to(W / 2 + sx * (r + 30), y + 60, W / 2 + sx * (r + 30), nxt - 80, W / 2 + sx * (r + 20), nxt - 20)
                stroke(ctx, WATER, 14)
    ctx.move_to(W / 2, 500); ctx.line_to(W / 2, 440); stroke(ctx, WATER, 16)
    ctx.restore()
    label(ctx, "OVERFLOWS", W / 2, 320, pop(lt, 34.53 - 32.95), rgb=YELLOW, size=56)


# 35.91 "In other words, the gaps weren't damage. They were doors."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 1000)
    kitchen(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    lv = [0.8, 0.8, 0.8] if T > 38.6 else [0.25, 0.0, 0.0]
    tray_dips(ctx, W / 2, 1170, 860, 3, 520, lv)
    if T > 38.6:
        for i in (1, 2):
            xx = W / 2 - 430 + i * 860 / 3
            arrow(ctx, xx - 70, 740, xx + 70, 760, pop(lt, 38.87 - 35.91), rgb=WHITE, w=12)
    ctx.restore()
    if T < 38.6:
        stamp(ctx, "DAMAGE?", W / 2, 330, (T - 37.88) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "DOORS", W / 2, 330, (T - 38.87) / 0.25, col=OKG, size=120)


# 39.14 "That's why your ice tray has those little dips in the walls."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    kitchen(ctx)
    tray_dips(ctx, W / 2, 1170, 900, 4, 500, [0.7, 0.7, 0.7, 0.7])
    if T > 40.6:
        for i in range(1, 4):
            thumb_circle(ctx, W / 2 - 450 + i * 225, 740, 75, 90)
    ctx.restore()
    label(ctx, "YOUR ICE TRAY", W / 2, 320, pop(lt, 39.42 - 39.14), rgb=YELLOW, size=54)


# 41.56 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (2.90, e2), (5.84, e3), (9.06, e4), (10.48, e5), (13.96, e6), (21.95, e7), (25.56, e8),
           (28.27, e9), (32.95, e10), (35.91, e11), (39.14, e12), (41.56, e13)]

SFX = [(0.2, "squish"), (0.7, "squish"), (1.2, "squish"), (1.65, "whoosh"), (1.8, "ding"), (2.0, "thud"), (2.85, "whoosh"),
       (5.07, "pop"), (6.76, "tick"), (7.40, "drum"), (9.4, "squish"), (9.9, "squish"), (10.45, "whoosh"), (12.24, "pop"),
       (12.97, "pop"), (13.9, "whoosh"), (15.41, "ding"), (16.44, "tick"), (19.03, "squish"), (21.54, "thud"),
       (21.9, "whoosh"), (23.52, "squish"), (25.01, "ding"), (25.5, "whoosh"), (27.73, "rise"), (28.2, "whoosh"),
       (29.61, "pop"), (31.91, "ding"), (32.9, "whoosh"), (34.53, "pop"), (35.85, "thud"), (37.88, "thud"),
       (38.87, "thud"), (39.1, "whoosh"), (40.69, "pop"), (41.5, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen(ctx, top=1400)
    tray(ctx, W / 2, 1390, 900, 2, 700, [0.55, 0.55], gaps=False, wall=150)
    ty = 1390 - 700
    ctx.move_to(W / 2 - 75, ty - 2); ctx.line_to(W / 2 - 8, ty + 200); ctx.line_to(W / 2 + 8, ty + 200); ctx.line_to(W / 2 + 75, ty - 2)
    ctx.close_path(); fill(ctx, (0.92, 0.95, 0.88))
    ctx.move_to(W / 2 - 75, ty); ctx.line_to(W / 2 - 8, ty + 200); ctx.line_to(W / 2 + 8, ty + 200); ctx.line_to(W / 2 + 75, ty); stroke(ctx, INKC, 7)
    thumb_circle(ctx, W / 2, ty + 90, 170, 170)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THESE", ("GAPS?", WHITE)], y=260, size=175)
