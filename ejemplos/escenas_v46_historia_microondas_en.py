"""v46 (EN) formato «historia»: por qué la puerta del microondas tiene una rejilla de puntos
(los agujeros, de ~1-2 mm, son mucho más pequeños que la onda del microondas, ~12 cm: la onda rebota dentro;
la luz visible, de menos de una milésima de mm, pasa y deja ver la comida)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.58, 34.95)   # "You see" -> "not the rain."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
MWC = (0.90, 0.90, 0.93)
MWD = (0.55, 0.57, 0.66)
WAVEC = (1.0, 0.55, 0.20)
KITCHEN = (0.96, 0.88, 0.74)


def kitchen_bg(ctx, T, P):
    x = luz(T)
    top = mix((0.98, 0.90, 0.76), (0.14, 0.18, 0.40), x)
    bot = mix((0.92, 0.80, 0.64), (0.10, 0.12, 0.30), x)
    ctx.set_source(vgrad(ctx, 0, -600, 0, H + 600, [(0, top), (1, bot)])); ctx.paint()
    for k in range(-2, 14):   # azulejos
        ctx.move_to(k * 120, -600); ctx.line_to(k * 120, 1250); stroke(ctx, WHITE, 3, 0.25)
    for k in range(-5, 12):
        ctx.move_to(-800, k * 120); ctx.line_to(W + 800, k * 120); stroke(ctx, WHITE, 3, 0.25)
    ctx.rectangle(-800, 1250, W + 1600, 1600); fill_ink(ctx, mix((0.62, 0.42, 0.26), (0.20, 0.20, 0.36), x), 5)


def popcorn_bag(ctx, x, y, s, popped=0.0, T=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 60); ctx.line_to(70, 60); ctx.line_to(90 + 30 * popped, -60 - 40 * popped); ctx.line_to(-90 - 30 * popped, -60 - 40 * popped)
    ctx.close_path(); fill_ink(ctx, (0.95, 0.30, 0.25), 4)
    text(ctx, "POP", 0, 0, 40, WHITE, shadow=False)
    rng = np.random.default_rng(3)
    for k in range(int(14 * popped)):
        px, py = rng.uniform(-110, 110), rng.uniform(-170, -80)
        circle(ctx, px, py + 4 * math.sin(T * 6 + k), 20); fill_ink(ctx, (1.0, 0.97, 0.85), 3)
    ctx.restore()


def microwave(ctx, x, y, s, mesh=True, popped=0.0, leak=0.0, T=0.0, glow=0.0, net_p=1.0):
    """Microondas de frente. mesh: rejilla de puntos en la ventana (net_p 0..1 = cuánta rejilla puesta)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -200, 660, 400, 30); fill_ink(ctx, MWC, 6)
    rrect(ctx, -300, -170, 440, 340, 20); fill_ink(ctx, (0.22, 0.20, 0.26), 5)
    ctx.save(); rrect(ctx, -300, -170, 440, 340, 20); ctx.clip()
    spotlight(ctx, -80, 40, 220, 0.5 * glow + 0.25, (1.0, 0.85, 0.5))
    popcorn_bag(ctx, -80, 80, 0.9, popped, T)
    if mesh and net_p > 0:
        xmax = -300 + 440 * net_p
        for i in range(0, 23):
            for j in range(0, 18):
                px, py = -290 + i * 20, -160 + j * 20
                if px < xmax:
                    circle(ctx, px, py, 5.5); fill(ctx, (0.08, 0.08, 0.10), 0.85)
    elif not mesh:
        ctx.move_to(-260, -170); ctx.line_to(-200, -170); ctx.line_to(-320, 170); ctx.line_to(-380, 170); ctx.close_path(); fill(ctx, WHITE, 0.18)
    ctx.restore()
    rrect(ctx, 165, -170, 140, 340, 14); fill_ink(ctx, MWD, 4)
    for r in range(3):
        for c in range(2):
            rrect(ctx, 185 + c * 55, -130 + r * 55, 45, 40, 8); fill_ink(ctx, MWC, 2)
    rrect(ctx, 190, 70, 90, 70, 12); fill_ink(ctx, OKG, 3)
    if leak > 0:
        for k in range(4):
            r = 300 + ((T * 160 + k * 90) % 360)
            ctx.new_path(); ctx.arc(-80, 0, r, -0.9, 0.9); stroke(ctx, WAVEC, 9, leak * (1 - (r - 300) / 360))
            ctx.new_path(); ctx.arc(-80, 0, r, math.pi - 0.9, math.pi + 0.9); stroke(ctx, WAVEC, 9, leak * (1 - (r - 300) / 360))
    ctx.restore()


def radio(ctx, x, y, s, crazy=0.0, T=0.0):
    ctx.save(); ctx.translate(x + crazy * 8 * math.sin(T * 50), y); ctx.scale(s, s)
    ctx.move_to(-80, -110); ctx.line_to(60, -230); stroke(ctx, INKC, 8)
    rrect(ctx, -150, -110, 300, 200, 26); fill_ink(ctx, (0.40, 0.70, 0.62), 5)
    circle(ctx, -60, 0, 60); fill_ink(ctx, (0.25, 0.30, 0.34), 4)
    rrect(ctx, 30, -60, 90, 40, 8); fill_ink(ctx, (0.95, 0.90, 0.60), 3)
    if crazy > 0:
        for k in range(3):
            pts = zig(170, -60 + k * 50, 330, -90 + k * 60, 6, 22, int(T * 12) + k)
            crack_path(ctx, pts, 7, col=RED, a=crazy)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico estira una red metálica sobre la ventana del microondas (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    p = 0.35 + 0.6 * (1 - abs((T * 0.6) % 2 - 1))   # onda triangular: continua al cerrar el bucle
    microwave(ctx, 560, 1000, 1.25, mesh=True, net_p=p, T=T)
    # rollo de red que el chico va desenrollando
    nx = 560 + 1.25 * (-300 + 440 * p)
    ctx.move_to(nx, 1000 - 1.25 * 175); ctx.line_to(nx, 1000 + 1.25 * 175); stroke(ctx, (0.55, 0.57, 0.66), 18)
    worker(ctx, 900, 560, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=-0.3)
    ctx.move_to(nx, 1000 - 1.25 * 175); ctx.line_to(845, 640); stroke(ctx, (0.55, 0.57, 0.66), 8)
    ctx.restore()


# 0.03 "This guy covered his microwave window with a metal net on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.15, 1.05)
    else:   # corte: con rejilla = palomitas ✓ / cristal = ondas fuera ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.06), (dur - 1.7, 1.0)]), W / 2, 900); kitchen_bg(ctx, T, P); ctx.restore()
        microwave(ctx, W / 2, 680, 0.95, mesh=True, popped=1.0, T=T)
        microwave(ctx, W / 2, 1140, 0.95, mesh=False, popped=0.0, leak=1.0, T=T)
        check(ctx, 960, 560, 0.75, pop(lt, 1.85), ok=True)
        check(ctx, 960, 1020, 0.75, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DOES YOUR", ("MICROWAVE HAVE DOTS?", WHITE)], T, t_fin=3.0, size=92)


# 3.41 "See, two companies are building the first microwave oven."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    microwave(ctx, 290, 900, 0.62, mesh=False, T=T)
    microwave(ctx, 800, 900, 0.62, mesh=False, T=T)
    worker(ctx, 290, 1030, 0.55, T, col=KID, k=1, hat=YELLOW)
    worker(ctx, 800, 1030, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95))
    ctx.restore()
    label(ctx, "THE KID'S COMPANY", 290, 650, pop(lt, 0.3), rgb=(0.35, 0.60, 1.0), size=36)
    label(ctx, "RIVAL COMPANY", 800, 650, pop(lt, 0.55), rgb=RED, size=36)
    label(ctx, "FIRST MICROWAVE", W / 2, 300, pop(lt, 5.15 - 3.41), rgb=YELLOW, size=56)


# 5.99 "His boss sees the dotted screen. Kid, nobody can see the food."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    microwave(ctx, 640, 1050, 1.0, mesh=True, T=T)
    worker(ctx, 180, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.6 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 180, 580, pop(lt, 0.3), rgb=GOLD, size=42)
    label(ctx, "DOTS?!", 600, 780, pop(lt, 6.83 - 5.99), rgb=RED, size=56)
    bubble(ctx, "KID, NOBODY CAN SEE THE FOOD!", W / 2, 330, pop(lt, 7.64 - 5.99), size=42)


# 9.29 "But the kid keeps the net."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.2), (dur, 1.1)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    microwave(ctx, 600, 1050, 1.0, mesh=True, T=T)
    worker(ctx, 880, 760, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", 880, 420, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    check(ctx, 300, 560, 0.8, pop(lt, 0.5), ok=True)


# 10.59 "The other company uses perfectly clear glass. Like a TV. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    microwave(ctx, W / 2, 900, 1.05, mesh=False, T=T, glow=0.6)
    worker(ctx, 930, 660, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz")
    if T > 13.9:
        for k in range(3):
            gent(ctx, 250 + k * 250, 1250, 0.42, col=(0.20, 0.20, 0.30), hat=(k == 1))
            icon(ctx, "❤️", 290 + k * 250, 1140, 90, pop(lt, 13.95 - 10.59 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECTLY CLEAR", W / 2, 560, pop(lt, 12.22 - 10.59), rgb=YELLOW, size=52)
    icon(ctx, "📺", 860, 1150, 150, pop(lt, 13.2 - 10.59))


# 14.81 "Then they press start. Second one, a buzz. Second ten, the radio across the room goes crazy.
#        By second thirty, the popcorn is still cold, because the waves are leaking out."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    on = T > 15.76
    leak = 0.0 if T < 16.6 else (0.6 if T < 22.9 else 1.0)
    microwave(ctx, 420, 1000, 0.85, mesh=False, T=T, leak=leak, glow=0.5 if on else 0.0)
    radio(ctx, 900, 1150, 0.8, crazy=1.0 if T > 18.3 else 0.0, T=T)
    ctx.restore()
    sec = 0 if T < 16.17 else (1 if T < 17.37 else (10 if T < 20.08 else 30))
    digital_clock(ctx, f"0:{sec:02d}", W / 2, 330, 1.0, 1.0)
    label(ctx, "RIVAL'S OVEN", 420, 600, 1.0, rgb=RED, size=40)
    if T > 21.8:
        icon(ctx, "🥶", 300, 1250, 120, pop(lt, 21.86 - 14.81))
        label(ctx, "WAVES LEAKING", W / 2, 1300, pop(lt, 22.98 - 14.81), rgb=WAVEC, size=48)


# 23.87 "His boss checks the kid's oven. Popcorn everywhere."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    pp = ease(clamp((T - 25.3) / 0.5))
    microwave(ctx, 620, 1000, 1.0, mesh=True, popped=pp, T=T, glow=0.5)
    worker(ctx, 170, 880, 0.9, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 25.4 else "normal", look=1)
    rng = np.random.default_rng(9)
    for k in range(int(26 * pp)):
        circle(ctx, rng.uniform(80, 1000), rng.uniform(400, 1250) + 6 * math.sin(T * 5 + k), 22); fill_ink(ctx, (1.0, 0.97, 0.85), 3)
    ctx.restore()
    label(ctx, "THE KID'S OVEN", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    check(ctx, 900, 560, 0.9, pop(lt, 25.6 - 23.87), ok=True)


# 26.58 "You see, microwaves are bigger than the holes, so they bounce back inside.
#        But light is tiny, so it slips right through."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    ctx.restore()
    # rejilla vertical en el centro
    ctx.rectangle(560, 450, 34, 900); fill_ink(ctx, (0.45, 0.47, 0.56), 4)
    for j in range(18):
        rrect(ctx, 566, 470 + j * 48, 22, 18, 6); fill(ctx, (0.10, 0.10, 0.14))
    # onda grande (microondas): llega, rebota
    ph = (lt * 0.9) % 1.0
    amp = 120
    ctx.new_path()
    for i in range(80):
        u = i / 79
        xx = 60 + 480 * u
        yy = 720 + amp * math.sin(u * 2 * math.pi * 1.0 - T * 6)
        (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
    stroke(ctx, WAVEC, 14)
    arrow(ctx, 480, 920, 200, 920, pop(lt, 29.13 - 26.58), rgb=WAVEC, w=12)
    label(ctx, "MICROWAVE", 300, 520, pop(lt, 26.98 - 26.58), rgb=WAVEC, size=44)
    check(ctx, 820, 720, 0.8, pop(lt, 28.39 - 26.58), ok=False)
    cota(ctx, 90, 1000, 500, 1000, pop(lt, 27.76 - 26.58), "4.8 IN", rgb=YELLOW, size=36, dy=50)
    if T > 30.09:
        a = pop(lt, 30.24 - 26.58)
        for r in range(3):   # luz: ondas diminutas que atraviesan
            yb = 1150 + r * 50
            ctx.new_path()
            off = (T * 300) % 1200
            for i in range(120):
                xx = -100 + i * 10 + off * 0.0
                yy = yb + 8 * math.sin(i * 1.3 - T * 20)
                (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
            stroke(ctx, YELLOW, 5, a)
        label(ctx, "LIGHT", 300, 1300, a, rgb=YELLOW, size=44)
        icon(ctx, "👀", 900, 1170, 140, pop(lt, 31.58 - 26.58))


# 32.49 "Like a fence that stops a soccer ball but not the rain."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False); ground(ctx, 1250, P)
    rain(ctx, T, a=pop(lt, 34.9 - 32.49), n=90)
    for k in range(8):   # valla
        ctx.move_to(560, 550 + k * 90); ctx.line_to(560, 1250); stroke(ctx, (0.55, 0.57, 0.66), 6)
    for i in range(7):
        for j in range(9):
            ctx.rectangle(480 + i * 26, 550 + j * 78, 26, 78); stroke(ctx, (0.62, 0.64, 0.72), 4)
    # balón que rebota en la valla
    p = (lt * 0.8) % 1.0
    bx = 120 + 330 * (1 - abs(1 - 2 * p))
    icon(ctx, "⚽", bx, 1000 - 120 * math.sin(p * math.pi), 150, 1.0)
    ctx.restore()
    label(ctx, "BALL: BLOCKED", 300, 300, pop(lt, 33.55 - 32.49), rgb=RED, size=44)
    label(ctx, "RAIN: GETS THROUGH", 700, 420, pop(lt, 34.92 - 32.49), rgb=OKG, size=40)


# 35.00 "In other words, the net wasn't blocking the view. It was a cage."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    kitchen_bg(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    microwave(ctx, W / 2, 950, 1.2, mesh=True, popped=1.0, T=T, glow=0.6)
    if T > 37.6:   # barrotes de jaula
        a = clamp((T - 37.6) / 0.3)
        for k in range(9):
            ctx.move_to(170 + k * 92, 650); ctx.line_to(170 + k * 92, 1250); stroke(ctx, INKC, 14, a)
    ctx.restore()
    stamp(ctx, "CAGE", W / 2, 320, (T - 37.73) / 0.25, col=OKG, size=130)


# 38.30 "That's why your microwave door has tiny dots."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.15)]), W / 2, 950)
    kitchen_bg(ctx, T, P)
    microwave(ctx, W / 2, 950, 1.35, mesh=True, popped=0.6, T=T, glow=0.4)
    ctx.restore()
    label(ctx, "YOUR MICROWAVE", W / 2, 300, pop(lt, 38.59 - 38.30), rgb=YELLOW, size=54)
    thumb_circle(ctx, W / 2 - 110, 950, 330, 260) if T > 39.57 else None


# 40.78 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.05, 1.15, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.41, e2), (5.99, e3), (9.29, e4), (10.59, e5), (14.81, e6), (23.87, e7), (26.58, e8),
           (32.49, e9), (35.00, e10), (38.30, e11), (40.78, e12)]

SFX = [(0.1, "tick"), (1.7, "thud"), (1.85, "ding"), (2.05, "pop"), (3.4, "whoosh"), (6.83, "drum"), (7.64, "thud"),
       (9.3, "ding"), (10.55, "whoosh"), (12.3, "ding"), (13.95, "pop"), (14.8, "whoosh"), (15.76, "bell"), (16.81, "squish"),
       (18.3, "crack"), (21.86, "thud"), (23.85, "whoosh"), (25.4, "pop"), (25.6, "ding"), (26.55, "whoosh"), (29.13, "thud"),
       (30.24, "rise"), (32.45, "whoosh"), (33.6, "thud"), (34.95, "thud"), (37.73, "thud"), (38.25, "whoosh"), (39.6, "pop"),
       (40.75, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen_bg(ctx, T, P)
    microwave(ctx, W / 2, 1050, 1.4, mesh=True, popped=0.5, T=T, glow=0.5)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("TINY DOTS?", WHITE)], y=260, size=170)
    thumb_circle(ctx, W / 2 - 110, 1050, 330, 260)
