"""v64 (EN) formato «historia»: por qué el retrovisor del copiloto dice "objects are closer than they appear"
(espejo convexo: mete un trozo de carretera mucho más ancho en el mismo cristal -> se ve el carril de al lado
(menos ángulo muerto), pero todo sale más pequeño y parece más lejos; como el espejo redondo de la esquina de una tienda)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.32, 35.74)   # "You see" -> "...corner of a store."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ASPH = (0.30, 0.30, 0.34)
GRASS = (0.42, 0.68, 0.38)
HOUS = (0.20, 0.22, 0.26)     # carcasa del retrovisor
GLASS = (0.62, 0.80, 0.98)
CARK = (0.25, 0.50, 0.85)
CARR = (0.95, 0.62, 0.18)
TIRE = (0.12, 0.12, 0.14)


def car_side(ctx, x, y, s, col):
    """Coche de lado. (x, y) = suelo bajo el centro."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 230, 18, 0.35)
    ctx.new_path(); ctx.move_to(-250, -40); ctx.line_to(-250, -110); ctx.curve_to(-200, -125, -150, -130, -110, -135)
    ctx.curve_to(-70, -215, 70, -215, 110, -135); ctx.line_to(210, -120); ctx.curve_to(250, -110, 262, -80, 262, -40)
    ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.new_path(); ctx.move_to(-85, -138); ctx.curve_to(-55, -195, 55, -195, 85, -138); ctx.close_path()
    fill_ink(ctx, (0.75, 0.90, 1.0), 4)
    for wx in (-160, 170):
        circle(ctx, wx, -40, 50); fill_ink(ctx, TIRE, 5)
        circle(ctx, wx, -40, 20); fill(ctx, (0.75, 0.75, 0.80))
    ctx.restore()


def car_top(ctx, x, y, s, col, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 10, 110, 190, 0.35)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rrect(ctx, sx * 95 - 18, sy * 110 - 40, 36, 80, 12); fill_ink(ctx, TIRE, 3)
    rrect(ctx, -90, -190, 180, 380, 60); fill_ink(ctx, col, 5)
    rrect(ctx, -70, -110, 140, 70, 18); fill(ctx, (0.65, 0.82, 1.0))
    rrect(ctx, -70, 70, 140, 55, 18); fill(ctx, (0.65, 0.82, 1.0))
    for sx in (-1, 1):   # retrovisores
        rrect(ctx, sx * 110 - 14, -70, 28, 24, 6); fill_ink(ctx, col, 3)
    ctx.restore()


def reflejo(ctx, x, y, w, h, curved, car_s, car_dx=0.0, scroll=0.0):
    """Lo que se ve DENTRO del cristal: cielo, carril de al lado y un coche detrás.
    curved=True: carretera más ancha y todo más pequeño (se ve el coche del otro carril).
    curved=False: carril estrecho, el coche no cabe (ángulo muerto)."""
    ctx.save(); rrect(ctx, x - w / 2, y - h / 2, w, h, 60); ctx.clip()
    ctx.rectangle(x - w / 2, y - h / 2, w, h); fill(ctx, (0.62, 0.82, 1.0))
    hz = y - h * 0.05
    ctx.rectangle(x - w / 2, hz, w, h); fill(ctx, GRASS)
    k = 0.55 if curved else 1.0          # escala de la escena reflejada
    # carretera en perspectiva (punto de fuga a la derecha del cristal)
    vx = x + w * 0.25
    ctx.move_to(vx - 10, hz); ctx.line_to(vx + 10, hz)
    ctx.line_to(x + w * (0.9 if curved else 1.6), y + h / 2); ctx.line_to(x - w * (1.4 if curved else 2.6) * k, y + h / 2); ctx.close_path()
    fill(ctx, ASPH)
    for j in range(6):
        ph = ((j / 6) + scroll) % 1.0
        yy = hz + (h / 2 + h * 0.05) * ph * ph
        ww = 4 + 14 * ph
        ctx.rectangle(vx - (vx - (x - w * 0.15)) * ph - ww / 2, yy, ww, 10 + 40 * ph); fill(ctx, WHITE)
    if car_s > 0:
        car_top_back(ctx, x - w * 0.28 * (1.0 if curved else 1.9) + car_dx, y + h * 0.18, car_s * k)
    ctx.restore()
    # brillo
    ctx.move_to(x - w / 2 + 50, y - h / 2 + 90); ctx.line_to(x - w / 2 + 130, y - h / 2 + 30); stroke(ctx, WHITE, 10, 0.7)


def car_top_back(ctx, x, y, s):
    """Coche visto de frente/detrás pequeño (dentro del reflejo)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -120, -60, 240, 120, 30); fill_ink(ctx, CARR, 5)
    rrect(ctx, -85, -110, 170, 70, 24); fill_ink(ctx, mix(CARR, INKC, 0.15), 5)
    rrect(ctx, -70, -100, 140, 50, 14); fill(ctx, (0.75, 0.90, 1.0))
    for sx in (-1, 1):
        circle(ctx, sx * 80, -10, 18); fill(ctx, (1.0, 0.95, 0.6))
        rrect(ctx, sx * 95 - 22, 50, 44, 40, 8); fill(ctx, TIRE)
    ctx.restore()


def side_mirror(ctx, x, y, s, curved=True, bulge=0.0, car_s=1.0, car_dx=0.0, scroll=0.0, sticker=0.0):
    """Retrovisor exterior visto de frente (desde dentro del coche). bulge = cuánto se abomba el cristal."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 300, 330, 30, 0.3)
    ctx.move_to(250, 60); ctx.line_to(420, 150); ctx.line_to(420, 260); ctx.line_to(250, 180); ctx.close_path(); fill_ink(ctx, HOUS, 5)
    rrect(ctx, -330, -230, 660, 460, 120); fill_ink(ctx, HOUS, 6)
    rrect(ctx, -295, -195, 590, 390, 95); fill(ctx, (0.10, 0.10, 0.12))
    reflejo(ctx, 0, 0, 570, 370, curved, car_s, car_dx, scroll)
    if bulge > 0:   # el cristal se abomba: aro de luz + curvas
        for k in range(3):
            ellipse(ctx, 0, 0, 260 - 60 * k, 160 - 38 * k); stroke(ctx, WHITE, 5, 0.35 * bulge)
    if sticker > 0:
        rrect(ctx, -270, 120, 540, 60, 10); fill(ctx, WHITE, 0.9 * sticker)
        text(ctx, "OBJECTS IN MIRROR ARE CLOSER", 0, 140, 30, INKC, a=sticker, shadow=False)
        text(ctx, "THAN THEY APPEAR", 0, 168, 26, INKC, a=sticker, shadow=False)
    ctx.restore()


def street_bg(ctx, T, P):
    sky(ctx, T, P)
    ground(ctx, 1250, P, col=(0.55, 0.56, 0.60))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico dobla/abomba con las dos manos el cristal de un retrovisor gigante (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    street_bg(ctx, T, P)
    ph = 0.5 + 0.5 * math.sin(T * 5.0)
    side_mirror(ctx, 440, 800, 1.25, curved=True, bulge=0.5 + 0.5 * ph, car_s=0.9, scroll=T * 0.6)
    # el chico empuja el cristal (brazos hasta el borde del espejo)
    worker(ctx, 880, 1000, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8, hat_kind="helmet")
    for dy in (-40, 40):
        ctx.move_to(820, 1080 + dy); ctx.line_to(700 - 25 * ph, 900 + dy); stroke(ctx, INKC, 16)
        circle(ctx, 700 - 25 * ph, 900 + dy, 18); fill_ink(ctx, (0.96, 0.78, 0.62), 3)
    # flechas de "doblar"
    for sx in (-1, 1):
        ctx.move_to(430 + sx * 200, 520 - 20 * ph); ctx.curve_to(430 + sx * 120, 470 - 30 * ph, 430 - sx * 0, 470 - 30 * ph, 430, 480); stroke(ctx, YELLOW, 10)
    ctx.restore()


# 0.03 "This guy bent his car mirror on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: curvo = ves el coche del otro carril ✓ / plano = carril vacío (ángulo muerto) ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        street_bg(ctx, T, P)
        side_mirror(ctx, W / 2, 620, 0.68, curved=True, bulge=0.6, car_s=1.0, scroll=T * 0.6)
        side_mirror(ctx, W / 2, 1110, 0.68, curved=False, car_s=0.0, scroll=T * 0.6)
        ctx.restore()
        check(ctx, 900, 620, 1.3, pop(lt, 1.85), ok=True)
        check(ctx, 900, 1110, 1.3, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DOES YOUR", ("MIRROR LIE?", WHITE)], T, t_fin=2.8, size=96)


def garage(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -520, 440, 520); fill_ink(ctx, (0.92, 0.88, 0.80), 5)
    ctx.move_to(-250, -500); ctx.line_to(0, -660); ctx.line_to(250, -500); ctx.close_path(); fill_ink(ctx, col, 5)
    rrect(ctx, -160, -330, 320, 330, 10); fill_ink(ctx, (0.55, 0.57, 0.62), 4)
    for k in range(5):
        ctx.move_to(-160, -270 + k * 60); ctx.line_to(160, -270 + k * 60); stroke(ctx, mix(INKC, WHITE, 0.4), 3)
    rrect(ctx, -200, -610, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -575, 40, WHITE, shadow=False)
    ctx.restore()


# 2.52 "See, two car companies are racing to build the safest car."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    street_bg(ctx, T, P)
    garage(ctx, 280, 1250, 0.95, KID, "KID'S CARS")
    garage(ctx, 800, 1250, 0.95, RIV, "RIVAL CARS")
    ctx.restore()
    label(ctx, "SAFEST CAR WINS", W / 2, 300, pop(lt, 4.74 - 2.52), rgb=YELLOW, size=56)


# 5.55 "His boss sees the curved glass. Kid, it makes everything look tiny."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    street_bg(ctx, T, P)
    side_mirror(ctx, 650, 900, 0.7, curved=True, bulge=0.8, car_s=1.0, scroll=T * 0.6)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.44 else "normal", look=1)
    if T > 6.44:
        thumb_circle(ctx, 650, 900, 240, 160)
    ctx.restore()
    label(ctx, "BOSS", 190, 660, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT MAKES EVERYTHING TINY!", W / 2, 330, pop(lt, 7.29 - 5.55), size=42)


# 9.29 "But the kid keeps bending."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    street_bg(ctx, T, P)
    n = 1 + int(clamp((T - 9.35) / 0.9) * 2)
    for k in range(n):
        side_mirror(ctx, 200 + k * 270, 900, 0.36, curved=True, bulge=1.0, car_s=1.0, scroll=T * 0.6)
    worker(ctx, 900, 950, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 320, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.73 "The other company puts in a perfect flat mirror. Sharp. True size. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    street_bg(ctx, T, P)
    side_mirror(ctx, W / 2, 880, 0.85, curved=False, car_s=0.0, scroll=T * 0.6)
    worker(ctx, 930, 1010, 0.6, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="cap")
    if T > 14.28:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1230, 100, pop(lt, 14.3 - 10.73 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL: FLAT MIRROR", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    if T > 13.32:
        label(ctx, "SHARP" if T < 13.60 else "SHARP · TRUE SIZE", W / 2, 420, pop(lt, 13.32 - 10.73), rgb=YELLOW, size=48)


def road_top(ctx, scroll):
    """Autopista vista desde arriba: 2 carriles en vertical."""
    ctx.rectangle(-300, -300, W + 600, 2600); fill(ctx, GRASS)
    ctx.rectangle(140, -300, 800, 2600); fill_ink(ctx, ASPH, 5)
    for k in range(-2, 16):
        yy = k * 200 + (scroll % 200)
        ctx.rectangle(530, yy, 20, 110); fill(ctx, WHITE)
    for xx in (160, 906):
        ctx.rectangle(xx, -300, 14, 2600); fill(ctx, WHITE)


# 15.49 "Then the cars hit the highway. Day one, a honk. Week one, a scrape. By month one, flat-mirror cars are crashing into cars they never saw."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 16.80 else (1 if T < 17.81 else (2 if T < 19.00 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    road_top(ctx, T * 500)
    # coche rival (carril derecho) se cambia al izquierdo sin ver al naranja en el ángulo muerto
    shift = (0.0, 0.25, 0.55, 0.95)[stage] if stage < 3 else 0.95
    xr = 740 - 400 * ease(clamp(shift + (T - 16.8) * 0.05 if stage else 0))
    car_top(ctx, 340, 1020, 0.9, CARR)
    car_top(ctx, xr, 880, 0.9, RIV, rot=-0.18 * (stage > 0))
    if stage == 1:
        text(ctx, "HONK!", 340, 700, 60, YELLOW, a=pop(lt, 16.80 - 15.49))
    if stage >= 2:
        for j in range(5):
            ctx.move_to(520 + 12 * j, 820 + 18 * j); ctx.line_to(560 + 12 * j, 800 + 18 * j); stroke(ctx, YELLOW, 6)
    if stage == 3:
        icon(ctx, "💥", 470, 920, 260, pop(lt, 19.6 - 15.49))
    ctx.restore()
    step = ("GO!", "DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "FLAT MIRRORS", step, col=RED)


# 22.62 "His boss checks the kid's cars. Not one crash."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    road_top(ctx, T * 500)
    car_top(ctx, 340, 1000, 0.9, CARR)
    car_top(ctx, 740, 760, 0.9, CARK)
    if T > 23.3:   # el chico ve al naranja en su espejo curvo
        arrow(ctx, 640, 700, 420, 900, pop(lt, 23.3 - 22.62), rgb=OKG, w=14, dashed=True)
    ctx.restore()
    label(ctx, "THE KID'S CARS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "0 CRASHES", W / 2, 430, pop(lt, 24.18 - 22.62), rgb=OKG, size=62)


def fov(ctx, x, y, ang, length, col, a):
    """Cono de visión del espejo (vista desde arriba)."""
    ctx.move_to(x, y)
    ctx.line_to(x + length * math.cos(math.pi / 2 + ang), y + length * math.sin(math.pi / 2 + ang))
    ctx.line_to(x + length * math.cos(math.pi / 2 - ang * 0.25), y + length * math.sin(math.pi / 2 - ang * 0.25))
    ctx.close_path(); fill(ctx, col, 0.35 * a)


# 25.32 "You see, a curved mirror squeezes a much wider piece of the road into the same little glass."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    road_top(ctx, 0)
    ctx.restore()
    w = 0.25 + 0.55 * ease(clamp((T - 26.5) / 1.5))
    fov(ctx, 640, 640, w, 900, YELLOW, pop(lt, 25.87 - 25.32))
    car_top(ctx, 740, 560, 0.85, CARK)
    car_top(ctx, 340, 1150, 0.8, CARR)
    label(ctx, "CURVED = WIDER VIEW", W / 2, 300, pop(lt, 27.44 - 25.32), rgb=YELLOW, size=52)
    if T > 28.3:
        label(ctx, "SAME LITTLE GLASS", W / 2, 1290, pop(lt, 28.98 - 25.32), rgb=WHITE, size=46)


# 29.92 "Now the whole next lane fits, but everything shrinks, so it looks farther away."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 850)
    street_bg(ctx, T, P)
    shr = ease(clamp((T - 31.8) / 1.0))
    side_mirror(ctx, W / 2, 830, 1.0, curved=True, bulge=0.6, car_s=1.25 - 0.55 * shr, scroll=T * 0.4)
    ctx.restore()
    label(ctx, "WHOLE LANE FITS", W / 2, 300, pop(lt, 30.64 - 29.92), rgb=OKG, size=52)
    if T > 31.8:
        label(ctx, "EVERYTHING SHRINKS", W / 2, 1180, pop(lt, 31.8 - 29.92), rgb=YELLOW, size=48)
    if T > 33.1:
        label(ctx, "LOOKS FARTHER", W / 2, 1290, pop(lt, 33.3 - 29.92), rgb=RED, size=48)


# 33.99 "Like the round mirror in the corner of a store."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    ctx.rectangle(-300, -300, W + 600, 2600); fill(ctx, (0.92, 0.90, 0.84))
    ctx.rectangle(-300, 1250, W + 600, 1000); fill_ink(ctx, (0.75, 0.72, 0.68), 5)
    for k in range(3):   # estanterías
        rrect(ctx, 60 + k * 340, 800, 280, 450, 10); fill_ink(ctx, (0.85, 0.62, 0.40), 4)
        for r in range(3):
            for c in range(4):
                rrect(ctx, 80 + k * 340 + c * 65, 830 + r * 140, 50, 90, 8); fill(ctx, (RED, OKG, KID, YELLOW)[(c + r + k) % 4])
    ctx.move_to(W / 2, 260); ctx.line_to(W / 2, 360); stroke(ctx, INKC, 10)
    circle(ctx, W / 2, 540, 190); fill_ink(ctx, HOUS, 6)
    circle(ctx, W / 2, 540, 165); fill(ctx, (0.80, 0.88, 0.95))
    for k in range(3):   # pasillo entero en miniatura
        rrect(ctx, W / 2 - 130 + k * 90, 520, 70, 90, 8); fill(ctx, (0.85, 0.62, 0.40))
    worker(ctx, W / 2 + 40, 560, 0.18, T, col=KID, k=4, mood="normal", hat_kind="none")
    ellipse(ctx, W / 2 - 60, 470, 60, 25); fill(ctx, WHITE, 0.6)
    ctx.restore()
    label(ctx, "SEES THE WHOLE AISLE", W / 2, 840 - 80, pop(lt, 34.49 - 33.99), rgb=YELLOW, size=48)


# 35.74 "In other words, the mirror wasn't lying. It was showing more."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 900)
    street_bg(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    side_mirror(ctx, W / 2, 880, 0.95, curved=True, bulge=0.8 if T > 38.1 else 0.0, car_s=0.9, scroll=T * 0.4)
    ctx.restore()
    if T < 38.0:
        stamp(ctx, "LYING?", W / 2, 330, (T - 37.36) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "SHOWING MORE", W / 2, 330, (T - 38.10) / 0.25, col=OKG, size=96)


# 38.94 "That's why the mirror on your passenger side says objects are closer than they appear."
def e12(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 900)
    street_bg(ctx, T, P)
    side_mirror(ctx, W / 2, 860, 1.0, curved=True, bulge=0.4, car_s=0.9, scroll=T * 0.4,
                sticker=pop(lt, 40.65 - 38.94))
    if T > 41.4:
        thumb_circle(ctx, W / 2, 1015, 300, 70)
    ctx.restore()
    label(ctx, "PASSENGER SIDE", W / 2, 300, pop(lt, 39.97 - 38.94), rgb=YELLOW, size=56)


# 42.64 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (2.52, e2), (5.55, e3), (9.29, e4), (10.73, e5), (15.49, e6), (22.62, e7), (25.32, e8),
           (29.92, e9), (33.99, e10), (35.74, e11), (38.94, e12), (42.64, e13)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (2.5, "whoosh"),
       (4.74, "pop"), (6.44, "tick"), (7.29, "drum"), (9.6, "squish"), (10.7, "whoosh"), (13.32, "pop"), (14.3, "pop"),
       (15.45, "whoosh"), (16.80, "pop"), (17.81, "crack"), (19.6, "thud"), (22.6, "whoosh"), (24.18, "ding"),
       (25.3, "whoosh"), (26.5, "rise"), (29.9, "whoosh"), (31.8, "pop"), (33.95, "whoosh"), (35.7, "thud"),
       (37.36, "thud"), (38.10, "thud"), (38.9, "whoosh"), (41.4, "pop"), (42.6, "whoosh")]


def MINIATURA(ctx):
    P = pal(10.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    street_bg(ctx, 10.0, P)
    side_mirror(ctx, W / 2, 1050, 1.35, curved=True, bulge=0.6, car_s=1.0, sticker=1.0)
    thumb_circle(ctx, W / 2, 1255, 400, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["IS YOUR MIRROR", ("LYING?", WHITE)], y=260, size=150)
