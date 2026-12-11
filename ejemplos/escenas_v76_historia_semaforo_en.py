"""v76 (EN) formato «historia»: por qué muchos semáforos tienen un marco con borde amarillo (backplate con borde
retrorreflectante). Hace el semáforo más visible de día y de noche y, cuando se va la luz y el semáforo está apagado,
el borde devuelve la luz de los faros y avisa al conductor de que hay un cruce y debe parar.
FHWA «Backplates with Retroreflective Borders» (Proven Safety Countermeasure; 15 % menos accidentes)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.02, 36.44)   # "You see" -> "...reflectors on a bike."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
BORDER = (1.0, 0.82, 0.10)
HOUSING = (0.12, 0.12, 0.15)
NIGHT_SKY = ((0.03, 0.04, 0.10), (0.08, 0.09, 0.20))


def tlight(ctx, x, y, s, border=True, state="r", glow=0.0, paint=1.0):
    """Semáforo vertical con placa trasera. state: r/y/g/off. glow 0..1 = el borde devuelve la luz de los faros.
    paint 0..1 = cuánto borde amarillo está pintado (para la escena del chico pintando)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -190, -360, 380, 720, 30); fill_ink(ctx, HOUSING, 5)          # placa trasera
    if border and paint > 0:
        if glow > 0:
            rrect(ctx, -215, -385, 430, 770, 40); stroke(ctx, BORDER, 60, 0.35 * glow)
        ctx.save()
        ctx.rectangle(-200, -370, 400, 740 * paint); ctx.clip()
        rrect(ctx, -176, -346, 352, 692, 24); stroke(ctx, mix(BORDER, WHITE, 0.4 * glow), 30)
        ctx.restore()
    rrect(ctx, -120, -320, 240, 640, 24); fill_ink(ctx, (0.18, 0.18, 0.22), 4)   # cuerpo
    cols = {"r": (1.0, 0.20, 0.15), "y": (1.0, 0.75, 0.10), "g": (0.20, 0.90, 0.40)}
    for i, k in enumerate("ryg"):
        cy = -200 + i * 200
        ctx.move_to(-95, cy - 70); ctx.line_to(95, cy - 70); ctx.line_to(80, cy - 110); ctx.line_to(-80, cy - 110); ctx.close_path()
        fill(ctx, (0.10, 0.10, 0.12))
        on = state == k
        if on:
            circle(ctx, 0, cy, 110); fill(ctx, cols[k], 0.25)
        circle(ctx, 0, cy, 72); fill_ink(ctx, cols[k] if on else (0.22, 0.22, 0.26), 4)
    ctx.restore()


def ghost(ctx, a, fn, *args, **kw):
    """Dibuja fn con transparencia (semáforo apagado que casi no se ve en la noche)."""
    ctx.push_group(); fn(ctx, *args, **kw); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def night_bg(ctx, T, floor_y=1350, stars=True):
    ctx.rectangle(-300, -300, W + 600, H + 600)
    ctx.set_source(vgrad(ctx, 0, 0, 0, floor_y, [(0, NIGHT_SKY[0]), (1, NIGHT_SKY[1])])); ctx.fill()
    if stars:
        for k in range(40):
            circle(ctx, (k * 197) % W, (k * 89) % 900, 2 + (k % 3)); fill(ctx, WHITE, 0.5 + 0.3 * math.sin(T * 2 + k))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill(ctx, (0.12, 0.12, 0.16))
    for k in range(-1, 8):
        ctx.rectangle(k * 200 - 40, floor_y + 120, 110, 14); fill(ctx, (0.85, 0.80, 0.40), 0.7)


def day_bg(ctx, T, floor_y=1350):
    P = pal(T)
    sky(ctx, T, P)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill(ctx, (0.40, 0.40, 0.46))
    for k in range(-1, 8):
        ctx.rectangle(k * 200 - 40, floor_y + 120, 110, 14); fill(ctx, WHITE, 0.8)


def car(ctx, x, y, s, col=(0.30, 0.55, 0.90), facing=1, lights=True, beam=0.0, bump=0.0):
    """Coche de perfil. beam = cono de los faros hacia delante."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing, s)
    if beam > 0:
        ctx.move_to(180, -40); ctx.line_to(900, -260); ctx.line_to(900, 120); ctx.close_path(); fill(ctx, (1.0, 0.95, 0.70), 0.22 * beam)
    ctx.rotate(-0.08 * bump)
    rrect(ctx, -200, -90, 400, 110, 40); fill_ink(ctx, col, 5)
    ctx.move_to(-110, -90); ctx.line_to(-60, -170); ctx.line_to(90, -170); ctx.line_to(140, -90); ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.move_to(-85, -95); ctx.line_to(-50, -150); ctx.line_to(20, -150); ctx.line_to(20, -95); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    ctx.move_to(40, -95); ctx.line_to(40, -150); ctx.line_to(80, -150); ctx.line_to(115, -95); ctx.close_path(); fill(ctx, (0.75, 0.88, 1.0))
    for wx in (-120, 120):
        circle(ctx, wx, 25, 45); fill_ink(ctx, (0.15, 0.15, 0.18), 4); circle(ctx, wx, 25, 18); fill(ctx, (0.6, 0.6, 0.65))
    if lights:
        ellipse(ctx, 192, -50, 14, 20); fill(ctx, (1.0, 0.97, 0.75))
    ctx.restore()


def pole(ctx, x, y_top, y_bot, arm_to=None):
    ctx.rectangle(x - 18, y_top, 36, y_bot - y_top); fill_ink(ctx, (0.35, 0.37, 0.42), 4)
    if arm_to is not None:
        ctx.rectangle(min(x, arm_to), y_top - 10, abs(arm_to - x), 26); fill_ink(ctx, (0.35, 0.37, 0.42), 4)


def roller(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 160); stroke(ctx, (0.6, 0.6, 0.65), 10)
    rrect(ctx, -12, 150, 24, 140, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -70, -40, 140, 60, 20); fill_ink(ctx, BORDER, 4)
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
    """El chico pinta con rodillo el borde amarillo de un semáforo gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    day_bg(ctx, 0.0)
    tlight(ctx, 430, 900, 1.15, border=True, state="r", paint=1.0)
    ph = math.sin(T * 5)
    rx, ry = 430 + 1.15 * 176 + 20, 900 + 1.15 * (-150 + 220 * ph)
    worker(ctx, 860, 640, 0.9, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6 + 0.3 * ph, hat_kind="helmet")
    roller(ctx, rx, ry, 1.2, rot=-0.9)
    for j in range(3):   # gotas de pintura
        q = (T * 2.0 + j / 3) % 1.0
        circle(ctx, rx - 10, ry + 40 + 260 * q, 9); fill(ctx, BORDER, 1 - q)
    ctx.restore()


# 0.03 "This guy put yellow stripes on his traffic lights on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: de noche y sin luz, con borde se ve ✓ / sin borde, nada ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        night_bg(ctx, T)
        tlight(ctx, 290, 820, 0.85, border=True, state="off", glow=1.0)
        ghost(ctx, 0.3, tlight, 790, 820, 0.85, border=False, state="off")
        ctx.restore()
        check(ctx, 290, 1270, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 790, 1270, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THE", ("YELLOW BORDER?", WHITE)], T, t_fin=2.8, size=88)


# 3.31 "See, two crews are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S CREW")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL CREW")
    ctx.restore()
    label(ctx, "BEST TRAFFIC LIGHTS", W / 2, 300, pop(lt, 3.76 - 3.31), rgb=YELLOW, size=52)


# 4.82 "His boss sees the stripes. Kid, it looks like a toy."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    day_bg(ctx, T)
    tlight(ctx, 700, 900, 0.85, border=True, state="g")
    worker(ctx, 210, 800, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.87 else "normal", look=1)
    if T > 5.87:
        thumb_circle(ctx, 700 + 0.85 * 176, 900, 70, 320)
    ctx.restore()
    label(ctx, "BOSS", 210, 600, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT LOOKS LIKE A TOY!", W / 2, 330, pop(lt, 6.29 - 4.82), size=48)


# 7.86 "But the kid keeps painting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    day_bg(ctx, T)
    for k in range(3):
        tlight(ctx, 180 + k * 250, 820, 0.42, border=True, state="r",
               paint=clamp((T - 8.24 - 0.35 * k) / 0.35))
    worker(ctx, 900, 800, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.25 "The other crew hangs sleek black traffic lights. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    day_bg(ctx, T)
    for k in range(2):
        tlight(ctx, 260 + k * 330, 840, 0.6, border=False, state="g")
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 420, 560, 80 + 30 * tw, 1.0)
    worker(ctx, 900, 800, 0.7, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95))
    if T > 11.69:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1280, 100, pop(lt, 11.69 - 9.25 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SLEEK & BLACK", W / 2, 420, pop(lt, 10.22 - 9.25), rgb=YELLOW, size=50)


# 12.96 "Then the storm hits."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    night_bg(ctx, T, stars=False)
    pole(ctx, 880, 520, 1350, arm_to=520)
    tlight(ctx, 520, 760, 0.55, border=False, state="g")
    rain(ctx, T, 1.0)
    if 13.48 < T < 13.75:
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.paint()
        crack_path(ctx, zig(300, 0, 380, 500, 7, 40, 3), 10, col=(1.0, 0.95, 0.6))
    ctx.restore()
    label(ctx, "STORM", W / 2, 330, pop(lt, 13.48 - 12.96), rgb=YELLOW, size=64)


# 14.23 "Night one, the power goes out. The lights go dark. Hour two, drivers can't even see there's a signal.
#        By midnight, cars are crashing in the middle of the intersection."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.68 else (1 if T < 19.14 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    night_bg(ctx, T, stars=False)
    rain(ctx, T, 0.6)
    if stage == 0:
        pole(ctx, 880, 480, 1350, arm_to=540)
        tlight(ctx, 540, 760, 0.65, border=False, state="r" if T < 16.08 else "off")
        if T > 16.08:
            label(ctx, "DARK", 540, 1150, pop(lt, 16.08 - 14.23), rgb=RED, size=56)
    elif stage == 1:
        pole(ctx, 900, 480, 1350, arm_to=640)
        ghost(ctx, 0.25, tlight, 640, 700, 0.5, border=False, state="off")
        x = -150 + 280 * clamp((T - 16.68) / 2.0)
        car(ctx, x, 1300, 1.0, beam=1.0)
        if T > 17.61:
            text(ctx, "?", 640, 420, 160, YELLOW)
    else:
        hit = ease(clamp((T - 19.96) / 0.5))
        car(ctx, 120 + 260 * hit, 1290, 0.95, beam=1.0, bump=hit)
        car(ctx, 980 - 260 * hit, 1290, 0.95, col=(0.95, 0.55, 0.20), facing=-1, beam=1.0, bump=hit)
        if hit > 0.95:
            for k in range(5):
                a = k * 1.26 + T * 2
                icon(ctx, "⭐", 540 + 140 * math.cos(a), 1120 + 60 * math.sin(a), 60, 1.0)
            worker(ctx, 880, 1080, 0.6, T, col=(0.80, 0.55, 0.85), mood="shock", hat_kind="none", arm=1.0)
    ctx.restore()
    step = ("NIGHT 1", "HOUR 2", "MIDNIGHT")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S LIGHTS", step, col=RED)
    if stage == 0 and T > 14.85:
        label(ctx, "POWER OUT", W / 2, 1290, pop(lt, 14.85 - 14.23), rgb=RED, size=56)
    if stage == 1 and T > 17.61:
        label(ctx, "WHERE'S THE SIGNAL?", W / 2, 560, pop(lt, 17.61 - 14.23), rgb=RED, size=46)
    if stage == 2 and T > 20.14:
        label(ctx, "CRASH!", W / 2, 560, pop(lt, 20.14 - 14.23), rgb=RED, size=64)


# 22.08 "His boss checks the kid's corners. Every driver stopped."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    night_bg(ctx, T, stars=False)
    pole(ctx, 900, 480, 1350, arm_to=640)
    tlight(ctx, 640, 720, 0.5, border=True, state="off", glow=1.0)
    stopx = 80 + 120 * ease(clamp((T - 22.3) / 1.2))
    car(ctx, stopx, 1300, 1.0, beam=1.0)
    worker(ctx, 230, 820, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 23.75 else "normal")
    ctx.restore()
    label(ctx, "THE KID'S CORNER", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "EVERY DRIVER STOPPED", W / 2, 1150, pop(lt, 23.75 - 22.08), rgb=OKG, size=50)


# 25.02 "You see, a dead traffic light is just a black box against a dark sky."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    night_bg(ctx, T)
    ghost(ctx, 0.3, tlight, W / 2, 880, 1.0, border=False, state="off")
    ctx.restore()
    label(ctx, "BLACK BOX", W / 2, 330, pop(lt, 27.09 - 25.02), rgb=RED, size=58)
    label(ctx, "DARK SKY", W / 2, 1300, pop(lt, 28.08 - 25.02), rgb=(0.6, 0.7, 1.0), size=54)


# 28.67 "But those yellow stripes bounce your headlights straight back at you."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    night_bg(ctx, T)
    g = clamp((T - 29.6) / 0.5)
    tlight(ctx, 760, 720, 0.6, border=True, state="off", glow=g)
    car(ctx, 160, 1300, 0.9, beam=1.0)
    p = pop(lt, 29.94 - 28.67)
    arrow(ctx, 340, 1220, 650, 900, p, rgb=(1.0, 0.95, 0.7), w=10)
    if T > 30.6:
        arrow(ctx, 650, 840, 360, 1160, pop(lt, 30.6 - 28.67), rgb=BORDER, w=14)
    ctx.restore()
    label(ctx, "HEADLIGHTS", 300, 330, pop(lt, 30.23 - 28.67), rgb=WHITE, size=50)
    if T > 31.24:
        label(ctx, "BOUNCED BACK", W / 2, 470, pop(lt, 31.24 - 28.67), rgb=YELLOW, size=54)


# 31.80 "So even with no power, you see the signal, and you know to stop."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 900)
    night_bg(ctx, T)
    tlight(ctx, W / 2, 820, 1.0, border=True, state="off", glow=1.0)
    ctx.restore()
    label(ctx, "NO POWER", W / 2, 300, pop(lt, 32.49 - 31.80), rgb=RED, size=56)
    if T > 34.80:
        stamp(ctx, "STOP", W / 2, 1290, (T - 34.80) / 0.25, col=RED, size=110)


# 35.17 "Like the reflectors on a bike."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    night_bg(ctx, T)
    icon(ctx, "🚲", 600, 960, 520, 1.0)
    g = 0.6 + 0.4 * math.sin(T * 8)
    circle(ctx, 360, 900, 70 * g + 20); fill(ctx, (1.0, 0.2, 0.15), 0.35)
    circle(ctx, 360, 900, 34); fill_ink(ctx, (1.0, 0.25, 0.15), 4)
    ctx.restore()
    label(ctx, "BIKE REFLECTOR", W / 2, 330, pop(lt, 35.39 - 35.17), rgb=YELLOW, size=54)


# 36.44 "In other words, the stripes weren't decoration. They were a backup."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    night_bg(ctx, T)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    tlight(ctx, W / 2, 900, 1.0, border=True, state="off", glow=1.0 if T > 39.13 else 0.3)
    ctx.restore()
    if T < 38.80:
        stamp(ctx, "DECORATION?", W / 2, 330, (T - 37.85) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "A BACKUP", W / 2, 330, (T - 39.13) / 0.25, col=OKG, size=115)


# 39.67 "That's why traffic lights have a yellow border."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    day_bg(ctx, T)
    pole(ctx, 980, 420, 1350, arm_to=540)
    tlight(ctx, 540, 820, 0.8, border=True, state="g")
    if T > 41.14:
        thumb_circle(ctx, 540, 820, 190, 330)
    ctx.restore()
    label(ctx, "YOUR TRAFFIC LIGHTS", W / 2, 300, pop(lt, 40.23 - 39.67), rgb=YELLOW, size=52)


# 41.67 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.31, e2), (4.82, e3), (7.86, e4), (9.25, e5), (12.96, e6), (14.23, e7), (22.08, e8),
           (25.02, e9), (28.67, e10), (31.80, e11), (35.17, e12), (36.44, e13), (39.67, e14), (41.67, e15)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.5, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.25, "whoosh"), (3.76, "pop"), (4.8, "whoosh"), (5.87, "tick"), (6.29, "drum"), (7.8, "whoosh"),
       (8.24, "squish"), (8.59, "squish"), (8.94, "squish"), (9.2, "whoosh"), (10.22, "pop"), (11.69, "pop"),
       (12.9, "whoosh"), (13.48, "crack"), (14.2, "whoosh"), (14.85, "thud"), (16.08, "tick"), (16.68, "tick"),
       (17.61, "drum"), (19.14, "tick"), (20.14, "crack"), (22.0, "whoosh"), (23.75, "ding"), (25.0, "whoosh"),
       (27.09, "thud"), (28.6, "whoosh"), (29.6, "rise"), (31.24, "ding"), (31.75, "whoosh"), (34.80, "thud"),
       (35.1, "whoosh"), (35.39, "pop"), (37.85, "thud"), (39.13, "thud"), (39.6, "whoosh"), (41.14, "pop"),
       (41.62, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    night_bg(ctx, 0.0, floor_y=1600)
    tlight(ctx, W / 2, 1020, 1.05, border=True, state="off", glow=1.0)
    thumb_arrow(ctx, 120, 620, W / 2 - 230, 760)
    ctx.restore()
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY THE", ("YELLOW BORDER?", WHITE)], y=260, size=140)
