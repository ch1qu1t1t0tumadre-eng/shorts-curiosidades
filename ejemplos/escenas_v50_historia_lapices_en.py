"""v50 (EN) formato «historia»: por qué los lápices tienen seis caras
(un lápiz redondo toca la mesa en una sola línea y rueda con cualquier golpe; con caras planas tiene que
levantarse por encima de una arista para moverse, así que se queda quieto; además se agarra mejor)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.57, 38.16)   # "You see" -> "It just sits there."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
PY = (1.0, 0.80, 0.18)       # amarillo lápiz
WOODC = (0.96, 0.80, 0.58)
GRAPH = (0.25, 0.25, 0.30)
DESK = (0.66, 0.46, 0.28)


def pencil(ctx, x, y, L, s, rot=0.0, hexa=True, col=PY):
    """Lápiz tumbado, centro (x, y), largo L (lógico), punta a la derecha."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    h = 70
    ctx.rectangle(-L / 2, -h / 2, L - 160, h); fill_ink(ctx, col, 5)
    if hexa:
        for yy in (-h / 6, h / 6):
            ctx.move_to(-L / 2 + 4, yy); ctx.line_to(L / 2 - 164, yy); stroke(ctx, mix(col, INKC, 0.35), 4)
        ctx.rectangle(-L / 2 + 4, -h / 6, L - 168, h / 3); fill(ctx, WHITE, 0.18)
    else:
        ctx.rectangle(-L / 2 + 4, -h / 2 + 10, L - 168, 12); fill(ctx, WHITE, 0.45)
    # punta de madera + mina
    ctx.move_to(L / 2 - 160, -h / 2); ctx.line_to(L / 2 - 30, -8); ctx.line_to(L / 2 - 30, 8); ctx.line_to(L / 2 - 160, h / 2); ctx.close_path()
    fill_ink(ctx, WOODC, 5)
    ctx.move_to(L / 2 - 60, -14); ctx.line_to(L / 2, 0); ctx.line_to(L / 2 - 60, 14); ctx.close_path(); fill_ink(ctx, GRAPH, 4)
    # virola + goma
    ctx.rectangle(-L / 2 - 60, -h / 2, 60, h); fill_ink(ctx, (0.80, 0.82, 0.86), 5)
    rrect(ctx, -L / 2 - 130, -h / 2, 80, h, 18); fill_ink(ctx, (0.98, 0.55, 0.60), 5)
    ctx.restore()


def section(ctx, x, y, r, hexa=True, rot=0.0, col=PY):
    """Corte del lápiz (visto de frente): hexágono o círculo con madera y mina."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if hexa:
        for i in range(6):
            a = math.pi / 6 + i * math.pi / 3
            (ctx.move_to if i == 0 else ctx.line_to)(r * math.cos(a), r * math.sin(a))
        ctx.close_path()
    else:
        circle(ctx, 0, 0, r)
    fill_ink(ctx, col, 6)
    circle(ctx, 0, 0, r * 0.55); fill_ink(ctx, WOODC, 4)
    circle(ctx, 0, 0, r * 0.2); fill(ctx, GRAPH)
    ctx.restore()


def plane_tool(ctx, x, y, s):
    """Cepillo de carpintero."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -40, 220, 60, 14); fill_ink(ctx, (0.75, 0.30, 0.22), 5)
    ctx.move_to(-40, -40); ctx.curve_to(-40, -120, 60, -120, 60, -40); stroke(ctx, INKC, 12)
    ctx.move_to(-40, -40); ctx.curve_to(-40, -120, 60, -120, 60, -40); stroke(ctx, (0.85, 0.65, 0.40), 7)
    ctx.restore()


def desk(ctx, x, y, w, P, tilt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    ctx.rectangle(-w / 2, 0, w, 40); fill_ink(ctx, DESK, 5)
    ctx.restore()
    for sx in (-1, 1):
        ctx.rectangle(x + sx * (w / 2 - 50) - 12, y + 40, 24, 260); fill_ink(ctx, mix(DESK, INKC, 0.3), 4)


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    ctx.rectangle(-150, -420, 40, -140); fill_ink(ctx, (0.60, 0.55, 0.58), 4)   # chimenea de fábrica
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    ctx.restore()
    pencil(ctx, x - 65 * s, y - 205 * s, 260, 0.6 * s, rot=-0.3, hexa=(col == KID))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 38, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pasa un cepillo por un lápiz gigante y saltan virutas (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.45, 0.38))
    ctx.rectangle(40, 1080, 1000, 50); fill_ink(ctx, DESK, 5)
    pencil(ctx, 560, 1040, 900, 1.0, hexa=True)
    ph = 1 - abs((T * 1.2) % 2 - 1)
    px = 220 + 520 * ph
    plane_tool(ctx, px, 1000, 1.0)
    for j in range(6):   # virutas
        q = (T * 2.2 + j / 6) % 1.0
        ctx.save(); ctx.translate(px - 120 - 140 * q, 960 - 260 * q + 200 * q * q); ctx.rotate(T * 6 + j)
        ctx.arc(0, 0, 22, 0, 4.5); stroke(ctx, WOODC, 9); ctx.restore()
    worker(ctx, px + 60, 700, 1.0, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8, hat_kind="none")
    ctx.move_to(px + 20, 830); ctx.line_to(px, 930); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy shaved his round pencils into six sides on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.75:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: hexagonal se queda en la mesa inclinada ✓ / redondo rueda y cae ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.75, [(0, 1.08), (dur - 1.75, 1.0)]), W / 2, 900); sky(ctx, T, P)
        ctx.restore()
        for cx, hexa in ((270, True), (800, False)):
            ctx.save(); ctx.translate(cx, 1050); ctx.rotate(0.12)
            ctx.rectangle(-230, 0, 460, 36); fill_ink(ctx, DESK, 5)
            ctx.restore()
            if hexa:
                section(ctx, cx - 40, 1050 - 105 + (-40) * 0.12, 105, hexa=True, rot=0.12)
            else:
                q = clamp((T - 1.8) / 1.0)
                section(ctx, cx - 60 + 300 * q, 1050 - 105 + (-60 + 300 * q) * 0.12 + 400 * max(0, q - 0.7) ** 2 * 10, 105, hexa=False, rot=T * 6)
        check(ctx, 270, 640, 2.0, pop(lt, 1.9), ok=True)
        check(ctx, 800, 640, 2.0, pop(lt, 2.1), ok=False)
    gancho(ctx, ["WHY DO PENCILS", ("HAVE SIX SIDES?", WHITE)], T, t_fin=2.8, size=100)


# 3.56 "See, two companies are racing to sell pencils to every school."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    shop(ctx, 280, 1200, 0.95, KID, "KID'S PENCILS")
    shop(ctx, 800, 1200, 0.95, RIV, "RIVAL PENCILS")
    ctx.restore()
    label(ctx, "EVERY SCHOOL", W / 2, 300, pop(lt, 5.95 - 3.56), rgb=YELLOW, size=56)


# 6.71 "His boss sees the flat sides. Kid, you're ruining a perfect circle."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.55, 0.45, 0.38))
    section(ctx, 680, 980, 210, hexa=True)
    worker(ctx, 190, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.65 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 190, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 7.65:
        label(ctx, "FLAT SIDES", 680, 1240, pop(lt, 7.65 - 6.71), rgb=RED, size=46)
    bubble(ctx, "KID, YOU'RE RUINING A PERFECT CIRCLE!", W / 2, 330, pop(lt, 8.28 - 6.71), size=40)


# 10.45 "But the kid keeps shaving."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.55, 0.45, 0.38))
    n = 1 + int(clamp((T - 10.5) / 1.0) * 3)
    for k in range(n):
        pencil(ctx, 470, 1180 - k * 110, 640, 1.0, hexa=True)
    worker(ctx, 920, 720, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.82 "The other company makes a smooth, round pencil. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.55, 0.45, 0.38))
    section(ctx, W / 2, 900, 200, hexa=False)
    pencil(ctx, W / 2, 1180, 760, 1.0, hexa=False)
    worker(ctx, 930, 560, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 14.22:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 640, 100, pop(lt, 14.3 - 11.82 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECTLY ROUND", W / 2, 440, pop(lt, 13.40 - 11.82), rgb=YELLOW, size=50)


# 15.10 "Then school starts. Day one, a pencil rolls off a desk. Day ten, a whole classroom is crawling
#        on the floor. By Friday, every round pencil is lost under the radiator."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 16.25 else (1 if T < 18.10 else (2 if T < 21.07 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.72, 0.62, 0.50))
    if stage <= 1:
        desk(ctx, W / 2, 1000, 700, P)
        q = 0.0 if stage == 0 else clamp((T - 16.8) / 1.0)
        x = W / 2 - 100 + 520 * q
        y = 1000 - 40 + (0 if x < W / 2 + 350 else 340 * clamp((x - W / 2 - 350) / 70))
        section(ctx, min(x, 900), min(y, 1250), 40, hexa=False, rot=q * 12)
        worker(ctx, W / 2 - 150, 700, 0.7, T, col=(0.55, 0.75, 0.45), k=5, mood="shock" if stage else "feliz", hat_kind="none")
    elif stage == 2:
        for k in range(3):
            worker(ctx, 220 + k * 320, 1050 + 20 * math.sin(T * 6 + k), 0.6, T, col=(0.55, 0.75, 0.45) if k != 1 else (0.95, 0.65, 0.30),
                   k=k, mood="triste", hat_kind="none")
            section(ctx, 150 + k * 330 + 60 * math.sin(T * 3 + k), 1270, 30, hexa=False, rot=T * 5)
    else:
        rrect(ctx, 200, 900, 680, 300, 20); fill_ink(ctx, (0.92, 0.92, 0.95), 5)   # radiador
        for k in range(8):
            rrect(ctx, 230 + k * 82, 920, 56, 260, 20); fill_ink(ctx, (0.85, 0.85, 0.90), 3)
        for k in range(6):
            pencil(ctx, 300 + k * 90, 1262, 260, 0.6, rot=0.1 * math.sin(k * 2), hexa=False)
    ctx.restore()
    step = ("START", "DAY 1", "DAY 10", "FRIDAY")[stage]
    cal(ctx, W / 2, 330, 0.7, "ROUND PENCILS", step, col=RED)


# 24.09 "His boss checks the kid's classrooms. Every pencil is still on the desk."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.72, 0.62, 0.50))
    for k in range(2):
        desk(ctx, 450 + k * 380, 1000, 330, P)
        pencil(ctx, 450 + k * 380, 965, 300, 0.7, hexa=True)
    worker(ctx, 140, 760, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 25.75 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S CLASSROOM", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 26.9:
        check(ctx, 640, 720, 1.6, pop(lt, 27.0 - 24.09), ok=True)
        label(ctx, "STILL THERE", 640, 560, pop(lt, 26.92 - 24.09), rgb=OKG, size=50)


# 27.57 "You see, a round pencil touches the desk on one thin line, so the smallest bump sets it rolling.
#        With six flat sides, it has to climb over a corner to move."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    ctx.rectangle(60, 1150, 960, 40); fill_ink(ctx, DESK, 5)
    R = 170
    if T < 32.56:
        q = 0.0 if T < 31.6 else clamp((T - 31.6) / 1.0)
        x = 540 + 380 * q
        section(ctx, x, 1150 - R, R, hexa=False, rot=q * 3)
        if T > 29.6:
            a = pop(lt, 29.86 - 27.57)
            circle(ctx, x, 1150, 18); fill(ctx, RED, a)
            label(ctx, "ONE THIN LINE", W / 2, 1270, a, rgb=RED, size=50)
        if T > 31.4:
            arrow(ctx, 200, 980, 330, 980, pop(lt, 31.6 - 27.57), rgb=YELLOW, w=16)
            label(ctx, "BUMP", 200, 880, pop(lt, 31.6 - 27.57), rgb=YELLOW, size=48)
    else:
        # hexágono apoyado en una cara; para moverse debe girar sobre la arista y subir su centro
        q = clamp((T - 34.0) / 1.0) * (1 - clamp((T - 35.2) / 0.6))
        piv = (540 + R / 2, 1150)
        ang = 0.45 * q
        cx = piv[0] + (540 - piv[0]) * math.cos(ang) - (1150 - R * 0.866 - piv[1]) * math.sin(ang)
        cy = piv[1] + (540 - piv[0]) * math.sin(ang) + (1150 - R * 0.866 - piv[1]) * math.cos(ang)
        section(ctx, cx, cy, R, hexa=True, rot=ang)
        label(ctx, "FLAT SIDE", W / 2, 1270, pop(lt, 33.07 - 27.57), rgb=OKG, size=50)
        if T > 34.0:
            arrow(ctx, cx, 760, cx, 640, clamp((T - 34.0) / 0.3), rgb=YELLOW, w=16)
            label(ctx, "MUST CLIMB", W / 2, 320, pop(lt, 34.26 - 27.57), rgb=YELLOW, size=56)


# 35.91 "Like a box on a gentle ramp. It just sits there."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    ctx.move_to(80, 1250); ctx.line_to(1000, 1250); ctx.line_to(1000, 1000); ctx.close_path(); fill_ink(ctx, (0.55, 0.60, 0.70), 5)
    ang = math.atan2(-250, 920)
    ctx.save(); ctx.translate(560, 1250 - 250 * (480 / 920)); ctx.rotate(ang)
    rrect(ctx, -110, -200, 220, 200, 10); fill_ink(ctx, (0.80, 0.60, 0.38), 5)
    ctx.move_to(-110, -100); ctx.line_to(110, -100); stroke(ctx, mix((0.80, 0.60, 0.38), INKC, 0.4), 5)
    ctx.restore()
    label(ctx, "BOX ON A RAMP", W / 2, 320, pop(lt, 0.3), rgb=YELLOW, size=54)
    if T > 37.4:
        check(ctx, 820, 700, 1.4, pop(lt, 37.48 - 35.91), ok=True)


# 38.16 "In other words, the flat sides weren't ugly. They were brakes."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    section(ctx, W / 2, 1000, 300, hexa=True)
    ctx.restore()
    if T < 40.5:
        stamp(ctx, "UGLY?", W / 2, 330, (T - 39.76) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "BRAKES", W / 2, 330, (T - 40.84) / 0.25, col=OKG, size=130)


# 41.41 "That's why the pencil in your drawer has six sides."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1300, P, col=(0.72, 0.62, 0.50))
    rrect(ctx, 100, 760, 880, 480, 20); fill_ink(ctx, (0.70, 0.50, 0.32), 5)     # cajón
    rrect(ctx, 140, 800, 800, 400, 14); fill_ink(ctx, (0.50, 0.35, 0.22), 4)
    for k in range(3):
        pencil(ctx, 560, 900 + k * 100, 620, 1.0, rot=0.04 * (k - 1), hexa=True)
    ctx.restore()
    label(ctx, "YOUR DRAWER", W / 2, 300, pop(lt, 42.50 - 41.41), rgb=YELLOW, size=54)
    if T > 42.98:
        arrow(ctx, 900, 520, 760, 860, clamp((T - 42.98) / 0.25), rgb=YELLOW, w=14)
        label(ctx, "6 SIDES", 800, 440, pop(lt, 43.0 - 41.41), rgb=YELLOW, size=50)


# 44.06 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.56, e2), (6.71, e3), (10.45, e4), (11.82, e5), (15.10, e6), (24.09, e7), (27.57, e8),
           (35.91, e9), (38.16, e10), (41.41, e11), (44.06, e12)]

SFX = [(0.2, "squish"), (1.0, "squish"), (1.75, "whoosh"), (1.9, "ding"), (2.1, "thud"), (3.5, "whoosh"), (5.95, "pop"),
       (7.65, "tick"), (8.28, "drum"), (10.6, "pop"), (11.0, "pop"), (11.8, "whoosh"), (13.40, "pop"), (14.3, "pop"),
       (15.05, "whoosh"), (17.4, "thud"), (18.1, "squish"), (21.07, "thud"), (24.05, "whoosh"), (27.0, "ding"),
       (27.5, "whoosh"), (29.86, "tick"), (31.6, "thud"), (32.56, "pop"), (34.0, "rise"), (35.85, "whoosh"),
       (37.48, "ding"), (38.1, "thud"), (39.76, "thud"), (40.84, "thud"), (41.35, "whoosh"), (42.98, "pop"), (44.0, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ground(ctx, 1450, P, col=(0.55, 0.45, 0.38))
    section(ctx, W / 2, 1050, 330, hexa=True)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY SIX", ("SIDES?", WHITE)], y=260, size=175)
