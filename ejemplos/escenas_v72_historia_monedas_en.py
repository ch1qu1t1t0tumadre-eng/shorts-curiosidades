"""v72 (EN) formato «historia»: por qué las monedas tienen rayitas en el canto (reeding / milled edge).
Las monedas eran de plata y oro de verdad; con el canto liso los ladrones limaban metal (clipping) y no se notaba;
con las rayitas, cualquier corte se ve al instante. Hoy los cuartos de dólar las conservan por tradición y para
distinguirlas al tacto (Wikipedia «Reeding», Mental Floss, APMEX)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.05, 33.74)   # "You see" -> "...seal on a jar."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
SILV = (0.82, 0.84, 0.89)
SILV_D = (0.56, 0.58, 0.66)
GOLDC = (0.98, 0.80, 0.30)
GOLD_D = (0.78, 0.56, 0.16)
WALL = (0.93, 0.84, 0.70)


def mint_bg(ctx, wall=WALL, floor_y=1300):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-260, W + 300, 180):
        ctx.rectangle(x, -300, 18, floor_y + 300); fill(ctx, mix(wall, INKC, 0.08))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.42, 0.32), 5)


def coin(ctx, x, y, r, ridges=True, bald=0.0, col=SILV, dark=SILV_D, tilt=0.50, thick=0.20, mark="★", a=1.0):
    """Moneda vista en 3/4: cara (elipse) arriba y canto abajo. ridges = rayitas en el canto.
    bald 0..1 = trozo del canto limado (se ve liso y brillante, rompiendo las rayitas)."""
    if a <= 0.01:
        return
    ctx.save(); ctx.translate(x, y)
    h = thick * r
    soft_shadow(ctx, 0, h + r * tilt + 18, r * 0.95, r * 0.12, 0.25)
    n = 60
    low = [(r * math.cos(math.pi * i / n), h + r * tilt * math.sin(math.pi * i / n)) for i in range(n, -1, -1)]
    up = [(r * math.cos(math.pi * i / n), r * tilt * math.sin(math.pi * i / n)) for i in range(0, n + 1)]
    ctx.move_to(*low[0])
    for p in low[1:] + up:
        ctx.line_to(*p)
    ctx.close_path(); fill_ink(ctx, dark, 5)
    if ridges:
        m = 46
        for i in range(1, m):
            ang = math.pi * i / m
            px = r * math.cos(ang); py = r * tilt * math.sin(ang)
            ctx.move_to(px, py + 3); ctx.line_to(px, py + h - 3); stroke(ctx, mix(dark, INKC, 0.45), max(2.0, r / 70))
    if bald > 0:   # trozo limado: liso y brillante
        a0, a1 = 0.18 * math.pi, (0.18 + 0.20 * bald) * math.pi
        pts = [(r * math.cos(t), r * tilt * math.sin(t) + 2) for t in [a0 + (a1 - a0) * k / 12 for k in range(13)]]
        pts += [(r * math.cos(t), h + r * tilt * math.sin(t) - 2) for t in [a1 - (a1 - a0) * k / 12 for k in range(13)]]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path(); fill(ctx, (0.97, 0.97, 1.0))
    ellipse(ctx, 0, 0, r, r * tilt); fill_ink(ctx, col, 5)
    ellipse(ctx, 0, 0, r * 0.80, r * tilt * 0.80); stroke(ctx, mix(col, INKC, 0.25), max(3, r / 45))
    ctx.save(); ctx.scale(1, tilt)
    text(ctx, mark, 0, 0, r * 0.75, mix(col, INKC, 0.30), shadow=False)
    ctx.restore()
    ellipse(ctx, -r * 0.35, -r * tilt * 0.35, r * 0.18, r * tilt * 0.10); fill(ctx, WHITE, 0.55)
    ctx.restore()


def file_tool(ctx, x, y, s, rot=0.0):
    """Lima de metal: mango de madera + barra con rayado."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -30, 0, 60, 170, 20); fill_ink(ctx, WOOD, 4)
    ctx.move_to(-22, 0); ctx.line_to(-18, -320); ctx.line_to(18, -320); ctx.line_to(22, 0); ctx.close_path()
    fill_ink(ctx, (0.62, 0.64, 0.70), 4)
    for k in range(14):
        ctx.move_to(-18, -20 - k * 21); ctx.line_to(18, -32 - k * 21); stroke(ctx, (0.42, 0.44, 0.50), 3)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.92, 0.90, 0.86), 5)
    ctx.move_to(-250, -560); ctx.line_to(0, -720); ctx.line_to(250, -560); ctx.close_path(); fill_ink(ctx, (0.80, 0.78, 0.74), 5)
    for c in range(4):
        ctx.rectangle(-190 + c * 110, -500, 40, 420); fill_ink(ctx, (0.85, 0.83, 0.80), 3)
    rrect(ctx, -60, -150, 120, 150, 8); fill_ink(ctx, (0.45, 0.40, 0.36), 4)
    rrect(ctx, -205, -640, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -600, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico lima rayitas en el canto de una moneda gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    mint_bg(ctx)
    worker(ctx, 870, 540, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    coin(ctx, 470, 880, 360, ridges=True)
    ph = math.sin(T * 10.0)
    fx, fy = 470 + 300 + 30 * ph, 880 + 150 + 12 * ph
    file_tool(ctx, fx, fy, 1.05, rot=-0.35 + 0.05 * ph)
    for j in range(6):   # virutas de metal
        q = (T * 2.6 + j / 6) % 1.0
        circle(ctx, fx - 120 + 30 * j - 40 * q, fy - 20 + 260 * q, 7); fill(ctx, (0.95, 0.96, 1.0), 1 - q)
    ctx.restore()


# 0.03 "This guy carved lines around every coin on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con rayitas, el limado se ve ✓ / liso, nadie lo nota ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.08), (dur - 1.65, 1.0)]), W / 2, 900)
        mint_bg(ctx)
        coin(ctx, 420, 640, 230, ridges=True)
        coin(ctx, 420, 1060, 230, ridges=False)
        ctx.restore()
        check(ctx, 860, 660, 1.6, pop(lt, 1.80), ok=True)
        check(ctx, 860, 1080, 1.6, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY DO COINS", ("HAVE RIDGES?", WHITE)], T, t_fin=2.8, size=88)


# 3.05 "See, two mints are making coins."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S MINT")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL MINT")
    ctx.restore()
    label(ctx, "TWO MINTS", W / 2, 300, pop(lt, 3.32 - 3.05), rgb=YELLOW, size=58)
    for k in range(3):
        coin(ctx, 300 + k * 240, 470, 70, ridges=True, a=pop(lt, 4.25 - 3.05 + 0.12 * k))


# 4.80 "His boss sees the scratches. Kid, you're ruining the money."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    mint_bg(ctx)
    coin(ctx, 620, 1000, 260, ridges=True)
    worker(ctx, 190, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.73 else "normal", look=1)
    if T > 5.73:
        thumb_circle(ctx, 620 + 150, 1000 + 160, 140, 90)
    ctx.restore()
    label(ctx, "BOSS", 190, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE RUINING IT!", W / 2, 330, pop(lt, 6.38 - 4.80), size=50)


# 7.84 "But the kid keeps carving."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    mint_bg(ctx)
    for k in range(3):
        coin(ctx, 330, 560 + k * 270, 130, ridges=T > 7.99 + 0.35 * k)
    worker(ctx, 840, 780, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ph = math.sin(T * 10)
    file_tool(ctx, 560 + 20 * ph, 1180, 0.8, rot=-0.5)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.24 "The other mint makes smooth, shiny silver coins. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    mint_bg(ctx, wall=(0.95, 0.86, 0.86))
    for k in range(3):
        coin(ctx, 330, 560 + k * 270, 130, ridges=False)
        tw = 0.5 + 0.5 * math.sin(T * 6 + k * 2)
        icon(ctx, "✨", 430, 500 + k * 270, 70 + 20 * tw, 1.0)
    worker(ctx, 860, 760, 0.7, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 11.91:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 11.91 - 9.24 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL MINT", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SMOOTH & SHINY", W / 2, 420, pop(lt, 10.24 - 9.24), rgb=YELLOW, size=48)


def street_bg(ctx, T):
    P = pal(T)
    sky(ctx, T, P)
    for k, c in enumerate(((0.92, 0.62, 0.48), (0.62, 0.72, 0.90), (0.95, 0.82, 0.50))):
        house2(ctx, 180 + k * 360, 1150, 1.1, col=c)
    ground(ctx, 1150, P, col=(0.60, 0.58, 0.60))


# 12.88 "Then the coins hit the street."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    street_bg(ctx, T)
    for k in range(3):   # monedas rodando por la calle
        x = -150 + ((T - 12.88) * 420 + k * 330) % 1400
        coin(ctx, x, 1180, 75, ridges=False, tilt=0.95, thick=0.10)
    ctx.restore()
    label(ctx, "THE STREET", W / 2, 300, pop(lt, 13.73 - 12.88), rgb=YELLOW, size=56)


def scale_beam(ctx, x, y, tilt, left_r, right_r):
    """Balanza: platillo izq. = moneda nueva, der. = moneda limada (más ligera, sube)."""
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-14, 0, 28, 300); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -120, 290, 240, 40, 12); fill_ink(ctx, WOOD_D, 4)
    ctx.save(); ctx.rotate(tilt)
    rrect(ctx, -300, -14, 600, 28, 12); fill_ink(ctx, (0.70, 0.60, 0.40), 4)
    for sx, rr in ((-1, left_r), (1, right_r)):
        px = sx * 280
        ctx.move_to(px, 0); ctx.line_to(px - 80, 160); ctx.move_to(px, 0); ctx.line_to(px + 80, 160); stroke(ctx, INKC, 4)
        ctx.save(); ctx.translate(px, 170); ctx.rotate(-tilt)
        ellipse(ctx, 0, 0, 110, 22); fill_ink(ctx, (0.80, 0.70, 0.45), 4)
        coin(ctx, 0, -30, rr, ridges=False, tilt=0.45)
        ctx.restore()
    ctx.restore()
    ctx.restore()


# 14.45 "Week one, a crook shaves a tiny sliver off the edge. Month one, smooth coins are getting lighter.
#        By year one, nobody trusts them."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.22 else (1 if T < 19.29 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    street_bg(ctx, T)
    if stage == 0:
        gent(ctx, 850, 820, 0.55)
        coin(ctx, 430, 920, 220, ridges=False)
        ph = math.sin(T * 11)
        file_tool(ctx, 430 + 210 + 15 * ph, 920 + 120, 0.95, rot=-0.4)
        if T > 15.88:   # la viruta de plata
            q = clamp((T - 15.88) / 1.0)
            ctx.save(); ctx.translate(560, 1080 + 120 * q); ctx.rotate(2.0 * q)
            ctx.move_to(-40, 0); ctx.curve_to(-10, -30, 30, -20, 40, 10); stroke(ctx, (0.95, 0.96, 1.0), 12)
            ctx.restore()
            thumb_circle(ctx, 560, 1100 + 120 * q, 80, 60)
    elif stage == 1:
        tilt = 0.22 * ease(clamp((T - 17.6) / 0.8))
        scale_beam(ctx, W / 2, 720, tilt, 95, 80)
    else:
        rrect(ctx, 120, 900, 840, 60, 14); fill_ink(ctx, WOOD, 5)   # mostrador
        worker(ctx, 300, 600, 0.95, T, col=(0.40, 0.65, 0.45), k=4, hat_kind="none", mood="shock")
        coin(ctx, 680, 820, 110, ridges=False)
        check(ctx, 680, 640, 1.3, pop(lt, 20.15 - 14.45), ok=False)
    ctx.restore()
    if stage == 0:
        label(ctx, "CROOK", 850, 650, pop(lt, 15.06 - 14.45), rgb=RED, size=46)
    step = ("WEEK 1", "MONTH 1", "YEAR 1")[stage]
    cal(ctx, W / 2, 360, 0.7, "SMOOTH COINS", step, col=RED)
    if stage == 0 and T > 16.13:
        label(ctx, "SLIVER", 300, 1280, pop(lt, 16.13 - 14.45), rgb=RED, size=52)
    if stage == 1:
        label(ctx, "LIGHTER", W / 2, 1260, pop(lt, 18.85 - 14.45), rgb=RED, size=56)
    if stage == 2:
        label(ctx, "NOBODY TRUSTS THEM", W / 2, 1260, pop(lt, 20.15 - 14.45), rgb=RED, size=52)


# 21.14 "His boss checks the kid's coins. Not one was shaved."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    mint_bg(ctx)
    for k in range(3):
        coin(ctx, 230 + k * 310, 1080, 120, ridges=True)
    worker(ctx, 540, 560, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 22.86 else "normal")
    ctx.restore()
    label(ctx, "THE KID'S COINS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "NOT ONE SHAVED", W / 2, 1270, pop(lt, 22.86 - 21.14), rgb=OKG, size=56)


# 24.05 "You see, coins used to be real silver and gold."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    spotlight(ctx, W / 2, 900, 520, 0.35)
    coin(ctx, 330, 900, 200, ridges=False, a=pop(lt, 24.54 - 24.05))
    coin(ctx, 760, 900, 200, ridges=False, col=GOLDC, dark=GOLD_D, a=pop(lt, 24.79 - 24.05))
    ctx.restore()
    label(ctx, "REAL SILVER", 330, 1200, pop(lt, 25.71 - 24.05), rgb=(0.70, 0.74, 0.82), size=46)
    label(ctx, "REAL GOLD", 760, 1200, pop(lt, 26.07 - 24.05), rgb=GOLD, size=46)
    label(ctx, "WORTH ITS METAL", W / 2, 360, pop(lt, 24.54 - 24.05), rgb=YELLOW, size=54)


# 26.50 "On a smooth edge, crooks could file off a little metal and nobody noticed."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    coin(ctx, 480, 900, 300, ridges=False)
    if T < 29.22:
        ph = math.sin(T * 11)
        file_tool(ctx, 480 + 280 + 18 * ph, 900 + 140, 1.0, rot=-0.4)
        for j in range(5):
            q = (T * 2.4 + j / 5) % 1.0
            circle(ctx, 700 - 25 * j, 1060 + 200 * q, 7); fill(ctx, (0.95, 0.96, 1.0), 1 - q)
    ctx.restore()
    label(ctx, "SMOOTH EDGE", W / 2, 330, pop(lt, 26.69 - 26.50), rgb=YELLOW, size=54)
    if T > 29.22:
        label(ctx, "LOOKS PERFECT", W / 2, 1270, pop(lt, 29.22 - 26.50), rgb=RED, size=54)


# 30.00 "But shave carved lines, and the cut shows instantly."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bg_dark(ctx, T)
    b = clamp((T - 30.3) / 1.2)
    coin(ctx, 480, 900, 300, ridges=True, bald=b)
    if T < 31.6:
        ph = math.sin(T * 11)
        file_tool(ctx, 480 + 230 + 18 * ph, 900 + 170, 1.0, rot=-0.4)
    else:
        thumb_circle(ctx, 480 + 230, 900 + 200, 120, 90)
    ctx.restore()
    label(ctx, "RIDGED EDGE", W / 2, 330, pop(lt, 0.2), rgb=YELLOW, size=54)
    if T > 31.53:
        label(ctx, "CAUGHT!", W / 2, 1270, pop(lt, 31.53 - 30.00), rgb=OKG, size=64)


# 32.55 "Like the seal on a jar."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    rrect(ctx, 330, 700, 420, 480, 60); fill_ink(ctx, (0.75, 0.88, 0.95), 5)        # tarro
    rrect(ctx, 360, 860, 360, 280, 40); fill(ctx, (0.85, 0.30, 0.35))                  # mermelada
    rrect(ctx, 310, 610, 460, 110, 20); fill_ink(ctx, GOLD, 5)                          # tapa
    broken = T > 33.09
    ctx.move_to(310, 720); ctx.line_to(770, 720); stroke(ctx, RED if not broken else (0.95, 0.95, 0.95), 16)
    if broken:
        ctx.move_to(560, 700); ctx.line_to(600, 760); ctx.line_to(640, 700); stroke(ctx, RED, 10)
    ctx.restore()
    label(ctx, "SEAL", W / 2, 360, pop(lt, 32.84 - 32.55), rgb=YELLOW, size=60)
    if broken:
        label(ctx, "BROKEN = TAMPERED", W / 2, 1280, pop(lt, 33.09 - 32.55), rgb=RED, size=48)


# 33.74 "In other words, the lines weren't decoration. They were a lock."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    mint_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    coin(ctx, W / 2, 900, 330, ridges=True)
    if T > 36.42:
        icon(ctx, "🔒", W / 2, 1180, 200, pop(lt, 36.42 - 33.74))
    ctx.restore()
    if T < 35.77:
        stamp(ctx, "DECORATION?", W / 2, 330, (T - 34.63) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "A LOCK", W / 2, 330, (T - 35.86) / 0.25, col=OKG, size=120)


# 36.57 "That's why the quarter in your pocket has ridges."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.22, 0.35, 0.60))   # vaquero
    for y in range(-300, H + 300, 22):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y + 300); stroke(ctx, (0.26, 0.40, 0.66), 3)
    ctx.move_to(170, 560); ctx.line_to(910, 560); ctx.line_to(880, 1250); ctx.curve_to(700, 1320, 380, 1320, 200, 1250)
    ctx.close_path(); fill_ink(ctx, (0.25, 0.39, 0.66), 6)
    ctx.move_to(185, 600); ctx.line_to(895, 600); stroke(ctx, GOLD, 5)
    coin(ctx, 540, 500, 190, ridges=True, mark="25")
    ctx.move_to(170, 690); ctx.line_to(910, 690); ctx.line_to(905, 760); ctx.line_to(175, 760); ctx.close_path()
    fill_ink(ctx, (0.25, 0.39, 0.66), 6)
    if T > 38.13:
        thumb_circle(ctx, 540 + 60, 500 + 120, 170, 60)
    ctx.restore()
    label(ctx, "YOUR QUARTER", W / 2, 330, pop(lt, 37.06 - 36.57), rgb=YELLOW, size=56)


# 39.03 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.05, e2), (4.80, e3), (7.84, e4), (9.24, e5), (12.88, e6), (14.45, e7), (21.14, e8),
           (24.05, e9), (26.50, e10), (30.00, e11), (32.55, e12), (33.74, e13), (36.57, e14), (39.03, e15)]

SFX = [(0.2, "crack"), (0.8, "crack"), (1.4, "crack"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.0, "whoosh"), (3.32, "pop"), (4.75, "whoosh"), (5.73, "tick"), (6.38, "drum"), (7.8, "whoosh"),
       (8.0, "crack"), (8.35, "crack"), (8.7, "crack"), (9.2, "whoosh"), (10.24, "pop"), (11.91, "pop"),
       (12.85, "whoosh"), (14.4, "whoosh"), (15.88, "crack"), (17.22, "tick"), (17.6, "thud"), (19.29, "tick"),
       (20.15, "thud"), (21.1, "whoosh"), (22.86, "ding"), (24.0, "whoosh"), (25.43, "pop"), (26.07, "pop"),
       (26.45, "whoosh"), (29.22, "drum"), (29.95, "whoosh"), (31.53, "ding"), (32.5, "whoosh"), (33.09, "crack"),
       (34.63, "thud"), (35.86, "thud"), (36.42, "pop"), (36.52, "whoosh"), (38.13, "pop"), (38.98, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    mint_bg(ctx, floor_y=1500)
    coin(ctx, W / 2, 1000, 400, ridges=True)
    thumb_circle(ctx, W / 2 + 80, 1000 + 215, 240, 95)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("RIDGES?", WHITE)], y=260, size=175)
