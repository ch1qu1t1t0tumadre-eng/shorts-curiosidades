"""v96 (EN) formato «historia»: el tapón cromado junto al grifo de la cocina (air gap del lavavajillas).
La manguera de desagüe del lavavajillas sube al air gap y baja al desagüe: el hueco de aire rompe el sifón,
así el agua sucia del fregadero atascado no puede ser succionada de vuelta al lavavajillas; si hay atasco,
el agua sale por la rejilla del tapón al fregadero. Fuentes: Wikipedia «Air gap (plumbing)»; Hunker
«What is a dishwasher air gap»; Sears Home Services «How does a dishwasher air gap work»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.52, 37.36)   # "You see" -> "...off a straw."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
CHROME = (0.80, 0.84, 0.90)
CHROME_D = (0.55, 0.60, 0.68)
COUNTER = (0.32, 0.34, 0.40)
CAB = (0.93, 0.86, 0.74)
DIRTY = (0.52, 0.40, 0.22)
CLEANW = (0.45, 0.72, 0.98)
HOSE = (0.30, 0.32, 0.36)
WALL = (0.90, 0.93, 0.88)


def wall_bg(ctx, floor_y=1380):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, WALL)
    for y in range(-300, floor_y, 120):
        for x in range(-300 + (60 if (y // 120) % 2 else 0), W + 300, 120):
            rrect(ctx, x + 4, y + 4, 112, 112, 6); fill(ctx, mix(WALL, WHITE, 0.5))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.70, 0.56, 0.42), 5)


def chrome_cap(ctx, x, y, s, T=0.0, spill=0.0):
    """Air gap. (x, y) = base sobre la encimera."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -20, 140, 20, 6); fill_ink(ctx, CHROME_D, 4)
    rrect(ctx, -50, -150, 100, 135, 22); fill_ink(ctx, CHROME, 5)
    ctx.move_to(-50, -120); ctx.curve_to(-50, -175, 50, -175, 50, -120); fill_ink(ctx, CHROME, 5)
    for k in range(3):
        rrect(ctx, -34 + 26 * k, -110, 14, 46, 6); fill(ctx, (0.25, 0.28, 0.32))
    ctx.rectangle(-36, -145, 12, 120); fill(ctx, WHITE, 0.55)
    if spill > 0:
        for k in range(4):
            q = (T * 2.2 + k / 4) % 1.0
            circle(ctx, -60 - 80 * q, -85 + 140 * q * q, 12 * spill); fill(ctx, DIRTY if spill > 1.5 else CLEANW, 0.9)
    ctx.restore()


def faucet(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -40, -30, 80, 30, 8); fill_ink(ctx, CHROME_D, 4)
    ctx.move_to(0, -20); ctx.line_to(0, -260); ctx.curve_to(0, -360, -170, -360, -170, -260)
    ctx.line_to(-170, -200); stroke(ctx, INKC, 34); ctx.move_to(0, -20); ctx.line_to(0, -260)
    ctx.curve_to(0, -360, -170, -360, -170, -260); ctx.line_to(-170, -200); stroke(ctx, CHROME, 24)
    rrect(ctx, 20, -170, 90, 26, 10); fill_ink(ctx, CHROME, 4)
    ctx.restore()


def plates(ctx, x, y, s, dirty=0.0):
    for k in range(4):
        px = x + (-90 + 60 * k) * s
        ellipse(ctx, px, y, 26 * s, 80 * s); fill_ink(ctx, mix(WHITE, DIRTY, dirty), 4)
        if dirty > 0.4:
            circle(ctx, px, y - 20 * s, 12 * s * dirty); fill(ctx, (0.35, 0.25, 0.12))
            circle(ctx, px + 6 * s, y + 30 * s, 8 * s * dirty); fill(ctx, (0.35, 0.25, 0.12))


def kitchen_cut(ctx, x, y, s, T, gap=True, basin=0.0, back=0.0, dish_dirty=0.0, spill=0.0, flow=None):
    """Corte de la cocina. (x, y) = centro de la encimera. basin: nivel de agua sucia del fregadero 0..1.
    back: agua sucia subiendo por la manguera hacia el lavavajillas 0..1. flow: 'out' (agua del lavavajillas al
    desagüe, azul) o 'back' (sucia al lavavajillas)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # muebles
    ctx.rectangle(-380, 0, 760, 700); fill_ink(ctx, CAB, 5)
    # lavavajillas
    rrect(ctx, 60, 40, 300, 620, 14); fill_ink(ctx, (0.86, 0.88, 0.92), 5)
    rrect(ctx, 85, 90, 250, 520, 10); fill(ctx, (0.30, 0.34, 0.42))
    plates(ctx, 210, 260, 1.0, dish_dirty)
    plates(ctx, 210, 480, 1.0, dish_dirty)
    if dish_dirty > 0:
        rrect(ctx, 85, 610 - 200 * dish_dirty, 250, 200 * dish_dirty, 6); fill(ctx, DIRTY, 0.75)
    # fregadero (cubeta en corte)
    ctx.rectangle(-330, 0, 330, 200); fill_ink(ctx, (0.75, 0.78, 0.84), 5)
    ctx.rectangle(-315, 0, 300, 185); fill(ctx, (0.92, 0.94, 0.97))
    if basin > 0:
        ctx.rectangle(-315, 185 - 175 * basin, 300, 175 * basin); fill(ctx, DIRTY, 0.85)
    # tubo de desagüe
    ctx.move_to(-165, 200); ctx.line_to(-165, 440); ctx.curve_to(-165, 540, -40, 540, -40, 440)
    ctx.move_to(-40, 440); ctx.line_to(-40, 700); stroke(ctx, INKC, 46); ctx.move_to(-165, 200); ctx.line_to(-165, 440)
    ctx.curve_to(-165, 540, -40, 540, -40, 440); ctx.line_to(-40, 700); stroke(ctx, (0.85, 0.85, 0.85), 34)
    # manguera
    if gap:
        pts = [(330, 60), (330, -20), (180, -20)]
        ctx.move_to(330, 60); ctx.curve_to(330, -60, 200, 10, 190, -5); stroke(ctx, HOSE, 22)
        ctx.move_to(170, -5); ctx.curve_to(150, 60, -150, 260, -160, 330); stroke(ctx, HOSE, 22)
    else:
        ctx.move_to(330, 60); ctx.curve_to(330, -40, 60, 120, -40, 300); ctx.line_to(-150, 340); stroke(ctx, HOSE, 22)
    # encimera
    ctx.rectangle(-400, -30, 800, 34); fill_ink(ctx, COUNTER, 5)
    ctx.rectangle(-330, -30, 330, 34); fill(ctx, (0.75, 0.78, 0.84))
    faucet(ctx, -60, -30, 0.9)
    if gap:
        chrome_cap(ctx, 180, -30, 0.75, T, spill)
    # flujo animado
    if flow:
        col = CLEANW if flow == "out" else DIRTY
        for k in range(6):
            q = (T * 1.4 + k / 6) % 1.0
            if flow == "back":
                q = 1 - q
            px = 330 - 470 * q; py = 60 + 270 * q * q - 120 * math.sin(q * math.pi) * (1 if not gap else 0.6)
            circle(ctx, px, py, 16); fill_ink(ctx, col, 3)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico atornilla un tapón cromado gigante en la encimera, junto al grifo."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    wall_bg(ctx)
    ctx.rectangle(-300, 1050, W + 600, 70); fill_ink(ctx, COUNTER, 6)
    ctx.rectangle(-300, 1120, W + 600, 400); fill_ink(ctx, CAB, 6)
    faucet(ctx, 260, 1050, 1.5)
    q = math.sin(T * 7)
    chrome_cap(ctx, 600, 1060 - 30 * max(0, q), 2.6, T)
    # llave inglesa girando sobre el tapón
    ctx.save(); ctx.translate(600, 760); ctx.rotate(0.5 * q)
    rrect(ctx, -30, -10, 300, 44, 18); fill_ink(ctx, (0.62, 0.64, 0.70), 5)
    circle(ctx, -20, 12, 52); fill_ink(ctx, (0.62, 0.64, 0.70), 5)
    ctx.restore()
    worker(ctx, 920, 600, 0.85, T, col=KID, k=1, mood="feliz", arm=0.9, hat_kind="cap")
    ctx.restore()


# 0.03 "This guy stuck a little chrome cap next to every kitchen faucet on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.60:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con tapón, platos limpios ✓ / sin tapón, agua sucia en los platos ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.60, [(0, 1.06), (dur - 1.60, 1.0)]), W / 2, 950)
        wall_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        kitchen_cut(ctx, 270, 620, 0.68, T, gap=True, flow="out")
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        kitchen_cut(ctx, 810, 620, 0.68, T, gap=False, basin=1.0, dish_dirty=clamp((T - 1.9) / 1.0), flow="back")
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 400, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1200, 1.4, pop(lt, 1.75), ok=True)
        check(ctx, 810, 1200, 1.4, pop(lt, 1.95), ok=False)
    gancho(ctx, ["WHY IS THIS", ("CAP HERE?", WHITE)], T, t_fin=2.9, size=110)


# 4.35 "See, two crews are building kitchens."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.70, 0.45))
    for bx, col, name in ((280, KID, "KID'S CREW"), (800, RIV, "RIVAL CREW")):
        house2(ctx, bx, 1250, 0.95)
        rrect(ctx, bx - 200, 520, 400, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, bx, 562, 40, WHITE, shadow=False)
    worker(ctx, 180, 980, 0.55, T, col=KID, k=1, mood="feliz", hat_kind="helmet")
    worker(ctx, 920, 980, 0.55, T, col=RIV, k=2, mood="feliz", hat_kind="helmet")
    ctx.restore()
    label(ctx, "NEW KITCHENS", W / 2, 300, pop(lt, 5.63 - 4.35), rgb=YELLOW, size=56)


# 6.25 "His boss sees the cap. Kid, that's a useless bump."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    wall_bg(ctx)
    ctx.rectangle(-300, 1100, W + 600, 60); fill_ink(ctx, COUNTER, 6)
    ctx.rectangle(-300, 1160, W + 600, 400); fill_ink(ctx, CAB, 6)
    faucet(ctx, 560, 1100, 1.1)
    chrome_cap(ctx, 820, 1110, 1.6, T)
    worker(ctx, 220, 820, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 7.11 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 220, 620, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THAT'S A USELESS BUMP!", W / 2, 330, pop(lt, 7.60 - 6.25), size=48)


# 9.05 "But the kid keeps installing them."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    wall_bg(ctx)
    ctx.rectangle(-300, 1100, W + 600, 60); fill_ink(ctx, COUNTER, 6)
    ctx.rectangle(-300, 1160, W + 600, 400); fill_ink(ctx, CAB, 6)
    for k in range(3):
        a = pop(lt, 9.4 + 0.4 * k - 9.05)
        if a > 0:
            chrome_cap(ctx, 180 + 260 * k, 1110, 1.2 * a, T)
    worker(ctx, 930, 790, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="cap")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.71 "The other crew runs the dishwasher hose straight into the drain. Clean. Simple. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 900)
    wall_bg(ctx)
    kitchen_cut(ctx, 470, 720, 1.05, T, gap=False)
    worker(ctx, 920, 760, 0.6, T, col=RIV, k=2, mood="feliz", hat_kind="helmet")
    if T > 14.41:
        for k in range(3):
            icon(ctx, "❤️", 720 + k * 130, 560, 90, pop(lt, 14.41 - 10.71 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL KITCHEN", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    if T > 13.55:
        label(ctx, "STRAIGHT TO THE DRAIN" if T < 14.31 else "CLEAN. SIMPLE.", W / 2, 420,
              pop(lt, 13.55 - 10.71), rgb=YELLOW, size=50)


# 15.34 "Then the families move in."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.70, 0.45))
    house2(ctx, W / 2, 1250, 1.3)
    for k in range(3):
        x = 140 + 160 * k + 90 * clamp((T - 15.6) / 0.8)
        worker(ctx, x, 1020 + 40 * (k == 2), 0.45 - 0.1 * (k == 2), T, col=(0.45, 0.70, 0.45), k=4 + k,
               mood="feliz", hat_kind="none")
    ctx.restore()
    label(ctx, "MOVING IN", W / 2, 300, pop(lt, 15.82 - 15.34), rgb=YELLOW, size=56)


# 16.60 "Week one, perfect. Month one, the sink clogs. By month two, dirty sink water gets sucked backward
#        into the dishwasher, right onto the clean plates."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.79 else (1 if T < 19.38 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 900)
    wall_bg(ctx)
    basin = 0.0 if stage == 0 else (clamp((T - 18.57) / 0.6) if stage == 1 else 1.0)
    dd = 0.0 if stage < 2 else clamp((T - 22.29) / 1.2)
    kitchen_cut(ctx, W / 2, 680, 1.1, T, gap=False, basin=basin, dish_dirty=dd,
                flow="back" if stage == 2 and T > 21.21 else ("out" if stage == 0 else None))
    ctx.restore()
    step = ("WEEK 1", "MONTH 1", "MONTH 2")[stage]
    cal(ctx, W / 2, 230, 0.6, "RIVAL KITCHEN", step, col=RED)
    if stage == 0 and T > 17.19:
        label(ctx, "PERFECT", W / 2, 1300, pop(lt, 17.19 - 16.60), rgb=OKG, size=58)
    if stage == 1 and T > 18.83:
        label(ctx, "CLOGGED SINK", W / 2, 1300, pop(lt, 18.83 - 16.60), rgb=RED, size=58)
    if stage == 2 and T > 21.21 and T < 23.60:
        label(ctx, "SUCKED BACKWARD", W / 2, 1300, pop(lt, 21.21 - 16.60), rgb=RED, size=56)
    if stage == 2 and T > 23.60:
        label(ctx, "DIRTY PLATES", W / 2, 1300, pop(lt, 23.60 - 16.60), rgb=RED, size=58)


# 24.28 "His kitchens stay clean."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 900)
    wall_bg(ctx)
    kitchen_cut(ctx, W / 2, 680, 1.1, T, gap=True, basin=1.0, spill=1.0)
    ctx.restore()
    label(ctx, "THE KID'S KITCHEN", W / 2, 300, pop(lt, 0.15), rgb=(0.35, 0.60, 1.0), size=50)
    if T > 24.88:
        label(ctx, "STAYS CLEAN", W / 2, 1300, pop(lt, 24.88 - 24.28), rgb=OKG, size=58)


# 25.52 "You see, a draining sink can pull like a straw."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    # fregadero vaciándose con remolino
    rrect(ctx, 190, 560, 700, 320, 30); fill_ink(ctx, (0.75, 0.78, 0.84), 6)
    lvl = 1 - clamp((T - 26.0) / 2.0) * 0.7
    rrect(ctx, 215, 860 - 270 * lvl, 650, 270 * lvl, 20); fill(ctx, CLEANW, 0.9)
    for k in range(3):
        ctx.arc(540, 860 - 100 * lvl, 40 + 35 * k, T * 4 + k, T * 4 + k + 4); stroke(ctx, WHITE, 6, 0.8)
    ctx.move_to(540, 880); ctx.line_to(540, 1250); stroke(ctx, INKC, 50); ctx.move_to(540, 880); ctx.line_to(540, 1250)
    stroke(ctx, (0.85, 0.85, 0.85), 38)
    for k in range(4):
        q = (T * 1.6 + k / 4) % 1.0
        circle(ctx, 540, 900 + 340 * q, 13); fill(ctx, CLEANW)
    if T > 27.08:
        icon(ctx, "🥤", 880, 1100, 150, pop(lt, 27.08 - 25.52))
    ctx.restore()
    label(ctx, "A DRAINING SINK", W / 2, 300, pop(lt, 26.00 - 25.52), rgb=YELLOW, size=56)
    if T > 27.08:
        label(ctx, "PULLS LIKE A STRAW", W / 2, 420, pop(lt, 27.08 - 25.52), rgb=RED, size=54)


# 28.05 "A straight hose lets that pull reach the dishwasher."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 900)
    bg_dark(ctx, T)
    kitchen_cut(ctx, W / 2, 680, 1.1, T, gap=False, basin=0.6, flow="back")
    ctx.restore()
    label(ctx, "STRAIGHT HOSE", W / 2, 300, pop(lt, 28.18 - 28.05), rgb=RED, size=58)
    if T > 29.64:
        label(ctx, "PULL REACHES IT", W / 2, 1300, pop(lt, 29.64 - 28.05), rgb=RED, size=56)


def gap_zoom(ctx, T, stop=0.0, spill=0.0, air=0.0):
    """Corte del air gap en grande: entra la manguera del lavavajillas, hueco de aire, sale al desagüe."""
    rrect(ctx, 340, 380, 400, 560, 60); fill_ink(ctx, CHROME, 7)
    rrect(ctx, 380, 440, 320, 470, 40); fill(ctx, (0.22, 0.25, 0.30))
    for k in range(3):
        rrect(ctx, 270, 520 + 80 * k, 80, 34, 10); fill(ctx, (0.22, 0.25, 0.30))
    # tubo de entrada (derecha) y salida (abajo)
    ctx.move_to(900, 1300); ctx.line_to(900, 700); ctx.line_to(640, 700); stroke(ctx, HOSE, 60)
    ctx.move_to(460, 920); ctx.line_to(460, 1300); stroke(ctx, HOSE, 60)
    # agua cayendo dentro
    for k in range(5):
        q = (T * 1.5 + k / 5) % 1.0
        circle(ctx, 600 - 120 * q, 720 + 200 * q, 16); fill(ctx, CLEANW)
    if air > 0:
        rrect(ctx, 400, 460, 280, 200, 30); fill(ctx, WHITE, 0.15 * air)
        text(ctx, "AIR", 540, 560, 90 * air, WHITE)
    if stop > 0:
        for k in range(4):
            q = (T * 1.5 + k / 4) % 1.0
            circle(ctx, 460, 1300 - 260 * q * 0.5, 16); fill(ctx, DIRTY)
        ctx.move_to(400, 1000); ctx.line_to(520, 1080); ctx.move_to(520, 1000); ctx.line_to(400, 1080)
        stroke(ctx, RED, 22, stop)
    if spill > 0:
        for k in range(5):
            q = (T * 2 + k / 5) % 1.0
            circle(ctx, 270 - 160 * q, 560 + 260 * q * q, 18 * spill); fill(ctx, CLEANW)


# 30.61 "The cap breaks the hose with a pocket of air, so the pull stops, and the water spills into the sink instead."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 900)
    bg_dark(ctx, T)
    gap_zoom(ctx, T, air=pop(lt, 32.02 - 30.61), stop=pop(lt, 33.41 - 30.61) if T > 33.41 else 0.0,
             spill=pop(lt, 34.39 - 30.61) if T > 34.39 else 0.0)
    ctx.restore()
    label(ctx, "INSIDE THE CAP", W / 2, 250, pop(lt, 0.2), rgb=YELLOW, size=54)
    if T > 33.41 and T < 34.39:
        label(ctx, "PULL STOPS", W / 2, 1300, pop(lt, 33.41 - 30.61), rgb=OKG, size=58)
    if T > 34.39:
        label(ctx, "SPILLS INTO THE SINK", W / 2, 1300, pop(lt, 34.39 - 30.61), rgb=OKG, size=54)


# 35.82 "Like lifting your finger off a straw."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    up = clamp((T - 36.6) / 0.35)
    # vaso
    rrect(ctx, 300, 820, 300, 420, 20); fill_ink(ctx, (0.85, 0.93, 1.0), 6)
    rrect(ctx, 315, 960, 270, 265, 14); fill(ctx, CLEANW, 0.8)
    # pajita levantada con líquido dentro
    sx = 520; top = 520 - 200 * (1 - up) * 0 - 260
    ctx.rectangle(sx - 22, 300 + 0, 44, 760); fill_ink(ctx, (0.95, 0.40, 0.45), 5)
    lv = 1 - up
    ctx.rectangle(sx - 14, 1060 - 520 * lv, 28, 520 * lv); fill(ctx, CLEANW)
    # dedo
    ctx.save(); ctx.translate(sx, 280 - 160 * up)
    rrect(ctx, -50, -120, 100, 140, 45); fill_ink(ctx, (0.96, 0.78, 0.62), 5)
    ctx.restore()
    if up > 0.5:
        for k in range(3):
            q = (T * 2 + k / 3) % 1.0
            circle(ctx, sx, 1080 + 90 * q, 12); fill(ctx, CLEANW)
    ctx.restore()
    label(ctx, "FINGER OFF", W / 2, 1300, pop(lt, 36.53 - 35.82), rgb=YELLOW, size=58)


# 37.36 "In other words, the cap wasn't decoration. It was a wall of air."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    wall_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    ctx.rectangle(-300, 1150, W + 600, 60); fill_ink(ctx, COUNTER, 6)
    ctx.rectangle(-300, 1210, W + 600, 400); fill_ink(ctx, CAB, 6)
    chrome_cap(ctx, W / 2, 1160, 2.6, T)
    ctx.restore()
    if T < 39.77:
        stamp(ctx, "DECORATION?", W / 2, 380, (T - 39.06) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "WALL OF AIR", W / 2, 380, (T - 40.37) / 0.25, col=OKG, size=105)


# 41.19 "That's why there's a chrome cap by your faucet."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    wall_bg(ctx)
    ctx.rectangle(-300, 1150, W + 600, 60); fill_ink(ctx, COUNTER, 6)
    ctx.rectangle(-300, 1210, W + 600, 400); fill_ink(ctx, CAB, 6)
    faucet(ctx, 420, 1150, 1.4)
    chrome_cap(ctx, 760, 1160, 1.7, T)
    if T > 42.16:
        thumb_circle(ctx, 760, 1010, 150, 210)
    ctx.restore()
    label(ctx, "YOUR KITCHEN", W / 2, 300, pop(lt, 42.54 - 41.19), rgb=YELLOW, size=58)


# 43.48 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (4.35, e2), (6.25, e3), (9.05, e4), (10.71, e5), (15.34, e6), (16.60, e7), (24.28, e8),
           (25.52, e9), (28.05, e10), (30.61, e11), (35.82, e12), (37.36, e13), (41.19, e14), (43.48, e15)]

SFX = [(0.3, "tick"), (0.9, "tick"), (1.56, "whoosh"), (1.75, "ding"), (1.95, "thud"),
       (4.31, "whoosh"), (5.63, "pop"), (6.21, "whoosh"), (7.11, "tick"), (7.60, "drum"), (9.01, "whoosh"),
       (9.4, "pop"), (9.8, "pop"), (10.2, "pop"), (10.67, "whoosh"), (13.55, "pop"), (14.41, "pop"),
       (15.30, "whoosh"), (16.56, "whoosh"), (17.19, "ding"), (18.83, "plop"), (21.21, "squish"), (23.60, "thud"),
       (24.24, "whoosh"), (24.88, "ding"), (25.48, "whoosh"), (27.08, "rise"), (28.01, "whoosh"), (29.64, "thud"),
       (30.57, "whoosh"), (32.02, "pop"), (33.41, "ding"), (34.39, "plop"), (35.78, "whoosh"), (36.6, "plop"),
       (37.32, "whoosh"), (39.06, "thud"), (40.37, "thud"), (41.15, "whoosh"), (42.16, "pop"), (43.44, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    wall_bg(ctx, floor_y=1700)
    ctx.rectangle(-300, 1350, W + 600, 70); fill_ink(ctx, COUNTER, 6)
    ctx.rectangle(-300, 1420, W + 600, 400); fill_ink(ctx, CAB, 6)
    faucet(ctx, 330, 1350, 1.9)
    chrome_cap(ctx, 760, 1360, 2.4, 0.3)
    thumb_circle(ctx, 760, 1150, 210, 290)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY IS THIS", ("CAP HERE?", WHITE)], y=260, size=150)
