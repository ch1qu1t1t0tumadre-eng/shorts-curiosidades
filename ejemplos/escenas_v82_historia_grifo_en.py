"""v82 (EN) formato «historia»: por qué los grifos tienen una rejilla (aireador) en la punta.
El aireador divide el chorro en muchos hilos y mete aire: el agua sale espumosa, cae suave y salpica menos;
muchos ahorran agua (EPA WaterSense: ~30 % menos que un grifo estándar). Fuentes: Wikipedia «Faucet aerator»,
Hunker, EPA WaterSense."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.21, 36.35)   # "You see" -> "...whipped cream."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
CHROME = (0.80, 0.83, 0.88)
WATER = (0.55, 0.80, 1.0)
FOAM = (0.88, 0.95, 1.0)
TILE = (0.93, 0.90, 0.80)
MESH = (0.55, 0.57, 0.62)


def kitchen_bg(ctx, wall=TILE, counter_y=1100):
    ctx.rectangle(-300, -300, W + 600, counter_y + 300); fill(ctx, wall)
    for y in range(-300, counter_y, 110):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.10), 3)
    ctx.rectangle(-300, counter_y, W + 600, 70); fill_ink(ctx, (0.55, 0.45, 0.38), 5)
    ctx.rectangle(-300, counter_y + 70, W + 600, 1200); fill_ink(ctx, (0.75, 0.62, 0.50), 5)


def sink(ctx, x, y, w=520):
    """Pila empotrada en la encimera (y = encimera)."""
    ellipse(ctx, x, y + 10, w / 2, 40); fill_ink(ctx, mix(CHROME, INKC, 0.25), 5)
    ellipse(ctx, x, y + 14, w / 2 - 20, 30); fill(ctx, mix(CHROME, INKC, 0.45))


def faucet(ctx, x, y, s, T, screen=True, flow=0.0, mode="soft", fall=600, splash=0.0, base=True):
    """Caño de grifo con la punta en (x, y) apuntando hacia abajo. flow 0..1; mode soft (espumoso) | hard (chorro
    liso); fall = largo del chorro en px de pantalla; splash 0..1 = gotas saltando al chocar."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # chorro (dibujado primero, sale de la punta)
    if flow > 0:
        L = fall / s
        if mode == "soft":
            ctx.rectangle(-34, 0, 68, L); fill(ctx, FOAM, 0.95)
            for k in range(14):
                q = (T * 1.6 + k / 14) % 1.0
                circle(ctx, -22 + (k * 13 % 44), q * L, 6 + (k % 3) * 2); fill_ink(ctx, WHITE, 1.5)
            ctx.rectangle(-34, 0, 68, L); stroke(ctx, mix(FOAM, INKC, 0.25), 3)
        else:
            ctx.rectangle(-22, 0, 44, L); fill(ctx, WATER, 0.75)
            for k in range(4):
                q = (T * 3 + k / 4) % 1.0
                ctx.move_to(-10 + 8 * k, q * L); ctx.line_to(-10 + 8 * k, q * L + 60); stroke(ctx, WHITE, 3, 0.7)
        if splash > 0:
            for k in range(10):
                side = -1 if k % 2 else 1
                q = (T * 2.2 + k * 0.17) % 1.0
                dx = side * (60 + 260 * q) * (0.6 + 0.4 * (k % 3) / 2)
                dy = -320 * q + 420 * q * q
                ellipse(ctx, dx, L + dy, 10, 14); fill_ink(ctx, WATER, 2)
    # caño
    ctx.move_to(0, -30); ctx.curve_to(0, -260, -40, -330, -260, -330); ctx.line_to(-420, -330)
    stroke(ctx, INKC, 96);
    ctx.move_to(0, -30); ctx.curve_to(0, -260, -40, -330, -260, -330); ctx.line_to(-420, -330)
    stroke(ctx, CHROME, 80)
    ctx.move_to(-20, -60); ctx.curve_to(-20, -240, -50, -300, -260, -305); stroke(ctx, WHITE, 10, 0.5)
    # punta
    rrect(ctx, -50, -40, 100, 50, 10); fill_ink(ctx, mix(CHROME, INKC, 0.08), 5)
    if screen:
        ellipse(ctx, 0, 10, 44, 12); fill_ink(ctx, MESH, 3)
        ctx.save(); ellipse(ctx, 0, 10, 44, 12); ctx.clip()
        for k in range(-5, 6):
            ctx.move_to(k * 8, -10); ctx.line_to(k * 8, 30); stroke(ctx, (0.35, 0.36, 0.40), 1.5)
            ctx.move_to(-50, 10 + k * 3); ctx.line_to(50, 10 + k * 3); stroke(ctx, (0.35, 0.36, 0.40), 1.0)
        ctx.restore()
    else:
        ellipse(ctx, 0, 10, 44, 12); fill_ink(ctx, (0.10, 0.10, 0.12), 3)
    ctx.restore()


def mesh_disc(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    circle(ctx, 0, 0, r); fill_ink(ctx, CHROME, 5)
    circle(ctx, 0, 0, r * 0.8); fill(ctx, MESH)
    ctx.save(); circle(ctx, 0, 0, r * 0.8); ctx.clip()
    n = 10
    for k in range(-n, n + 1):
        ctx.move_to(k * r * 0.8 / n * 1.0, -r); ctx.line_to(k * r * 0.8 / n, r); stroke(ctx, (0.30, 0.31, 0.35), 3)
        ctx.move_to(-r, k * r * 0.8 / n); ctx.line_to(r, k * r * 0.8 / n); stroke(ctx, (0.30, 0.31, 0.35), 3)
    ctx.restore()
    circle(ctx, 0, 0, r * 0.8); stroke(ctx, INKC, 4)
    ctx.restore()


def guy_wet(ctx, x, y, s, T, wet=0.0, mood="normal", tie=RED):
    worker(ctx, x, y, s, T, col=(0.25, 0.28, 0.40), k=7, mood=mood, hat_kind="none", tie=tie)
    if wet > 0:
        ellipse(ctx, x, y + 175 * s, 60 * s * wet, 34 * s * wet); fill(ctx, (0.20, 0.45, 0.85), 0.7)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico mete una rejilla en la punta de un grifo gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    kitchen_bg(ctx, counter_y=1250)
    faucet(ctx, 520, 640, 3.4, T, screen=True, flow=0.0)
    q = (T * 0.8) % 1.0
    up = 1 - clamp(q / 0.6)
    mesh_disc(ctx, 520, 900 + 200 * up, 170, rot=T * 3)
    worker(ctx, 900, 900, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()


# 0.03 "This guy put a tiny screen in every faucet on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con rejilla, chorro espumoso sin salpicar ✓ / sin rejilla, salpica ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        kitchen_bg(ctx, counter_y=1100)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        sink(ctx, 270, 1100, 440)
        faucet(ctx, 290, 560, 1.3, T, screen=True, flow=1.0, mode="soft", fall=540)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        sink(ctx, 810, 1100, 440)
        faucet(ctx, 830, 560, 1.3, T, screen=False, flow=1.0, mode="hard", fall=540, splash=1.0)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1260, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1260, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY IS THERE", ("A SCREEN?", WHITE)], T, t_fin=2.8, size=96)


# 3.73 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S FAUCETS"), (800, RIV, "RIVAL FAUCETS")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
        for c in range(3):
            rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -620, 40, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST FAUCET", W / 2, 300, pop(lt, 4.16 - 3.73), rgb=YELLOW, size=56)


# 5.40 "His boss sees the screen. Kid, you're blocking the water."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen_bg(ctx)
    sink(ctx, 640, 1100, 460)
    faucet(ctx, 660, 640, 1.4, T, screen=True, flow=0.0)
    worker(ctx, 170, 800, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.44 else "normal", look=1)
    if T > 6.44:
        thumb_circle(ctx, 660, 660, 130, 90)
    ctx.restore()
    label(ctx, "BOSS", 170, 600, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE BLOCKING THE WATER!", W / 2, 330, pop(lt, 6.82 - 5.40), size=48)


# 8.18 "But the kid keeps installing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    kitchen_bg(ctx)
    for k in range(3):
        faucet(ctx, 260 + k * 250, 820, 0.6, T, screen=T > 8.82 + 0.3 * k, flow=0.0)
        if T > 8.82 + 0.3 * k:
            icon(ctx, "✅", 260 + k * 250, 1000, 70, pop(lt, 8.82 - 8.18 + 0.3 * k))
    worker(ctx, 900, 800, 0.85, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.73 "The other company makes faucets with a wide open spout. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.95, 0.86, 0.86))
    sink(ctx, 480, 1100, 460)
    faucet(ctx, 500, 640, 1.4, T, screen=False, flow=0.0)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 560, 470, 90 + 30 * tw, 1.0)
    worker(ctx, 930, 780, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.67:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1280, 100, pop(lt, 12.67 - 9.73 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL FAUCETS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "WIDE OPEN", W / 2, 420, pop(lt, 11.45 - 9.73), rgb=YELLOW, size=52)


# 13.54 "Then people start washing up."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.95, 0.86, 0.86))
    worker(ctx, 300, 780, 1.0, T, col=(0.45, 0.70, 0.45), k=4, mood="feliz", hat_kind="none", arm=0.7)
    sink(ctx, 620, 1100, 440)
    faucet(ctx, 640, 640, 1.3, T, screen=False, flow=1.0, mode="hard", fall=440)
    for k in range(3):
        ellipse(ctx, 560 + 60 * k, 1090 - 10 * k, 46, 16); fill_ink(ctx, WHITE, 4)   # platos
    ctx.restore()
    label(ctx, "WASHING UP", W / 2, 300, pop(lt, 14.29 - 13.54), rgb=YELLOW, size=58)


# 14.97 "Day one, a splash on the counter. Week one, water bounces off every spoon. By month one, a guy on his way to
#        a job interview gets soaked across his pants."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.50 else (1 if T < 18.88 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.95, 0.86, 0.86))
    if stage == 0:
        sink(ctx, W / 2, 1100, 480)
        faucet(ctx, W / 2 + 20, 600, 1.4, T, screen=False, flow=1.0, mode="hard", fall=480,
               splash=clamp((T - 15.5) / 0.3))
        for k in range(4):
            ellipse(ctx, 180 + 230 * k, 1118, 36, 10); fill(ctx, WATER, 0.8 * clamp((T - 15.8) / 0.4))
    elif stage == 1:
        sink(ctx, W / 2, 1100, 480)
        faucet(ctx, W / 2 + 20, 600, 1.4, T, screen=False, flow=1.0, mode="hard", fall=400, splash=1.0)
        ctx.save(); ctx.translate(W / 2 + 20, 1010); ctx.rotate(-0.3)
        ellipse(ctx, 0, 0, 70, 30); fill_ink(ctx, CHROME, 4)
        ctx.move_to(60, 0); ctx.line_to(260, -10); stroke(ctx, INKC, 22); ctx.move_to(60, 0); ctx.line_to(260, -10); stroke(ctx, CHROME, 14)
        ctx.restore()
        if T > 17.42:
            thumb_circle(ctx, W / 2 + 20, 980, 220, 120)
    else:
        sink(ctx, 380, 1100, 420)
        faucet(ctx, 400, 640, 1.2, T, screen=False, flow=1.0, mode="hard", fall=380,
               splash=1.0)
        guy_wet(ctx, 720, 720, 1.0, T, wet=clamp((T - 21.4) / 0.4), mood="shock" if T > 21.51 else "normal")
        ctx.restore()
        ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
        if T > 20.58:
            icon(ctx, "💼", 960, 1040, 110, pop(lt, 20.58 - 14.97))
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S FAUCETS", step, col=RED)
    if stage == 0 and T > 15.66:
        label(ctx, "SPLASH", W / 2, 1290, pop(lt, 15.66 - 14.97), rgb=RED, size=58)
    if stage == 1 and T > 17.42:
        label(ctx, "BOUNCES", W / 2, 1290, pop(lt, 17.42 - 14.97), rgb=RED, size=58)
    if stage == 2 and T > 21.51:
        label(ctx, "SOAKED", W / 2, 1290, pop(lt, 21.51 - 14.97), rgb=RED, size=62)


# 22.84 "His boss checks the kid's sinks. Bone dry."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen_bg(ctx)
    sink(ctx, 380, 1100, 420)
    faucet(ctx, 400, 640, 1.2, T, screen=True, flow=1.0, mode="soft", fall=440)
    guy_wet(ctx, 820, 720, 1.0, T, wet=0.0, mood="feliz")
    ctx.restore()
    label(ctx, "THE KID'S SINKS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "BONE DRY", W / 2, 1290, pop(lt, 24.49 - 22.84), rgb=OKG, size=62)


# 25.21 "You see, that screen splits the water into tiny streams and pulls air in with it."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    # un chorro grande entra por arriba, la rejilla lo parte en hilos, entra aire
    ctx.rectangle(W / 2 - 70, 300, 140, 260); fill(ctx, WATER, 0.85)
    ctx.rectangle(W / 2 - 300, 560, 600, 50); fill_ink(ctx, MESH, 4)
    for k in range(-14, 15):
        ctx.move_to(W / 2 + k * 20, 560); ctx.line_to(W / 2 + k * 20, 610); stroke(ctx, INKC, 2)
    sp = clamp((T - 26.23) / 0.5)
    for k in range(9):
        x0 = W / 2 - 160 + 40 * k
        ctx.move_to(x0, 612); ctx.line_to(x0, 612 + 600 * sp); stroke(ctx, WATER, 12, 0.9)
    if T > 28.5:
        a = clamp((T - 28.5) / 0.4)
        for side in (-1, 1):
            for j in range(3):
                q = (T * 1.5 + j / 3) % 1.0
                circle(ctx, W / 2 + side * (420 - 200 * q), 640 + 60 * j, 18); fill_ink(ctx, WHITE, 3)
                ctx.move_to(W / 2 + side * 480, 640 + 60 * j); ctx.line_to(W / 2 + side * 260, 640 + 60 * j)
                stroke(ctx, WHITE, 5, 0.5 * a)
        for k in range(16):
            q = (T * 1.2 + k / 16) % 1.0
            circle(ctx, W / 2 - 160 + (k * 23 % 320), 650 + 560 * q, 9); fill_ink(ctx, WHITE, 2)
    ctx.restore()
    label(ctx, "TINY STREAMS", W / 2, 230, pop(lt, 27.34 - 25.21), rgb=YELLOW, size=54)
    if T > 28.76:
        label(ctx, "+ AIR", W / 2, 1290, pop(lt, 28.76 - 25.21), rgb=OKG, size=66)


# 29.52 "Bubbly water lands soft instead of slamming and bouncing."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    kitchen_bg(ctx, counter_y=1100)
    ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
    sink(ctx, 270, 1100, 440)
    faucet(ctx, 290, 560, 1.3, T, screen=True, flow=1.0, mode="soft", fall=520)
    ctx.restore()
    ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
    sink(ctx, 810, 1100, 440)
    faucet(ctx, 830, 560, 1.3, T, screen=False, flow=1.0, mode="hard", fall=520, splash=1.0)
    ctx.restore()
    ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
    ctx.restore()
    label(ctx, "SOFT", 270, 300, pop(lt, 30.49 - 29.52), rgb=OKG, size=60)
    if T > 31.46:
        label(ctx, "SLAMS", 810, 300, pop(lt, 31.46 - 29.52), rgb=RED, size=60)


# 32.53 "And many of them save about thirty percent of the water."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.06), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    lvl = 1.0 - 0.3 * clamp((T - 33.6) / 0.8)
    rrect(ctx, W / 2 - 220, 450, 440, 700, 40); fill_ink(ctx, (0.85, 0.90, 0.98), 6)
    h = 660 * lvl
    rrect(ctx, W / 2 - 200, 1130 - h, 400, h, 30); fill(ctx, WATER)
    if lvl < 0.99:
        ctx.rectangle(W / 2 - 200, 1130 - 660, 400, 660 - h); fill(ctx, RED, 0.15)
    ctx.restore()
    label(ctx, "SAVES WATER", W / 2, 300, pop(lt, 33.18 - 32.53), rgb=YELLOW, size=56)
    if T > 33.63:
        label(ctx, "ABOUT -30%", W / 2, 1290, pop(lt, 33.63 - 32.53), rgb=OKG, size=66)


# 34.84 "Like a whisk making whipped cream."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    g = clamp((T - 35.2) / 1.0)
    ctx.move_to(W / 2 - 330, 900); ctx.curve_to(W / 2 - 300, 1250, W / 2 + 300, 1250, W / 2 + 330, 900)
    ctx.close_path(); fill_ink(ctx, (0.95, 0.70, 0.45), 6)
    ellipse(ctx, W / 2, 900 - 160 * g, 300, 60 + 120 * g); fill_ink(ctx, WHITE, 4)
    ctx.save(); ctx.translate(W / 2 + 40 * math.sin(T * 14), 760 - 120 * g); ctx.rotate(0.3 * math.sin(T * 14))
    for k in range(-2, 3):
        ellipse(ctx, k * 16, 0, 30 - 5 * abs(k), 110); stroke(ctx, CHROME, 8)
    rrect(ctx, -18, -400, 36, 300, 16); fill_ink(ctx, (0.95, 0.55, 0.20), 4)
    ctx.restore()
    ctx.restore()
    label(ctx, "WHIPPED CREAM", W / 2, 330, pop(lt, 35.77 - 34.84), rgb=YELLOW, size=56)


# 36.35 "In other words, the screen wasn't blocking the water. It was fluffing it."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    kitchen_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    sink(ctx, W / 2 - 20, 1100, 480)
    faucet(ctx, W / 2, 620, 1.5, T, screen=True, flow=1.0 if T > 39.32 else 0.0, mode="soft", fall=480)
    ctx.restore()
    if T < 38.92:
        stamp(ctx, "BLOCKING?", W / 2, 330, (T - 38.14) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "FLUFFING IT", W / 2, 330, (T - 39.32) / 0.25, col=OKG, size=100)


# 39.92 "That's why your faucet has a little screen."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.90, 0.92, 0.96))
    sink(ctx, W / 2 - 20, 1100, 480)
    faucet(ctx, W / 2, 620, 1.9, T, screen=True, flow=0.0)
    if T > 41.19:
        thumb_circle(ctx, W / 2, 640, 150, 90)
    ctx.restore()
    label(ctx, "YOUR FAUCET", W / 2, 300, pop(lt, 40.45 - 39.92), rgb=YELLOW, size=58)


# 41.71 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.73, e2), (5.40, e3), (8.18, e4), (9.73, e5), (13.54, e6), (14.97, e7), (22.84, e8),
           (25.21, e9), (29.52, e10), (32.53, e11), (34.84, e12), (36.35, e13), (39.92, e14), (41.71, e15)]

SFX = [(0.4, "pop"), (1.2, "pop"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.7, "whoosh"), (4.16, "pop"), (5.36, "whoosh"), (6.44, "tick"), (6.82, "drum"), (8.14, "whoosh"),
       (8.82, "pop"), (9.12, "pop"), (9.42, "pop"), (9.7, "whoosh"), (11.45, "pop"), (12.67, "pop"),
       (13.5, "whoosh"), (14.29, "pop"), (14.93, "whoosh"), (15.66, "thud"), (16.50, "tick"), (17.42, "thud"),
       (18.88, "tick"), (21.51, "drum"), (22.8, "whoosh"), (24.49, "ding"), (25.17, "whoosh"), (26.23, "pop"),
       (28.76, "pop"), (29.48, "whoosh"), (31.46, "thud"), (32.49, "whoosh"), (33.63, "ding"), (34.8, "whoosh"),
       (38.14, "thud"), (39.32, "thud"), (39.88, "whoosh"), (41.19, "pop"), (41.67, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen_bg(ctx, counter_y=1500)
    faucet(ctx, 600, 820, 3.0, 0.0, screen=True, flow=0.0)
    thumb_circle(ctx, 600, 850, 230, 140)
    mesh_disc(ctx, 600, 1330, 230)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY IS THERE", ("A SCREEN?", WHITE)], y=260, size=150)
