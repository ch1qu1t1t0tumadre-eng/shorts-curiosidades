"""v99 (EN) formato «historia»: por qué las cremas llevan un tarrito abierto con «12M» (símbolo PAO, period after opening).
El número dice cuántos meses se puede usar el producto DESPUÉS de abrirlo: al abrirlo entran microbios (dedos, aire) y
los conservantes se van agotando. Fuentes: Directiva europea de cosméticos 76/768/EEC, anexo VIIIa (mod. 2003/15/EC)
(Wikipedia «Period-after-opening symbol»); FDA «Cosmetics Safety Q&A: Shelf Life» (dedos = bacterias y hongos,
los conservantes se degradan; rímel 2–4 meses; infecciones de ojo)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(26.51, 32.74)   # "You see" -> "...carton."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
WALL = (0.96, 0.88, 0.80)
CREAM = (0.98, 0.96, 0.90)
BODY = (0.62, 0.82, 0.95)
GERM = (0.45, 0.75, 0.25)
SKIN = (0.98, 0.84, 0.70)


def vanity_bg(ctx, wall=WALL, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-260, W + 300, 90):   # papel de rayas suaves
        ctx.rectangle(x, -300, 40, floor_y + 300); fill(ctx, mix(wall, WHITE, 0.35))
    ctx.rectangle(-300, floor_y - 40, W + 600, 60); fill_ink(ctx, (0.85, 0.80, 0.76), 5)
    ctx.rectangle(-300, floor_y + 20, W + 600, 1200); fill_ink(ctx, (0.70, 0.55, 0.45), 5)


def pao(ctx, x, y, s, n="12M", a=1.0, col=INKC):
    """Símbolo del tarrito abierto con el número de meses. (x, y) = centro del tarro."""
    if a <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    # tapa abierta (inclinada)
    ctx.save(); ctx.translate(-60, -55); ctx.rotate(-0.55)
    rrect(ctx, -10, -26, 130, 26, 8); fill(ctx, WHITE); ctx.set_line_width(7); rrect(ctx, -10, -26, 130, 26, 8); ctx.set_source_rgb(*col); ctx.stroke()
    ctx.restore()
    # tarro
    ctx.move_to(-70, -40); ctx.line_to(70, -40); ctx.line_to(62, 60); ctx.line_to(-62, 60); ctx.close_path()
    fill(ctx, WHITE); ctx.move_to(-70, -40); ctx.line_to(70, -40); ctx.line_to(62, 60); ctx.line_to(-62, 60); ctx.close_path()
    ctx.set_line_width(7); ctx.set_source_rgb(*col); ctx.stroke()
    text(ctx, n, 0, 12, 52, col, shadow=False)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def bottle(ctx, x, y, s, jar=1.0, col=BODY, n="12M", germs=0.0, rot=0.0, shine=0.0, T=0.0, cap_open=0.0):
    """Bote de crema con dosificador. (x, y) = centro de la etiqueta. jar 0..1 = tarrito dibujado."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    # cuerpo
    rrect(ctx, -170, -300, 340, 620, 70); fill_ink(ctx, col, 6)
    ctx.rectangle(-150, -260, 40, 520); fill(ctx, mix(col, WHITE, 0.45), 0.6)
    # cuello + dosificador
    rrect(ctx, -60, -360, 120, 70, 14); fill_ink(ctx, (0.92, 0.92, 0.95), 5)
    ctx.save(); ctx.translate(0, -360); ctx.rotate(-1.2 * cap_open)
    rrect(ctx, -30, -90, 60, 90, 12); fill_ink(ctx, (0.92, 0.92, 0.95), 5)
    rrect(ctx, -30, -120, 160, 40, 14); fill_ink(ctx, (0.92, 0.92, 0.95), 5)
    ctx.restore()
    # etiqueta
    rrect(ctx, -130, -150, 260, 330, 30); fill_ink(ctx, CREAM, 5)
    text(ctx, "LOTION", 0, -95, 54, (0.25, 0.30, 0.45), shadow=False)
    for k in range(3):
        rrect(ctx, -90, -40 + 26 * k, 180 - 40 * k, 12, 6); fill(ctx, mix(CREAM, INKC, 0.25))
    pao(ctx, 0, 110, 0.85, n, a=jar)
    if germs > 0:
        for k in range(9):
            gx = -110 + 220 * ((k * 0.37) % 1.0); gy = -230 + 480 * ((k * 0.61) % 1.0)
            r = 26 * germs * (0.7 + 0.3 * math.sin(T * 5 + k))
            circle(ctx, gx, gy, r); fill_ink(ctx, GERM, 3, a=germs)
            for e in range(2):
                circle(ctx, gx - 8 + 16 * e, gy - 4, r * 0.22); fill(ctx, INKC, germs)
    if shine > 0:
        icon(ctx, "✨", 150, -260, 120 * shine, 1.0)
    ctx.restore()


def marker(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, 0, -26, 300, 52, 20); fill_ink(ctx, (0.20, 0.22, 0.28), 5)
    rrect(ctx, 230, -30, 90, 60, 20); fill_ink(ctx, (0.30, 0.45, 0.90), 5)
    ctx.move_to(0, -18); ctx.line_to(-50, 0); ctx.line_to(0, 18); ctx.close_path(); fill_ink(ctx, INKC, 3)
    ctx.restore()


def girl(ctx, x, y, s, T, mood="normal", swell=0.0, k=4):
    # melena detrás
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -80, -60, 160, 170, 60); fill_ink(ctx, (0.45, 0.30, 0.18), 4)
    ctx.restore()
    worker(ctx, x, y, s, T, col=(0.85, 0.45, 0.70), k=k, hat_kind="none", mood=mood)
    if swell > 0:
        ctx.save(); ctx.translate(x + 22 * s, y - 2 * s); ctx.scale(s, s)
        circle(ctx, 0, 0, 26 * swell); fill_ink(ctx, (0.95, 0.45, 0.45), 3)
        ctx.move_to(-16 * swell, 0); ctx.line_to(16 * swell, 0); stroke(ctx, INKC, 4)
        ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    ctx.rectangle(120, -760, 70, 220); fill_ink(ctx, (0.70, 0.68, 0.66), 4)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico dibuja con un rotulador gigante el tarrito en un bote de crema enorme (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    vanity_bg(ctx)
    bottle(ctx, 430, 760, 1.35, jar=1.0)
    ph = math.sin(T * 8)
    jx, jy = 430, 760 + 1.35 * 110
    marker(ctx, jx + 70 + 50 * ph, jy - 40 + 25 * math.cos(T * 8), 1.0, rot=-0.5)
    worker(ctx, 900, 1030, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7 + 0.3 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy drew a tiny jar on every lotion bottle on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con tarrito sabes cuándo tirarla ✓ / sin tarrito, ni idea ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        vanity_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        bottle(ctx, 270, 800, 0.72, jar=1.0)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        bottle(ctx, 810, 800, 0.72, jar=0.0, col=(0.95, 0.75, 0.80), germs=1.0, T=T)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 470, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 470, 1.2, pop(lt, 2.00), ok=False)
        label(ctx, "TOSS IT ON TIME", 270, 1290, pop(lt, 1.80), rgb=OKG, size=40)
        label(ctx, "GERMS", 810, 1290, pop(lt, 2.00), rgb=RED, size=54)
    gancho(ctx, ["WHY THE TINY JAR", ("ON YOUR LOTION?", WHITE)], T, t_fin=2.8, size=88)


# 3.67 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S LOTION")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL LOTION")
    ctx.restore()
    label(ctx, "BEST LOTION", W / 2, 300, pop(lt, 4.24 - 3.67), rgb=YELLOW, size=58)


# 5.18 "His boss sees the jar. Kid, nobody reads doodles."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    vanity_bg(ctx)
    bottle(ctx, 660, 800, 0.85, jar=1.0)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.11 else "normal", look=1)
    if T > 6.11:
        thumb_circle(ctx, 660, 800 + 0.85 * 110, 120, 105)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOBODY READS DOODLES!", W / 2, 330, pop(lt, 6.50 - 5.18), size=48)


# 8.19 "But the kid keeps drawing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    vanity_bg(ctx)
    for k in range(3):
        j = clamp((T - (8.45 + 0.3 * k)) / 0.2)
        bottle(ctx, 200 + k * 230, 800, 0.42, jar=j)
    worker(ctx, 900, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.50 "The other company makes clean, perfect labels. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    vanity_bg(ctx, wall=(0.95, 0.86, 0.86))
    tw = 0.5 + 0.5 * math.sin(T * 6)
    bottle(ctx, 440, 800, 0.85, jar=0.0, col=(0.95, 0.75, 0.80), shine=0.8 + 0.3 * tw)
    worker(ctx, 900, 980, 0.65, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 11.92:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 11.92 - 9.50 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL LOTION", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "CLEAN LABEL", W / 2, 420, pop(lt, 10.62 - 9.50), rgb=YELLOW, size=56)


# 12.83 "Then the families open them up."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    vanity_bg(ctx, wall=(0.95, 0.86, 0.86))
    op = clamp((T - 13.6) / 0.4)
    bottle(ctx, 540, 820, 0.9, jar=0.0, col=(0.95, 0.75, 0.80), cap_open=op)
    ctx.restore()
    label(ctx, "OPENED", W / 2, 1290, pop(lt, 13.94 - 12.83), rgb=YELLOW, size=62)


# 14.24 "Week one, fresh and soft. Month six, it smells a little funny. By month eighteen, a girl rubs old cream
#        around her eyes, and one eye swells shut."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.74 else (1 if T < 17.74 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    vanity_bg(ctx, wall=(0.95, 0.86, 0.86))
    if stage < 2:
        g = 0.0 if stage == 0 else 0.6
        bottle(ctx, 360, 820, 0.75, jar=0.0, col=(0.95, 0.75, 0.80), germs=g, T=T, cap_open=1.0)
        girl(ctx, 820, 820, 0.75, T, mood="feliz" if stage == 0 else "triste")
        if stage == 1:
            for k in range(3):   # olor
                xx = 360 + 60 * (k - 1)
                ctx.move_to(xx, 520)
                for j in range(6):
                    ctx.line_to(xx + 18 * math.sin(T * 6 + j + k), 520 - 30 * j)
                stroke(ctx, GERM, 8)
    else:
        sw = clamp((T - 21.48) / 0.4)
        girl(ctx, W / 2, 760, 1.6, T, mood="shock" if sw > 0 else "normal", swell=sw)
        # dedo con crema junto al ojo
        hx, hy = W / 2 + 140 + 15 * math.sin(T * 6), 740
        rrect(ctx, hx, hy, 140, 46, 22); fill_ink(ctx, SKIN, 4)
        circle(ctx, hx + 10, hy + 6, 22); fill_ink(ctx, CREAM, 3)
        bottle(ctx, 200, 1130, 0.38, jar=0.0, col=(0.95, 0.75, 0.80), germs=1.0, T=T, cap_open=1.0)
    ctx.restore()
    step = ("WEEK 1", "MONTH 6", "MONTH 18")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S LOTION", step, col=RED)
    if stage == 0 and T > 14.70:
        label(ctx, "FRESH", W / 2, 1290, pop(lt, 14.70 - 14.24), rgb=OKG, size=58)
    if stage == 1 and T > 16.74:
        label(ctx, "SMELLS FUNNY", W / 2, 1290, pop(lt, 16.74 - 14.24), rgb=RED, size=56)
    if stage == 2 and T > 21.48:
        label(ctx, "EYE SWELLS SHUT!", W / 2, 1290, pop(lt, 21.48 - 14.24), rgb=RED, size=56)


# 22.23 "His boss checks the kid's bottles. The jar says twelve M. Twelve months, then toss it."
def e8(ctx, lt, dur, T):
    ctx.save()
    z = keyframes(lt, [(0, 1.0), (23.97 - 22.23, 1.0), (24.6 - 22.23, 1.55), (dur, 1.6)])
    camera(ctx, z, 430, 800 + 0.9 * 110)
    vanity_bg(ctx)
    tossed = clamp((T - 26.11) / 0.35)
    bottle(ctx, 430 + 300 * tossed, 800 + 200 * tossed, 0.9, jar=1.0, rot=0.6 * tossed)
    worker(ctx, 900, 600, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="feliz" if T > 24.53 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S LOTION", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if 24.53 < T < 25.23:
        label(ctx, "12M", W / 2, 1290, pop(lt, 24.53 - 22.23), rgb=YELLOW, size=70)
    if T > 25.23:
        label(ctx, "12 MONTHS → TOSS", W / 2, 1290, pop(lt, 25.23 - 22.23), rgb=OKG, size=56)


# 26.51 "You see, every time you open it, your fingers sneak germs inside, and the preservatives slowly wear out."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    # tarro de crema en corte
    ctx.save(); ctx.translate(W / 2, 880)
    rrect(ctx, -300, -160, 600, 360, 50); fill_ink(ctx, (0.85, 0.88, 0.95), 6)
    rrect(ctx, -270, -120, 540, 300, 40); fill(ctx, CREAM)
    g = clamp((T - 28.40) / 1.2)
    for k in range(10):
        gx = -230 + 460 * ((k * 0.37) % 1.0); gy = -80 + 220 * ((k * 0.61) % 1.0)
        circle(ctx, gx, gy, 22 * g * (0.8 + 0.2 * math.sin(T * 5 + k))); fill_ink(ctx, GERM, 3, a=g)
    pr = 1.0 - clamp((T - 29.69) / 1.3)   # escudos de conservante que se apagan
    for k in range(7):   # conservantes (puntos azules) que se agotan
        gx = -200 + 400 * ((k * 0.53 + 0.1) % 1.0); gy = -60 + 200 * ((k * 0.29 + 0.2) % 1.0)
        circle(ctx, gx, gy, 20); fill_ink(ctx, (0.25, 0.55, 0.95), 3, a=pr)
    ctx.restore()
    # dedo que entra
    fx = W / 2 + 60; fy = 520 + 160 * clamp((T - 27.6) / 0.5) - 160 * clamp((T - 28.9) / 0.5)
    rrect(ctx, fx - 35, fy - 380, 70, 380, 34); fill_ink(ctx, SKIN, 5)
    ctx.restore()
    if T > 28.02 and T < 29.69:
        label(ctx, "GERMS IN", W / 2, 330, pop(lt, 28.02 - 26.51), rgb=RED, size=60)
    if T > 29.69:
        label(ctx, "PRESERVATIVES FADE", W / 2, 330, pop(lt, 29.69 - 26.51), rgb=YELLOW, size=54)


# 31.36 "Like milk after you open the carton."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.save(); ctx.translate(W / 2, 880)
    ctx.rectangle(-170, -200, 340, 420); fill_ink(ctx, WHITE, 6)
    op = clamp((T - 32.0) / 0.3)
    ctx.move_to(-170, -200); ctx.line_to(0, -330 + 60 * op); ctx.line_to(170, -200); ctx.close_path(); fill_ink(ctx, (0.92, 0.94, 1.0), 6)
    ctx.rectangle(-170, -40, 340, 120); fill(ctx, (0.30, 0.55, 0.90))
    text(ctx, "MILK", 0, 20, 80, WHITE, shadow=False)
    ctx.restore()
    ctx.restore()
    label(ctx, "OPEN = CLOCK STARTS", W / 2, 330, pop(lt, 31.46 - 31.36), rgb=YELLOW, size=50)


# 32.74 "In other words, the jar wasn't a doodle. It was a countdown."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    vanity_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    bottle(ctx, W / 2, 820, 0.95, jar=1.0)
    if T > 35.23:
        icon(ctx, "⏳", W / 2 + 280, 1150, 150, pop(lt, 35.23 - 32.74))
    ctx.restore()
    if T < 35.23:
        stamp(ctx, "A DOODLE?", W / 2, 330, (T - 34.50) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "A COUNTDOWN", W / 2, 330, (T - 35.23) / 0.25, col=OKG, size=110)


# 35.84 "That's why your lotion has a tiny open jar."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    vanity_bg(ctx, wall=(0.88, 0.90, 0.96))
    bottle(ctx, W / 2, 800, 1.0, jar=1.0)
    if T > 37.20:
        thumb_circle(ctx, W / 2, 800 + 110, 140, 120)
    ctx.restore()
    label(ctx, "YOUR LOTION", W / 2, 300, pop(lt, 36.27 - 35.84), rgb=YELLOW, size=58)


# 37.85 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.67, e2), (5.18, e3), (8.19, e4), (9.50, e5), (12.83, e6), (14.24, e7), (22.23, e8),
           (26.51, e9), (31.36, e10), (32.74, e11), (35.84, e12), (37.85, e13)]

SFX = [(0.2, "squish"), (0.6, "squish"), (1.0, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.63, "whoosh"), (4.24, "pop"), (5.14, "whoosh"), (6.11, "tick"), (6.50, "drum"), (8.15, "whoosh"),
       (8.45, "squish"), (8.75, "squish"), (9.05, "squish"), (9.46, "whoosh"), (10.62, "pop"), (11.92, "pop"),
       (12.79, "whoosh"), (13.6, "pop"), (14.20, "whoosh"), (15.74, "tick"), (16.74, "thud"), (17.74, "tick"),
       (21.48, "drum"), (22.19, "whoosh"), (24.53, "tick"), (25.23, "ding"), (26.11, "thud"), (26.47, "whoosh"),
       (28.40, "pop"), (31.32, "whoosh"), (32.0, "pop"), (34.50, "thud"), (35.23, "thud"), (35.80, "whoosh"),
       (37.20, "pop"), (37.81, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    vanity_bg(ctx, floor_y=1600)
    bottle(ctx, W / 2, 980, 1.35, jar=1.0)
    thumb_circle(ctx, W / 2, 980 + 1.35 * 110, 190, 170)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE TINY JAR", ("ON YOUR LOTION?", WHITE)], y=260, size=120)
