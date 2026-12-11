"""v77 (EN) formato «historia»: por qué los botones de los pasos de peatones hacen «tic, tic, tic».
Son señales accesibles (APS): el tic lento (más o menos uno por segundo) es un tono localizador para que una persona
ciega o con poca visión encuentre el botón; cuando se pone verde cambia a un tic rápido (o una voz) que indica que ya
se puede cruzar. El botón tiene además una flecha en relieve que señala hacia dónde cruzar.
Fuentes: NYC DOT «Accessible Pedestrian Signals», KQED «Why do some crosswalks make a machine gun sound»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.14, 37.16)   # "You see" -> "...for your ears."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
BOXC = (0.98, 0.80, 0.15)
MAN = (0.45, 0.60, 0.50)


def street_bg(ctx, T, floor_y=1250):
    P = pal(T)
    sky(ctx, T, P)
    for k, c in enumerate(((0.92, 0.62, 0.48), (0.62, 0.72, 0.90), (0.95, 0.82, 0.50))):
        house2(ctx, 180 + k * 360, floor_y - 80, 1.0, col=c)
    ctx.rectangle(-300, floor_y - 80, W + 600, 80); fill_ink(ctx, (0.80, 0.78, 0.76), 4)     # acera
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill(ctx, (0.30, 0.30, 0.34))
    for k in range(-1, 9):
        ctx.rectangle(k * 150, floor_y + 40, 90, 260); fill(ctx, WHITE, 0.9)              # paso de cebra


def rings(ctx, x, y, T, rate=1.0, a=1.0, col=YELLOW):
    """Ondas de sonido. rate = tics por segundo."""
    if a <= 0.01:
        return
    for j in range(3):
        q = (T * rate + j / 3) % 1.0
        ctx.new_path(); ctx.arc(x, y, 50 + 170 * q, -0.9, 0.9); stroke(ctx, col, 12 * (1 - q) + 2, a * (1 - q))
        ctx.new_path(); ctx.arc(x, y, 50 + 170 * q, math.pi - 0.9, math.pi + 0.9); stroke(ctx, col, 12 * (1 - q) + 2, a * (1 - q))


def pbutton(ctx, x, y, s, T, speaker=True, tick=0.0, rate=1.0, walk=False, press=0.0):
    """Caja del pulsador de paso de peatones: altavoz arriba, botón redondo con flecha en relieve."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -300, 340, 600, 40); fill_ink(ctx, BOXC if speaker else (0.70, 0.72, 0.76), 6)
    if speaker:
        rrect(ctx, -110, -250, 220, 150, 26); fill_ink(ctx, (0.20, 0.20, 0.24), 4)
        for k in range(5):
            for m in range(3):
                circle(ctx, -80 + k * 40, -215 + m * 40, 8); fill(ctx, (0.05, 0.05, 0.07))
    pr = 6 * press
    circle(ctx, 0, 80 + pr, 130); fill_ink(ctx, (0.88, 0.88, 0.92), 5)
    circle(ctx, 0, 80 + pr, 100); fill_ink(ctx, (0.30, 0.32, 0.38) if not walk else OKG, 4)
    ctx.move_to(-55, 80 + pr); ctx.line_to(35, 80 + pr); stroke(ctx, WHITE, 18)
    ctx.move_to(15, 50 + pr); ctx.line_to(55, 80 + pr); ctx.line_to(15, 110 + pr); stroke(ctx, WHITE, 18)
    ctx.restore()
    if speaker and tick > 0:
        rings(ctx, x, y - 175 * s, T, rate=rate, a=tick)


def ppole(ctx, x, y_top, y_bot):
    ctx.rectangle(x - 22, y_top, 44, y_bot - y_top); fill_ink(ctx, (0.40, 0.42, 0.48), 4)


def blind_man(ctx, x, y, s, T, cane=0.0, mood="normal", reach=0.0):
    """Hombre con gafas oscuras y bastón blanco. (x, y) = centro de la cabeza (como worker)."""
    worker(ctx, x, y, s, T, col=MAN, k=5, mood=mood, hat_kind="none", arm=reach)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        ellipse(ctx, sx * 24, -4, 22, 16); fill(ctx, (0.06, 0.06, 0.08))
    ctx.move_to(-46, -4); ctx.line_to(46, -4); stroke(ctx, (0.06, 0.06, 0.08), 5)
    a = -0.35 + 0.25 * math.sin(T * 3) * cane
    ctx.move_to(-95, 150); ctx.line_to(-95 + 230 * math.sin(a), 150 + 230 * math.cos(a)); stroke(ctx, WHITE, 10)
    ctx.move_to(-95 + 200 * math.sin(a), 150 + 200 * math.cos(a)); ctx.line_to(-95 + 230 * math.sin(a), 150 + 230 * math.cos(a)); stroke(ctx, RED, 10)
    ctx.restore()


def bus(ctx, x, y, s, skid=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -380, -330, 760, 330, 40); fill_ink(ctx, (0.25, 0.55, 0.90), 6)
    for k in range(5):
        rrect(ctx, -340 + k * 140, -290, 110, 120, 14); fill(ctx, (0.80, 0.92, 1.0))
    for wx in (-240, 240):
        circle(ctx, wx, 10, 60); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
    if skid > 0:
        for k in range(4):
            ctx.move_to(-400 - 80 * k, -40 + 40 * k); ctx.line_to(-480 - 160 * k, -40 + 40 * k); stroke(ctx, WHITE, 8, skid)
    ctx.restore()


def walk_signal(ctx, x, y, s, walk=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -110, 220, 220, 20); fill_ink(ctx, (0.12, 0.12, 0.15), 5)
    ctx.restore()
    icon(ctx, "🚶" if walk else "✋", x, y, 170 * s, 1.0)


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -110, -200, 220, 200, 8); fill_ink(ctx, (0.55, 0.55, 0.60), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def screwdriver(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -18, 0, 36, 120, 14); fill_ink(ctx, RED, 4)
    ctx.rectangle(-5, -120, 10, 120); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico atornilla un altavoz en un pulsador gigante que ya hace tic (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    street_bg(ctx, 0.0, floor_y=1400)
    ppole(ctx, 430, 200, 1330)
    pbutton(ctx, 430, 860, 1.15, T, speaker=True, tick=1.0, rate=1.0)
    ph = math.sin(T * 9)
    screwdriver(ctx, 430 + 150 + 10 * ph, 860 - 200, 1.3, rot=-0.9 + 0.15 * ph)
    worker(ctx, 860, 1060, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.5 + 0.3 * ph)
    ctx.restore()


# 0.03 "This guy hid a ticking speaker in every crosswalk button on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con tic, el hombre llega al botón ✓ / sin tic, perdido ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        street_bg(ctx, 0.0)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        ppole(ctx, 300, 500, 1180); pbutton(ctx, 300, 760, 0.45, T, tick=1.0)
        blind_man(ctx, 150, 860, 0.65, T, cane=1.0, reach=0.8)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        ppole(ctx, 840, 500, 1180); pbutton(ctx, 840, 760, 0.45, T, speaker=False)
        blind_man(ctx, 640, 860, 0.65, T, cane=1.0, mood="triste")
        text(ctx, "?", 640, 620, 120, YELLOW)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1330, 1.3, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1330, 1.3, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY DOES IT", ("TICK?", WHITE)], T, t_fin=2.8, size=100)


# 3.91 "See, two crews are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S CREW")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL CREW")
    ctx.restore()
    label(ctx, "BEST CROSSWALKS", W / 2, 300, pop(lt, 4.39 - 3.91), rgb=YELLOW, size=54)


# 5.38 "His boss hears the ticking. Kid, it's driving everyone crazy."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    street_bg(ctx, T)
    ppole(ctx, 700, 450, 1170)
    pbutton(ctx, 700, 800, 0.75, T, tick=1.0)
    worker(ctx, 220, 870, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.16 else "normal", look=1, arm=1.0 if T > 6.16 else 0.0)
    if T > 6.16:
        thumb_circle(ctx, 700, 800 - 0.75 * 175, 120, 90)
    ctx.restore()
    label(ctx, "BOSS", 220, 670, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT'S DRIVING EVERYONE CRAZY!", W / 2, 330, pop(lt, 6.77 - 5.38), size=40)


# 8.63 "But the kid keeps installing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    street_bg(ctx, T)
    for k in range(3):
        on = T > 9.04 + 0.3 * k
        pbutton(ctx, 170 + k * 230, 800, 0.4, T, speaker=on, tick=1.0 if on else 0.0)
    worker(ctx, 900, 930, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.13 "The other crew builds silent, simple buttons. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    street_bg(ctx, T)
    for k in range(2):
        pbutton(ctx, 230 + k * 300, 800, 0.5, T, speaker=False)
    icon(ctx, "🤫", 380, 520, 120, pop(lt, 11.08 - 10.13))
    worker(ctx, 900, 960, 0.7, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95))
    if T > 12.75:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1290, 100, pop(lt, 12.75 - 10.13 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SILENT & SIMPLE", W / 2, 420, pop(lt, 11.08 - 10.13), rgb=YELLOW, size=50)


# 13.80 "Then a blind man walks up to the corner."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    street_bg(ctx, T)
    ppole(ctx, 840, 450, 1170)
    pbutton(ctx, 840, 760, 0.45, T, speaker=False)
    x = -80 + 420 * clamp((T - 13.8) / 1.8)
    blind_man(ctx, x, 930, 0.8, T, cane=1.0)
    ctx.restore()
    label(ctx, "RIVAL'S CORNER", W / 2, 300, pop(lt, 0.2), rgb=RED, size=48)


# 15.85 "Second one, he can't find the button. Minute one, he's feeling along the wrong pole.
#        By minute five, he steps out on a red light, and a bus screams to a stop."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.45 else (1 if T < 19.55 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    street_bg(ctx, T)
    if stage == 0:
        ppole(ctx, 800, 450, 1170); pbutton(ctx, 800, 760, 0.45, T, speaker=False)
        blind_man(ctx, 420, 915, 0.85, T, cane=1.0, mood="triste", reach=0.5 + 0.4 * math.sin(T * 4))
        text(ctx, "?", 520, 560, 140, YELLOW)
    elif stage == 1:
        ppole(ctx, 260, 400, 1170)
        ppole(ctx, 900, 450, 1170); pbutton(ctx, 900, 760, 0.45, T, speaker=False)
        blind_man(ctx, 420, 915, 0.85, T, cane=1.0, mood="triste", reach=1.0)
        label(ctx, "WRONG POLE", 260, 560, pop(lt, 18.97 - 15.85), rgb=RED, size=46)
    else:
        walk_signal(ctx, 880, 520, 0.8, walk=False)
        step = ease(clamp((T - 20.67) / 0.8))
        blind_man(ctx, 360 + 60 * step, 915 + 120 * step, 0.85, T, cane=1.0,
                  mood="shock" if T > 22.29 else "normal")
        bx = 1500 - 700 * ease(clamp((T - 21.8) / 0.8))
        bus(ctx, bx, 1420, 0.85, skid=1.0 if T > 22.46 else 0.0)
    ctx.restore()
    step_txt = ("SECOND 1", "MINUTE 1", "MINUTE 5")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S CORNER", step_txt, col=RED)
    if stage == 2 and T > 21.44:
        label(ctx, "RED LIGHT", 260, 560, pop(lt, 21.44 - 15.85), rgb=RED, size=50)
    if stage == 2 and T > 22.46:
        stamp(ctx, "SCREECH!", W / 2, 700, (T - 22.46) / 0.25, col=RED, size=90)


# 23.51 "His boss checks the kid's corner. The man crossed safely."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    street_bg(ctx, T)
    walk_signal(ctx, 880, 520, 0.8, walk=T > 24.6)
    cross = ease(clamp((T - 24.8) / 1.3))
    blind_man(ctx, 260 + 300 * cross, 930 + 150 * cross, 0.8, T, cane=1.0, mood="feliz")
    worker(ctx, 120, 990, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 25.2 else "normal")
    ctx.restore()
    label(ctx, "THE KID'S CORNER", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "CROSSED SAFELY", W / 2, 1300, pop(lt, 25.39 - 23.51), rgb=OKG, size=56)


# 26.14 "You see, that slow tick, tick, tick is a beacon. It tells someone who can't see exactly where the button is."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    ppole(ctx, 700, 300, 1400)
    pbutton(ctx, 700, 760, 0.75, T, tick=1.0, rate=1.0)
    turn = ease(clamp((T - 29.12) / 0.8))
    blind_man(ctx, 220 + 160 * turn, 830, 0.8, T, cane=1.0, reach=turn, mood="feliz" if turn > 0.9 else "normal")
    ctx.restore()
    label(ctx, "SLOW TICK", W / 2, 300, pop(lt, 26.82 - 26.14), rgb=YELLOW, size=56)
    if T > 28.27:
        label(ctx, "A BEACON", W / 2, 420, pop(lt, 28.27 - 26.14), rgb=YELLOW, size=56)
    if T > 30.72:
        label(ctx, "FOUND IT", 360, 1300, pop(lt, 30.72 - 26.14), rgb=OKG, size=54)


# 31.52 "When the light turns, it switches to a fast rat-a-tat, which means walk now."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    fast = T > 33.16
    walk_signal(ctx, 280, 560, 0.9, walk=fast)
    pbutton(ctx, 720, 820, 0.8, T, tick=1.0, rate=4.0 if fast else 1.0, walk=fast)
    ctx.restore()
    if fast:
        label(ctx, "RAT-A-TAT!", 720, 330, pop(lt, 33.16 - 31.52), rgb=OKG, size=56)
    if T > 34.75:
        stamp(ctx, "WALK NOW", W / 2, 1290, (T - 34.75) / 0.25, col=OKG, size=95)


# 35.34 "Like a lighthouse, but for your ears."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.rectangle(-300, 1150, W + 600, 900); fill(ctx, (0.10, 0.20, 0.40))
    ctx.move_to(460, 1150); ctx.line_to(500, 640); ctx.line_to(580, 640); ctx.line_to(620, 1150); ctx.close_path(); fill_ink(ctx, WHITE, 5)
    for k in range(3):
        ctx.rectangle(470 + 10 * k, 760 + k * 130, 140 - 20 * k, 50); fill(ctx, RED)
    rrect(ctx, 480, 560, 120, 90, 14); fill_ink(ctx, YELLOW, 4)
    a = T * 1.5
    ctx.move_to(540, 600); ctx.line_to(540 + 700 * math.cos(a), 600 + 140 * math.sin(a) - 90)
    ctx.line_to(540 + 700 * math.cos(a), 600 + 140 * math.sin(a) + 90); ctx.close_path(); fill(ctx, (1.0, 0.95, 0.6), 0.35)
    icon(ctx, "👂", 840, 1000, 180, pop(lt, 36.61 - 35.34))
    ctx.restore()
    label(ctx, "LIGHTHOUSE", W / 2, 330, pop(lt, 35.57 - 35.34), rgb=YELLOW, size=58)


# 37.16 "In other words, the ticking wasn't noise. It was a guide."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    street_bg(ctx, T)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    ppole(ctx, W / 2, 300, 1170)
    pbutton(ctx, W / 2, 820, 0.9, T, tick=1.0)
    ctx.restore()
    if T < 39.31:
        stamp(ctx, "NOISE?", W / 2, 330, (T - 38.43) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A GUIDE", W / 2, 330, (T - 39.71) / 0.25, col=OKG, size=120)


# 40.18 "That's why crosswalk buttons tick."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    street_bg(ctx, T)
    ppole(ctx, W / 2, 300, 1170)
    pbutton(ctx, W / 2, 820, 0.8, T, tick=1.0)
    if T > 41.26:
        thumb_circle(ctx, W / 2, 820 - 0.8 * 175, 130, 100)
    ctx.restore()
    label(ctx, "YOUR CROSSWALK", W / 2, 300, pop(lt, 40.78 - 40.18), rgb=YELLOW, size=54)


# 42.26 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.91, e2), (5.38, e3), (8.63, e4), (10.13, e5), (13.80, e6), (15.85, e7), (23.51, e8),
           (26.14, e9), (31.52, e10), (35.34, e11), (37.16, e12), (40.18, e13), (42.26, e14)]

SFX = [(0.2, "tick"), (1.2, "tick"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"), (3.85, "whoosh"),
       (4.39, "pop"), (5.35, "whoosh"), (6.16, "tick"), (6.77, "drum"), (8.6, "whoosh"), (9.04, "tick"),
       (9.34, "tick"), (9.64, "tick"), (10.1, "whoosh"), (11.08, "pop"), (12.75, "pop"), (13.75, "whoosh"),
       (15.8, "whoosh"), (17.45, "tick"), (18.97, "thud"), (19.55, "tick"), (21.44, "drum"), (22.46, "crack"),
       (23.45, "whoosh"), (25.39, "ding"), (26.1, "whoosh"), (26.82, "tick"), (27.34, "tick"), (27.62, "tick"),
       (28.27, "pop"), (30.72, "ding"), (31.5, "whoosh"), (33.16, "rise"), (34.75, "ding"), (35.3, "whoosh"),
       (36.61, "pop"), (38.43, "thud"), (39.71, "thud"), (40.15, "whoosh"), (41.26, "pop"), (42.2, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    street_bg(ctx, 0.0, floor_y=1600)
    ppole(ctx, W / 2, 400, 1520)
    pbutton(ctx, W / 2, 1050, 1.1, 0.3, tick=1.0)
    thumb_circle(ctx, W / 2, 1050 - 1.1 * 175, 170, 130)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY DOES IT", ("TICK?", WHITE)], y=260, size=170)
