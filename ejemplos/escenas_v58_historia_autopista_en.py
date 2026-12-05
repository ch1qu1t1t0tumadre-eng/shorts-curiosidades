"""v58 (EN) formato «historia»: por qué el borde de la autopista tiene surcos (bandas sonoras / rumble strips)
(un conductor cansado no nota una deriva lenta; al pisar los surcos el coche vibra y ruge, y las manos y los oídos
despiertan antes que los ojos: avisa antes de salirse de la carretera)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.76, 37.78)   # "You see" -> "under your wheels."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ASPH = (0.30, 0.30, 0.35)
GRASS = (0.40, 0.66, 0.36)
CARC = (0.95, 0.65, 0.20)


def road_v(ctx, x0, x1, y0=-300, y1=2300, grooves=True, n_gro=99, night=0.0, scroll=0.0):
    """Carretera vista desde arriba en vertical: carril entre x0 y x1; arcén con surcos a la derecha."""
    ctx.rectangle(-300, y0, W + 600, y1 - y0); fill(ctx, mix(GRASS, (0.10, 0.18, 0.15), night))
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); fill_ink(ctx, mix(ASPH, (0.12, 0.12, 0.16), night), 5)
    # línea central discontinua
    for k in range(-2, 16):
        yy = k * 180 + (scroll % 180)
        ctx.rectangle(x0 + 30, yy, 18, 100); fill(ctx, (1.0, 0.85, 0.2))
    # línea blanca del borde
    ctx.rectangle(x1 - 150, y0, 14, y1 - y0); fill(ctx, WHITE)
    # surcos en el arcén
    if grooves:
        k = 0
        for j in range(-4, 40):
            yy = j * 60 + (scroll % 60)
            if yy < y0 or yy > y1:
                continue
            k += 1
            if k > n_gro:
                break
            rrect(ctx, x1 - 120, yy, 100, 26, 10); fill(ctx, (0.12, 0.12, 0.15))


def car_top(ctx, x, y, s, rot=0.0, col=CARC):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 10, 110, 190, 0.35)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rrect(ctx, sx * 95 - 18, sy * 110 - 40, 36, 80, 12); fill_ink(ctx, (0.12, 0.12, 0.14), 3)
    rrect(ctx, -90, -190, 180, 380, 60); fill_ink(ctx, col, 5)
    rrect(ctx, -70, -110, 140, 70, 18); fill(ctx, (0.65, 0.82, 1.0))
    rrect(ctx, -70, 70, 140, 55, 18); fill(ctx, (0.65, 0.82, 1.0))
    ctx.restore()


def grinder(ctx, x, y, s, T):
    """Cortadora de surcos (disco que gira)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -60, 140, 90, 18); fill_ink(ctx, (0.95, 0.70, 0.15), 5)
    circle(ctx, 0, 40, 60); fill_ink(ctx, (0.75, 0.76, 0.80), 5)
    a = T * 20
    for k in range(6):
        ctx.move_to(0, 40); ctx.line_to(55 * math.cos(a + k), 40 + 55 * math.sin(a + k)); stroke(ctx, INKC, 4)
    ctx.move_to(0, -60); ctx.line_to(0, -200); stroke(ctx, INKC, 14); ctx.move_to(0, -60); ctx.line_to(0, -200); stroke(ctx, (0.6, 0.6, 0.65), 9)
    ctx.move_to(-60, -200); ctx.line_to(60, -200); stroke(ctx, INKC, 16)
    ctx.restore()


def dust(ctx, x, y, T, n=12, a=1.0):
    for j in range(n):
        q = (T * 1.8 + j / n) % 1.0
        circle(ctx, x - 40 + 160 * q * math.cos(j * 2.1), y - 200 * q, 14 + 30 * q); fill(ctx, (0.85, 0.82, 0.78), a * 0.8 * (1 - q))


def brrr(ctx, x, y, a=1.0, size=70):
    text(ctx, "BRRRR!", x, y, size, YELLOW, a=a)


def face(ctx, x, y, s, eyes=1.0, yawn=0.0):
    """Cara grande de conductor: eyes 1 = abiertos, 0 = cerrados."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    circle(ctx, 0, 0, 200); fill_ink(ctx, SKIN, 6)
    ctx.move_to(-180, -90); ctx.curve_to(-160, -230, 160, -230, 180, -90); ctx.line_to(180, -120); ctx.curve_to(100, -170, -100, -170, -180, -120)
    fill(ctx, HAIR)
    for sx in (-1, 1):
        if eyes > 0.15:
            ellipse(ctx, sx * 70, -20, 40, 40 * eyes); fill_ink(ctx, WHITE, 4)
            circle(ctx, sx * 70, -20, 16 * min(1, eyes + 0.3)); fill(ctx, INKC)
        else:
            ctx.move_to(sx * 70 - 40, -15); ctx.curve_to(sx * 70 - 20, 5, sx * 70 + 20, 5, sx * 70 + 40, -15); stroke(ctx, INKC, 8)
    if yawn > 0:
        ellipse(ctx, 0, 90, 50, 30 + 40 * yawn); fill_ink(ctx, (0.45, 0.10, 0.12), 4)
    else:
        ctx.move_to(-50, 90); ctx.line_to(50, 90); stroke(ctx, INKC, 8)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico corta surcos en el arcén con una cortadora (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    road_v(ctx, 60, 760, grooves=True)
    ph = 1 - abs((T * 0.9) % 2 - 1)
    gy = 1250 - 500 * ph
    # surco recién cortado bajo la cortadora (brilla)
    rrect(ctx, 760 - 120, gy + 20, 100, 26, 10); fill(ctx, (1.0, 0.6, 0.2), 0.7)
    grinder(ctx, 690, gy, 1.2, T)
    dust(ctx, 690, gy + 40, T)
    worker(ctx, 900, gy - 330, 1.0, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7)
    ctx.restore()


# 0.03 "This guy cut grooves into the edge of his brand-new highway on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con surcos el coche vibra y vuelve ✓ / sin surcos se va a la hierba ✗
        q = clamp((T - 1.7) / 2.0)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        ctx.rectangle(-300, -300, W + 600, 2600); fill(ctx, GRASS)
        ctx.rectangle(40, 500, 440, 1000); fill_ink(ctx, ASPH, 5)
        for j in range(15):
            rrect(ctx, 380, 520 + j * 64, 80, 24, 10); fill(ctx, (0.12, 0.12, 0.15))
        ctx.rectangle(600, 500, 440, 1000); fill_ink(ctx, ASPH, 5)
        car_top(ctx, 360 + 8 * math.sin(T * 60), 1050, 0.7)
        brrr(ctx, 260, 820, size=56)
        car_top(ctx, 760 + 320 * q, 1050, 0.7, rot=0.25 * q)
        ctx.restore()
        check(ctx, 260, 640, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 820, 640, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DOES THE ROAD", ("GO BRRRR?", WHITE)], T, t_fin=2.8, size=100)


# 3.95 "See, two crews are racing to build the smoothest road in the state."
def truck(ctx, x, y, s, col, label_txt):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 90, 220, 20, 0.35)
    rrect(ctx, -220, -160, 300, 220, 16); fill_ink(ctx, col, 5)
    rrect(ctx, 90, -110, 140, 170, 16); fill_ink(ctx, mix(col, WHITE, 0.2), 5)
    rrect(ctx, 120, -90, 80, 60, 8); fill(ctx, (0.75, 0.88, 1.0))
    for sx in (-130, 0, 160):
        circle(ctx, sx, 70, 42); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
    text(ctx, label_txt, -70, -60, 44, WHITE, shadow=False)
    ctx.restore()


def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1150, P, col=GRASS)
    ctx.rectangle(-200, 1150, W + 400, 200); fill_ink(ctx, ASPH, 5)
    truck(ctx, 280, 1050, 0.8, KID, "KID")
    truck(ctx, 800, 1050, 0.8, RIV, "RIVAL")
    ctx.restore()
    label(ctx, "SMOOTHEST ROAD", W / 2, 300, pop(lt, 5.89 - 3.95), rgb=YELLOW, size=56)


# 7.16 "His boss sees the grooves. Kid, you're ruining the asphalt."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    road_v(ctx, 260, 960, grooves=True)
    if T > 8.01:
        thumb_circle(ctx, 890, 900, 110, 260)
    ctx.restore()
    worker(ctx, 150, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 8.01 else "normal", look=1)
    label(ctx, "BOSS", 150, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE RUINING THE ASPHALT!", W / 2, 330, pop(lt, 8.66 - 7.16), size=42)


# 10.37 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    n = 6 + int(clamp((T - 10.4) / 1.2) * 20)
    road_v(ctx, 60, 760, grooves=True, n_gro=n)
    gy = -240 + 60 * (n + 4)
    grinder(ctx, 690, min(gy, 1500), 1.0, T)
    dust(ctx, 690, min(gy, 1500) + 40, T)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.64 "The other crew paves the edges perfectly smooth. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    road_v(ctx, 60, 760, grooves=False)
    for k in range(3):   # brillos de asfalto liso
        yy = 600 + 280 * k
        ctx.move_to(640, yy - 30); ctx.line_to(640, yy + 30); stroke(ctx, WHITE, 5, 0.7)
        ctx.move_to(610, yy); ctx.line_to(670, yy); stroke(ctx, WHITE, 5, 0.7)
    worker(ctx, 900, 760, 0.8, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz")
    if T > 14.09:
        for k in range(3):
            icon(ctx, "❤️", 300 + k * 230, 1220, 100, pop(lt, 14.15 - 11.64 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECTLY SMOOTH", W / 2, 440, pop(lt, 13.07 - 11.64), rgb=YELLOW, size=50)


# 15.28 "Then the night drivers come. Mile one, a driver yawns. Mile fifty, his eyes close for a second.
#        By three in the morning, cars are drifting quietly off the smooth road."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 16.53 else (1 if T < 18.17 else (2 if T < 20.40 else 3))
    ctx.set_source_rgb(0.08, 0.10, 0.22); ctx.paint()
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    if stage in (1, 2):
        face(ctx, W / 2, 900, 1.5, eyes=1.0 if stage == 1 else max(0.0, 1 - (T - 18.9) / 0.4),
             yawn=(0.5 + 0.5 * math.sin(T * 3)) if stage == 1 else 0.0)
        if stage == 2 and T > 19.3:
            text(ctx, "Z z z", 820, 620, 70, (0.75, 0.85, 1.0))
    else:
        road_v(ctx, 60, 760, grooves=False, night=1.0, scroll=T * 400)
        if stage == 0:
            car_top(ctx, 420, 1050, 0.9)
            for sx in (-1, 1):   # faros
                ctx.move_to(420 + sx * 50, 1050 - 170); ctx.line_to(420 + sx * 120, 600); ctx.line_to(420 + sx * 10, 600); ctx.close_path(); fill(ctx, (1, 0.95, 0.6), 0.25)
        else:
            q = clamp((T - 20.5) / 2.5)
            car_top(ctx, 420 + 520 * q, 1050, 0.9, rot=0.35 * q)
            text(ctx, "Z z z", 420 + 520 * q, 820, 60, (0.75, 0.85, 1.0))
            arrow(ctx, 450, 1300, 900, 1150, pop(lt, 20.6 - 15.28), rgb=RED, w=12, dashed=True)
    ctx.restore()
    step = ("NIGHT", "MI 1", "MI 50", "3 AM")[stage]
    cal(ctx, W / 2, 330, 0.7, "SMOOTH ROAD", step, col=RED)


# 23.78 "His boss checks the kid's highway. A loud rumble. A shake. Eyes wide open."
def e7(ctx, lt, dur, T):
    ctx.set_source_rgb(0.08, 0.10, 0.22); ctx.paint()
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    if T < 26.74:
        road_v(ctx, 60, 760, grooves=True, night=1.0, scroll=T * 400)
        sh = 10 * math.sin(T * 70) if T > 25.31 else 0.0
        car_top(ctx, 640 + sh, 1050, 0.9)
        if T > 25.31:
            brrr(ctx, 520, 780, a=pop(lt, 25.4 - 23.78), size=90)
    else:
        face(ctx, W / 2, 900, 1.5, eyes=1.3)
        for k in range(4):
            a = k * 1.57 + 0.6
            ctx.move_to(W / 2 + 330 * math.cos(a), 900 + 330 * math.sin(a)); ctx.line_to(W / 2 + 400 * math.cos(a), 900 + 400 * math.sin(a))
            stroke(ctx, YELLOW, 10)
    ctx.restore()
    label(ctx, "THE KID'S HIGHWAY", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T < 26.74:
        label(ctx, "RUMBLE", 300, 470, pop(lt, 25.73 - 23.78), rgb=OKG, size=50)
        label(ctx, "SHAKE", 780, 470, pop(lt, 26.61 - 23.78), rgb=OKG, size=50)
    else:
        label(ctx, "EYES OPEN", W / 2, 1250, pop(lt, 27.18 - 23.78), rgb=OKG, size=56)


# 27.76 "You see, a tired driver never notices a slow drift. But tires hitting grooves make the whole car
#        shake and roar, and your hands and ears wake up before your eyes do."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    if T < 30.73:
        ctx.save(); ctx.translate(0, 0)
        road_v(ctx, 160, 860, grooves=False, y0=500, y1=1350)
        ctx.restore()
        q = clamp((T - 28.3) / 2.4)
        car_top(ctx, 420 + 260 * q, 950, 0.7, rot=0.12 * q)
        arrow(ctx, 420, 1300, 760, 1100, pop(lt, 29.82 - 27.76), rgb=YELLOW, w=12, dashed=True)
        label(ctx, "SLOW DRIFT", W / 2, 330, pop(lt, 30.23 - 27.76), rgb=YELLOW, size=58)
    else:
        # neumático gigante sobre los surcos
        ctx.rectangle(80, 1100, 920, 120); fill_ink(ctx, ASPH, 5)
        for j in range(9):
            ctx.rectangle(110 + j * 100, 1100, 50, 40); fill(ctx, (0.08, 0.08, 0.10))
        sh = 12 * math.sin(T * 60)
        circle(ctx, W / 2 + sh, 900, 200); fill_ink(ctx, (0.14, 0.14, 0.16), 6)
        circle(ctx, W / 2 + sh, 900, 90); fill_ink(ctx, (0.75, 0.76, 0.80), 5)
        for k in range(3):
            ctx.arc(W / 2, 900, 240 + 40 * k, -2.6, -0.5); stroke(ctx, YELLOW, 8, 0.8 - 0.2 * k)
        label(ctx, "SHAKE + ROAR", W / 2, 330, pop(lt, 32.91 - 27.76), rgb=YELLOW, size=58)
        if T > 34.07:
            icon(ctx, "🖐️", 230, 620, 170, pop(lt, 34.29 - 27.76))
            icon(ctx, "👂", 850, 620, 170, pop(lt, 34.58 - 27.76))
            label(ctx, "WAKE UP FIRST", W / 2, 1300, pop(lt, 34.80 - 27.76), rgb=OKG, size=50)


# 36.08 "Like an alarm clock under your wheels."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    ctx.rectangle(80, 1150, 920, 80); fill_ink(ctx, ASPH, 5)
    icon(ctx, "⏰", W / 2 + 10 * math.sin(T * 40), 980, 300, pop(lt, 0.1), rot=0.08 * math.sin(T * 30))
    for sx in (-1, 1):
        circle(ctx, W / 2 + sx * 260, 1080, 90); fill_ink(ctx, (0.14, 0.14, 0.16), 5)
    label(ctx, "ALARM CLOCK", W / 2, 330, pop(lt, 36.30 - 36.08), rgb=YELLOW, size=58)


# 37.78 "In other words, the grooves weren't damage. They were a wake-up call."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    road_v(ctx, 60, 760, grooves=True)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    ctx.restore()
    if T < 40.2:
        stamp(ctx, "DAMAGE?", W / 2, 330, (T - 39.38) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "WAKE-UP CALL", W / 2, 330, (T - 40.46) / 0.25, col=OKG, size=96)


# 41.04 "That's why the edge of your highway goes brrrr."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    road_v(ctx, 60, 760, grooves=True, scroll=T * 300)
    sh = 8 * math.sin(T * 60) if T > 42.6 else 0.0
    car_top(ctx, 640 + sh, 1050, 0.85, col=(0.35, 0.55, 0.95))
    ctx.restore()
    label(ctx, "YOUR HIGHWAY", W / 2, 300, pop(lt, 41.85 - 41.04), rgb=YELLOW, size=54)
    if T > 42.6:
        brrr(ctx, 520, 760, a=pop(lt, 42.7 - 41.04), size=100)


# 43.42 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.95, e2), (7.16, e3), (10.37, e4), (11.64, e5), (15.28, e6), (23.78, e7), (27.76, e8),
           (36.08, e9), (37.78, e10), (41.04, e11), (43.42, e12)]

SFX = [(0.2, "squish"), (1.0, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.9, "whoosh"), (5.89, "pop"),
       (8.01, "tick"), (8.66, "drum"), (10.6, "squish"), (11.1, "squish"), (11.6, "whoosh"), (13.07, "pop"), (14.15, "pop"),
       (15.25, "whoosh"), (16.53, "pop"), (18.17, "tick"), (20.40, "thud"), (23.75, "whoosh"), (25.4, "crack"),
       (26.61, "thud"), (27.18, "ding"), (27.7, "whoosh"), (30.23, "tick"), (30.73, "crack"), (34.29, "pop"),
       (34.58, "pop"), (36.05, "whoosh"), (36.4, "bell"), (37.75, "thud"), (39.38, "thud"), (40.46, "thud"),
       (41.0, "whoosh"), (42.7, "crack"), (43.4, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    road_v(ctx, 60, 760, grooves=True)
    car_top(ctx, 430, 1250, 1.0)
    thumb_circle(ctx, 700, 1000, 120, 320)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THESE", ("GROOVES?", WHITE)], y=260, size=165)
