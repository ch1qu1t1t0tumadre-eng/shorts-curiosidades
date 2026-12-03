"""v48 (EN) formato «historia»: por qué la tapa del café para llevar tiene un agujerito
(cuando el líquido sale tiene que entrar aire; con un solo agujero se pelean por la misma salida y el café sale a borbotones;
el respiradero deja entrar el aire y el café sale suave, como la lata de zumo con dos agujeros)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.01, 34.5)   # "You see" -> "it pours."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
CUPC = (0.97, 0.95, 0.90)
SLEEVE = (0.70, 0.50, 0.32)
LIDC = (0.22, 0.20, 0.24)
COFFEE = (0.45, 0.26, 0.12)
AIRC = (0.55, 0.85, 1.0)


def cup(ctx, x, y, s, rot=0.0, vent=True, T=0.0, poke=None):
    """Vaso de café para llevar. (x, y) = centro del vaso. vent: agujerito de aire en la tapa."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-120, -180); ctx.line_to(120, -180); ctx.line_to(90, 220); ctx.line_to(-90, 220); ctx.close_path(); fill_ink(ctx, CUPC, 5)
    ctx.move_to(-112, -60); ctx.line_to(112, -60); ctx.line_to(100, 80); ctx.line_to(-100, 80); ctx.close_path(); fill_ink(ctx, SLEEVE, 4)
    rrect(ctx, -140, -215, 280, 45, 16); fill_ink(ctx, LIDC, 5)
    rrect(ctx, -110, -250, 220, 45, 18); fill_ink(ctx, LIDC, 5)
    rrect(ctx, 30, -246, 60, 14, 7); fill(ctx, (0.05, 0.05, 0.06))         # boquilla
    if vent:
        circle(ctx, -60, -238, 7); fill(ctx, (0.05, 0.05, 0.06))
    ctx.restore()


def pin(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -220); stroke(ctx, INKC, 12); ctx.move_to(0, 0); ctx.line_to(0, -220); stroke(ctx, (0.80, 0.82, 0.88), 7)
    circle(ctx, 0, -240, 34); fill_ink(ctx, RED, 4)
    ctx.restore()


def cafe(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.93, 0.88, 0.80), 5)
    for k in range(6):
        ctx.move_to(-240 + k * 80, -420); ctx.line_to(-200 + k * 80, -330); ctx.line_to(-160 + k * 80, -420); ctx.close_path()
        fill_ink(ctx, col if k % 2 == 0 else WHITE, 3)
    rrect(ctx, -180, -310, 220, 200, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 40, WHITE, shadow=False)
    ctx.restore()


def drinker(ctx, x, y, s, T, shirt=WHITE, stain=0.0, mood="normal", sip=0.0, k=0):
    """Cliente con camisa blanca bebiendo (sip 0..1 = vaso hacia la boca)."""
    worker(ctx, x, y, s, T, col=shirt, k=k, mood=mood, hat_kind="none")
    if stain > 0:
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        for j in range(5):
            circle(ctx, -20 + 30 * math.sin(j * 2.1), 90 + 22 * j * stain, 26 * stain); fill(ctx, COFFEE, 0.9)
        ctx.restore()
    cup(ctx, x + s * (110 - 40 * sip), y + s * (120 - 90 * sip), 0.35 * s, rot=-1.1 * sip)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pincha un agujerito en una tapa gigante con un alfiler (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.62, 0.60, 0.62))
    cup(ctx, 470, 1000, 1.45, vent=True, T=T)
    ph = 1 - abs((T * 1.6) % 2 - 1)    # onda triangular (continua en el bucle)
    pin(ctx, 385, 655 - 110 * ph, 1.0, rot=0.0)
    worker(ctx, 860, 800, 0.9, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6)
    ctx.move_to(775, 935); ctx.line_to(420, 470 - 110 * ph); stroke(ctx, INKC, 10)
    ctx.restore()


# 0.03 "This guy poked a second hole in his coffee lid on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con respiradero sale suave ✓ / sin él, a borbotones ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        ground(ctx, 1350, P, col=(0.62, 0.60, 0.62)); ctx.restore()
        cup(ctx, 260, 820, 0.85, rot=1.9, vent=True)
        ctx.rectangle(400, 900, 26, 450); fill(ctx, COFFEE)
        cup(ctx, 760, 820, 0.85, rot=1.9, vent=False)
        for j in range(8):
            ph = (T * 2.5 + j / 8) % 1.0
            circle(ctx, 905 + 60 * math.sin(j * 2.7) * ph, 900 + 450 * ph, 18 + 10 * math.sin(j)); fill(ctx, COFFEE, 0.9)
        check(ctx, 260, 520, 0.8, pop(lt, 1.85), ok=True)
        check(ctx, 760, 520, 0.8, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DOES YOUR COFFEE", ("LID HAVE A TINY HOLE?", WHITE)], T, t_fin=3.0, size=88)


# 3.28 "See, two cafés are fighting for the same street corner."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    cafe(ctx, 280, 1200, 0.95, KID, "KID'S CAFÉ")
    cafe(ctx, 800, 1200, 0.95, RIV, "RIVAL CAFÉ")
    ctx.restore()
    label(ctx, "SAME CORNER", W / 2, 300, pop(lt, 5.02 - 3.28), rgb=YELLOW, size=56)


# 6.00 "His boss sees the tiny hole. Kid, it's going to leak."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.60, 0.62))
    cup(ctx, 640, 1000, 1.2, vent=True)
    worker(ctx, 860, 640, 0.6, T, col=KID, k=1, mood="feliz", hat=YELLOW)
    worker(ctx, 180, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.9 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 180, 580, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 6.9:
        thumb_circle(ctx, 640 - 72 * 1.2, 1000 - 238 * 1.2, 70, 60)
    bubble(ctx, "KID, IT'S GOING TO LEAK!", W / 2, 330, pop(lt, 7.67 - 6.00), size=46)


# 9.07 "But the kid keeps poking."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.60, 0.62))
    n = 1 + int(clamp((T - 9.1) / 1.2) * 4)
    for k in range(n):
        cup(ctx, 160 + k * 190, 1100, 0.6, vent=True)
    worker(ctx, 940, 830, 0.75, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.50 "The other café makes a perfect lid with one clean hole. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.60, 0.62))
    cup(ctx, W / 2, 950, 1.3, vent=False)
    worker(ctx, 930, 620, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz")
    if T > 13.55:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1220, 100, pop(lt, 13.6 - 10.50 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CAFÉ", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "ONE CLEAN HOLE", W / 2, 470, pop(lt, 12.66 - 10.50), rgb=YELLOW, size=50)


# 14.59 "Then the morning rush begins. Sip one, a little glug. Sip ten, a splash on a white shirt.
#        By noon, the whole street is covered in coffee."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 16.28 else (1 if T < 17.65 else (2 if T < 19.87 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.60, 0.62))
    if stage == 3:
        for j in range(7):   # charcos de café por toda la calle
            ellipse(ctx, 100 + j * 150, 1360 + 40 * (j % 2), 90 + 20 * (j % 3), 26); fill(ctx, COFFEE, 0.85)
        for k in range(3):
            drinker(ctx, 220 + k * 320, 900, 0.75, T, stain=1.0, mood="triste", sip=0.6, k=k)
    else:
        drinker(ctx, W / 2, 850, 1.1, T, stain=(0, 0, 1.0)[stage] * ease(clamp((T - 18.7) / 0.4)),
                mood=("normal", "normal", "shock")[stage], sip=0.8 if stage else 0.2)
        if stage >= 1:
            text(ctx, "GLUG!", 820, 620, 70, COFFEE)
    ctx.restore()
    step = ("RUSH", "SIP 1", "SIP 10", "NOON")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S LIDS", step, col=RED)


# 22.57 "His boss checks the kid's café. Smooth sips. Clean shirts."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.62, 0.60, 0.62))
    for k in range(2):
        drinker(ctx, 520 + k * 330, 900, 0.85, T, mood="feliz", sip=0.5 + 0.3 * math.sin(T * 2 + k), k=k + 4)
    worker(ctx, 150, 900, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S CAFÉ", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "SMOOTH", 600, 520, pop(lt, 24.39 - 22.57), rgb=OKG, size=48)
    label(ctx, "CLEAN", 850, 1300, pop(lt, 25.14 - 22.57), rgb=OKG, size=48)


# 26.01 "You see, when coffee leaves the cup, air has to get in. With one hole, they fight for the same door."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    one = T > 28.72
    cup(ctx, 500, 850, 1.3, rot=1.75, vent=not one)
    # chorro de café hacia fuera
    ctx.rectangle(820, 870, 26, 500); fill(ctx, COFFEE, 0.9)
    arrow(ctx, 830, 900, 830, 1250, pop(lt, 26.92 - 26.01), rgb=COFFEE, w=12)
    label(ctx, "COFFEE OUT", 830, 1300, pop(lt, 26.54 - 26.01), rgb=COFFEE, size=40)
    a = pop(lt, 27.68 - 26.01)
    if not one:   # aire entrando por el agujerito
        for k in range(4):
            ph = (T * 1.2 + k / 4) % 1.0
            circle(ctx, 980 - 160 * ph, 600 + 140 * ph, 14); fill(ctx, AIRC, a)
        arrow(ctx, 1000, 560, 850, 700, a, rgb=AIRC, w=12)
        label(ctx, "AIR IN", 880, 470, a, rgb=AIRC, size=44)
    else:         # con un solo agujero: aire y café chocan en la misma salida
        for k in range(5):
            ph = (T * 3 + k / 5) % 1.0
            circle(ctx, 840 + 30 * math.sin(T * 9 + k), 900 - 60 * ph, 18); fill(ctx, AIRC, 0.9)
        arrow(ctx, 1000, 760, 860, 880, 1.0, rgb=AIRC, w=12)
        label(ctx, "SAME DOOR", W / 2, 300, pop(lt, 30.26 - 26.01), rgb=RED, size=56)
        check(ctx, 960, 1040, 0.8, pop(lt, 29.73 - 26.01), ok=False)
    label(ctx, "AIR HAS TO GET IN", W / 2, 1700 - 1500 + 30, a * (0 if one else 1), rgb=AIRC, size=44)


# 30.81 "Like a juice can with one hole. It glugs. Poke two, and it pours."
def juice(ctx, x, y, s, rot, holes, T):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -110, -180, 220, 360, 24); fill_ink(ctx, (1.0, 0.62, 0.15), 5)
    ctx.rectangle(-110, -60, 220, 110); fill(ctx, WHITE, 0.85)
    text(ctx, "JUICE", 0, -5, 46, (1.0, 0.55, 0.1), shadow=False)
    ellipse(ctx, 0, -180, 110, 22); fill_ink(ctx, (0.80, 0.82, 0.88), 4)
    circle(ctx, 60, -182, 12); fill(ctx, INKC)
    if holes == 2:
        circle(ctx, -60, -182, 12); fill(ctx, INKC)
    ctx.restore()


def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    two = T > 32.99
    juice(ctx, 420, 700, 1.0, 1.9, 2 if two else 1, T)
    if two:
        ctx.rectangle(560, 770, 24, 560); fill(ctx, (1.0, 0.62, 0.15), 0.95)
        check(ctx, 880, 700, 0.9, pop(lt, 34.02 - 30.81), ok=True)
        label(ctx, "2 HOLES: POURS", W / 2, 300, pop(lt, 33.29 - 30.81), rgb=OKG, size=54)
    else:
        for j in range(7):
            ph = (T * 2.2 + j / 7) % 1.0
            circle(ctx, 570 + 50 * math.sin(j * 2.3) * ph, 780 + 500 * ph, 22 + 8 * math.sin(j)); fill(ctx, (1.0, 0.62, 0.15), 0.95)
        if T > 32.25:
            text(ctx, "GLUG! GLUG!", 760, 560, 64, (1.0, 0.62, 0.15))
        label(ctx, "1 HOLE: GLUGS", W / 2, 300, pop(lt, 31.79 - 30.81), rgb=RED, size=54)
    ctx.rectangle(330, 1300, 420, 40); fill_ink(ctx, (0.80, 0.82, 0.88), 4)


# 34.57 "In other words, the tiny hole wasn't for coffee. It was for air."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    cup(ctx, W / 2, 1250, 2.4, vent=True)
    ctx.restore()
    if T > 37.3:
        for k in range(4):
            ph = (T * 1.2 + k / 4) % 1.0
            circle(ctx, W / 2 - 60 * 2.4 * 1.06, 600 + 80 * ph, 16 * (1 - ph) + 4); fill(ctx, AIRC, 0.9)
    stamp(ctx, "FOR AIR", W / 2, 320, (T - 37.71) / 0.25, col=OKG, size=120)


# 38.17 "That's why your coffee lid has a tiny hole."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.62, 0.60, 0.62))
    cup(ctx, W / 2, 1000, 1.6, vent=True)
    ctx.restore()
    label(ctx, "YOUR COFFEE LID", W / 2, 300, pop(lt, 38.62 - 38.17), rgb=YELLOW, size=54)
    if T > 39.72:
        cx, cy = W / 2 - 60 * 1.6 * 1.06, 1000 - 238 * 1.6 * 1.06 + 40
        arrow(ctx, cx - 250, cy - 250, cx - 30, cy - 30, clamp((T - 39.72) / 0.25), rgb=YELLOW, w=14)


# 40.19 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.28, e2), (6.00, e3), (9.07, e4), (10.50, e5), (14.59, e6), (22.57, e7), (26.01, e8),
           (30.81, e9), (34.57, e10), (38.17, e11), (40.19, e12)]

SFX = [(0.3, "pop"), (1.0, "pop"), (1.7, "thud"), (1.85, "ding"), (2.05, "squish"), (3.25, "whoosh"), (6.9, "tick"),
       (7.67, "drum"), (9.4, "pop"), (9.8, "pop"), (10.45, "whoosh"), (12.66, "ding"), (13.6, "pop"), (14.55, "whoosh"),
       (17.27, "squish"), (18.72, "squish"), (20.3, "thud"), (22.5, "whoosh"), (24.4, "ding"), (25.14, "ding"), (25.95, "whoosh"),
       (27.68, "rise"), (29.73, "thud"), (30.78, "whoosh"), (32.48, "squish"), (33.0, "pop"), (34.02, "ding"), (34.5, "thud"),
       (37.71, "thud"), (38.1, "whoosh"), (39.72, "pop"), (40.15, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ground(ctx, 1500, P, col=(0.62, 0.60, 0.62))
    cup(ctx, W / 2, 1150, 2.0, vent=True)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHAT IS THIS", ("TINY HOLE?", WHITE)], y=260, size=165)
    thumb_circle(ctx, W / 2 - 120, 1150 - 476, 110, 90)
