"""v98 (EN) formato «historia»: por qué el papel higiénico lleva un dibujo en relieve (gofrado).
El gofrado une las capas apretándolas entre sí sin pegamento y abulta el papel (bolsillos de aire), lo que lo
hace más suave y le permite absorber mucha más agua. Fuentes: Vieira et al., BioResources 15(2) 2020,
«Embossing impact on liquid absorption of tissue papers» («providing the physical connection between the
different sheets»; bulk +87–163 %, absorción +18–72 %); Valmet «How embossing impacts toilet tissue»
(«Sheet thickness is increased», mantiene unidas las capas, más absorción)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(22.38, 33.94)   # "You see" -> "...holds nothing."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
PAPER = (0.99, 0.99, 0.97)
PAPER_D = (0.84, 0.86, 0.88)
TUBE = (0.78, 0.62, 0.42)
BATH = (0.82, 0.90, 0.92)
WATER = (0.45, 0.72, 0.98)
FINGER = (0.96, 0.78, 0.64)


def bath_bg(ctx, floor_y=1380):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, BATH)
    for y in range(-300, floor_y, 110):
        for x in range(-300 + (55 if (y // 110) % 2 else 0), W + 300, 110):
            rrect(ctx, x + 3, y + 3, 104, 104, 6); fill(ctx, mix(BATH, WHITE, 0.45))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.55, 0.62, 0.70), 5)


def emboss_dots(ctx, x0, y0, w, h, a=1.0, step=46):
    if a <= 0:
        return
    for j in range(int(h // step) + 1):
        for i in range(int(w // step) + 1):
            px = x0 + step * i + (step / 2 if j % 2 else 0)
            py = y0 + step * j
            if px > x0 + w - 8 or py > y0 + h - 8 or px < x0 + 8:
                continue
            ctx.move_to(px, py - 12); ctx.line_to(px + 12, py); ctx.line_to(px, py + 12); ctx.line_to(px - 12, py)
            ctx.close_path(); fill(ctx, PAPER_D, a)


def roll(ctx, x, y, s, emboss=1.0, hang=420, gap=0.0, hole=0.0, T=0.0):
    """Rollo en su soporte. (x, y) = centro del rollo. gap: capas separadas (0..1). hole: dedo atravesando."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # soporte
    rrect(ctx, -260, -20, 520, 40, 20); fill_ink(ctx, (0.70, 0.72, 0.78), 5)
    # cuerpo
    rrect(ctx, -200, -150, 400, 300, 40); fill_ink(ctx, PAPER, 6)
    ctx.save(); rrect(ctx, -200, -150, 400, 300, 40); ctx.clip()
    emboss_dots(ctx, -200, -140, 400, 290, emboss)
    ctx.restore()
    ellipse(ctx, 200, 0, 60, 150); fill_ink(ctx, PAPER, 6)
    ellipse(ctx, 200, 0, 26, 60); fill_ink(ctx, TUBE, 4)
    # hoja que cuelga (2 capas)
    if gap > 0:
        ctx.save(); ctx.translate(18 * gap, 12 * gap)
        rrect(ctx, -170, 120, 340, hang, 6); fill_ink(ctx, mix(PAPER, PAPER_D, 0.4), 5)
        ctx.restore()
    rrect(ctx, -170, 120, 340, hang, 6); fill_ink(ctx, PAPER, 5)
    emboss_dots(ctx, -170, 150, 340, hang - 40, emboss)
    for k in range(int(hang // 140)):
        ctx.move_to(-170, 260 + 140 * k); ctx.line_to(170, 260 + 140 * k)
        ctx.set_dash([10, 10]); stroke(ctx, PAPER_D, 3); ctx.set_dash([])
    if hole > 0:
        hy = 120 + hang * 0.55
        circle(ctx, 0, hy, 70 * hole); fill_ink(ctx, mix(BATH, WHITE, 0.2), 4)
        rrect(ctx, -45, hy - 160 * hole, 90, 170 * hole, 45); fill_ink(ctx, FINGER, 5)
        rrect(ctx, -26, hy - 155 * hole, 52, 40 * hole, 16); fill(ctx, (1.0, 0.90, 0.86))
    ctx.restore()


def press(ctx, x, y, s, down):
    """Prensa de gofrar: bloque con pinchos en rombo que baja."""
    ctx.save(); ctx.translate(x, y - 140 * (1 - down)); ctx.scale(s, s)
    ctx.rectangle(-20, -560, 40, 420); fill_ink(ctx, (0.45, 0.48, 0.55), 5)
    rrect(ctx, -200, -170, 400, 150, 16); fill_ink(ctx, (0.62, 0.64, 0.70), 6)
    for i in range(7):
        px = -170 + 56 * i
        ctx.move_to(px, -20); ctx.line_to(px + 16, 8); ctx.line_to(px + 32, -20); fill_ink(ctx, (0.85, 0.86, 0.90), 3)
    rrect(ctx, -110, -600, 220, 60, 24); fill_ink(ctx, (0.25, 0.50, 0.85), 5)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico aplasta con una prensa la hoja de un rollo gigante y le deja bultitos."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    down = 0.5 + 0.5 * math.sin(T * 6)
    roll(ctx, 430, 640, 1.35, emboss=1.0, hang=480)
    press(ctx, 430, 1120, 1.05, down)
    if down > 0.85:
        for k in range(5):
            a = k * 1.25
            ctx.move_to(430 + 230 * math.cos(a), 1140 + 60 * math.sin(a))
            ctx.line_to(430 + 290 * math.cos(a), 1140 + 80 * math.sin(a)); stroke(ctx, YELLOW, 8)
    worker(ctx, 900, 760, 0.8, T, col=KID, k=1, mood="feliz", arm=0.9, hat_kind="cap")
    ctx.restore()


# 0.03 "This guy pressed bumps into every roll of toilet paper on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.60:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con bultitos aguanta ✓ / liso, las capas se separan y el dedo atraviesa ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.60, [(0, 1.06), (dur - 1.60, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        roll(ctx, 250, 560, 0.95, emboss=1.0, hang=560)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        roll(ctx, 790, 560, 0.95, emboss=0.0, hang=560, gap=1.0, hole=clamp((T - 1.9) / 0.4))
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 400, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1250, 1.4, pop(lt, 1.75), ok=True)
        check(ctx, 810, 1250, 1.4, pop(lt, 1.95), ok=False)
    gancho(ctx, ["WHY THE", ("BUMPS?", WHITE)], T, t_fin=2.9, size=120)


# 3.68 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S COMPANY"), (800, RIV, "RIVAL COMPANY")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -520, 440, 520); fill_ink(ctx, (0.95, 0.95, 0.95), 5)
        ctx.rectangle(120, -700, 60, 200); fill_ink(ctx, (0.60, 0.60, 0.65), 4)
        rrect(ctx, -60, -170, 120, 170, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -215, -460, 430, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -420, 34, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST TOILET PAPER", W / 2, 300, pop(lt, 4.62 - 3.68), rgb=YELLOW, size=54)


# 5.09 "His boss sees the bumps. Kid, you just crushed the paper."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    roll(ctx, 680, 640, 1.0, emboss=1.0, hang=500)
    worker(ctx, 190, 900, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.02 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU JUST CRUSHED THE PAPER!", W / 2, 300, pop(lt, 6.52 - 5.09), size=46)


# 8.22 "But the kid keeps pressing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        em = clamp((T - (8.5 + 0.3 * k)) / 0.25)
        roll(ctx, 170 + 260 * k, 760, 0.55, emboss=em, hang=520)
    worker(ctx, 930, 800, 0.75, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="cap")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.61 "The other company makes it flat and smooth. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx)
    roll(ctx, 400, 600, 1.0, emboss=0.0, hang=520)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 400, 1000, 90 + 30 * tw, pop(lt, 11.46 - 9.61))
    worker(ctx, 900, 820, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="cap")
    if T > 11.70:
        for k in range(3):
            icon(ctx, "❤️", 720 + k * 120, 560, 90, pop(lt, 11.70 - 9.61 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL PAPER", W / 2, 260, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "FLAT & SMOOTH", W / 2, 380, pop(lt, 10.75 - 9.61), rgb=YELLOW, size=52)


# 12.84 "Then people start using it."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.70, 0.45))
    for k in range(3):
        house2(ctx, 200 + 340 * k, 1250, 0.75)
    for k in range(4):
        icon(ctx, "🧻", 200 + 230 * k, 700 - 40 * (k % 2), 110, pop(lt, 13.12 - 12.84 + 0.12 * k))
    ctx.restore()
    label(ctx, "IN EVERY HOME", W / 2, 300, pop(lt, 13.30 - 12.84), rgb=YELLOW, size=56)


# 13.93 "Day one, perfect. Day two, the two layers slide apart.
#        By week one, fingers poke right through, and everybody's washing their hands twice."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.01 else (1 if T < 17.05 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    gap = 0.0 if stage == 0 else (clamp((T - 16.0) / 0.6) if stage == 1 else 1.0)
    hole = 0.0 if stage < 2 else clamp((T - 18.39) / 0.4)
    if stage == 2 and T > 19.98:
        roll(ctx, 330, 620, 0.85, emboss=0.0, hang=520, gap=1.0, hole=1.0)
        # lavabo con manos
        rrect(ctx, 600, 980, 400, 120, 30); fill_ink(ctx, WHITE, 6)
        ctx.move_to(800, 980); ctx.line_to(800, 860); ctx.line_to(740, 860); stroke(ctx, (0.70, 0.72, 0.78), 22)
        for k in range(4):
            q = (T * 2 + k / 4) % 1.0
            circle(ctx, 740, 880 + 90 * q, 10); fill(ctx, WATER)
        icon(ctx, "🧼", 880, 920, 110, pop(lt, 19.98 - 13.93))
    else:
        roll(ctx, W / 2, 560, 1.15, emboss=0.0, hang=600, gap=gap, hole=hole)
    ctx.restore()
    step = ("DAY 1", "DAY 2", "WEEK 1")[stage]
    cal(ctx, W / 2, 230, 0.6, "RIVAL PAPER", step, col=RED)
    if stage == 0 and T > 14.93:
        label(ctx, "PERFECT", W / 2, 1300, pop(lt, 14.93 - 13.93), rgb=OKG, size=58)
    if stage == 1 and T > 16.43:
        label(ctx, "LAYERS SLIDE APART", W / 2, 1300, pop(lt, 16.43 - 13.93), rgb=RED, size=54)
    if stage == 2 and T > 18.39 and T < 19.98:
        label(ctx, "FINGERS POKE THROUGH", W / 2, 1300, pop(lt, 18.39 - 13.93), rgb=RED, size=52)
    if stage == 2 and T > 19.98:
        label(ctx, "WASH TWICE", W / 2, 1300, pop(lt, 19.98 - 13.93), rgb=RED, size=58)


# 21.20 "His rolls hold together."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    roll(ctx, W / 2, 560, 1.15, emboss=1.0, hang=600)
    ctx.restore()
    label(ctx, "THE KID'S ROLL", W / 2, 300, pop(lt, 0.15), rgb=(0.35, 0.60, 1.0), size=50)
    if T > 21.73:
        label(ctx, "HOLDS TOGETHER", W / 2, 1300, pop(lt, 21.73 - 21.20), rgb=OKG, size=58)


def layers(ctx, T, lock=0.0, puff=0.0, air=0.0, water=0.0, flat=False):
    """Corte de dos capas de papel. lock: se encajan; puff: abultado; air/water: bolsillos."""
    y1, y2 = 860, 1000 - 90 * lock
    amp = 0 if flat else 70 * max(lock, puff)
    for idx, (y0, col) in enumerate(((y1, PAPER), (y2, mix(PAPER, PAPER_D, 0.3)))):
        ctx.move_to(60, y0)
        for i in range(0, 961, 20):
            x = 60 + i
            ctx.line_to(x, y0 + amp * math.sin(i / 960 * 6 * 2 * math.pi))
        stroke(ctx, INKC, 30); ctx.move_to(60, y0)
        for i in range(0, 961, 20):
            x = 60 + i
            ctx.line_to(x, y0 + amp * math.sin(i / 960 * 6 * 2 * math.pi))
        stroke(ctx, col, 20)
    if air > 0 or water > 0:
        for k in range(6):
            cx = 60 + 960 * (k + 0.75) / 6
            cy = y1 - 50 * max(lock, puff) + 20
            circle(ctx, cx, cy, 34 * max(air, water)); fill(ctx, WATER if water > 0 else WHITE, 0.55 + 0.35 * water)


# 22.38 "You see, those bumps squeeze the two layers into each other, so they lock together without any glue."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    layers(ctx, T, lock=clamp((T - 23.48) / 0.8))
    ctx.restore()
    label(ctx, "TWO LAYERS", W / 2, 300, pop(lt, 23.97 - 22.38), rgb=YELLOW, size=58)
    if T > 25.46 and T < 26.20:
        label(ctx, "LOCKED", W / 2, 1300, pop(lt, 25.46 - 22.38), rgb=OKG, size=60)
    if T > 26.20:
        label(ctx, "NO GLUE", W / 2, 1300, pop(lt, 26.20 - 22.38), rgb=OKG, size=60)
        icon(ctx, "🚫", 880, 560, 120, pop(lt, 26.45 - 22.38))


# 27.12 "And every bump puffs the paper up, with tiny pockets of air that soak up way more water."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    layers(ctx, T, lock=1.0, puff=1.0, air=pop(lt, 29.35 - 27.12) if T < 30.26 else 1.0,
           water=clamp((T - 30.26) / 0.6))
    ctx.restore()
    label(ctx, "PUFFED UP", W / 2, 300, pop(lt, 27.83 - 27.12), rgb=YELLOW, size=58)
    if T > 29.35 and T < 30.26:
        label(ctx, "AIR POCKETS", W / 2, 1300, pop(lt, 29.35 - 27.12), rgb=WHITE, size=58)
    if T > 30.26:
        label(ctx, "SOAKS UP MORE", W / 2, 1300, pop(lt, 30.26 - 27.12), rgb=WATER, size=58)


# 31.52 "Like a sponge. Squash it flat, and it holds nothing."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    sq = clamp((T - 32.4) / 0.4)
    h = 360 * (1 - 0.8 * sq)
    rrect(ctx, 290, 1150 - h, 500, h, 30); fill_ink(ctx, (0.98, 0.84, 0.30), 6)
    if sq < 0.5:
        for k in range(10):
            circle(ctx, 340 + 45 * k, 1150 - h * (0.3 + 0.4 * (k % 2)), 16); fill(ctx, (0.85, 0.65, 0.15))
            circle(ctx, 340 + 45 * k, 1150 - h * (0.3 + 0.4 * (k % 2)), 10); fill(ctx, WATER, 0.9)
    else:
        for k in range(5):
            q = (T * 2 + k / 5) % 1.0
            circle(ctx, 320 + 110 * k, 1170 + 120 * q, 14); fill(ctx, WATER)
        rrect(ctx, 260, 1150 - h - 180, 560, 170, 30); fill_ink(ctx, (0.62, 0.64, 0.70), 6)
    ctx.restore()
    label(ctx, "SPONGE", W / 2, 300, pop(lt, 31.71 - 31.52), rgb=YELLOW, size=60)
    if T > 33.38:
        label(ctx, "HOLDS NOTHING", W / 2, 1300, pop(lt, 33.38 - 31.52), rgb=RED, size=58)


# 33.94 "In other words, the bumps weren't decoration. They were stitches."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    roll(ctx, W / 2, 620, 1.2, emboss=1.0, hang=520)
    ctx.restore()
    if T < 36.03:
        stamp(ctx, "DECORATION?", W / 2, 380, (T - 35.33) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "STITCHES", W / 2, 380, (T - 36.36) / 0.25, col=OKG, size=115)
        if T > 36.36:
            icon(ctx, "🪡", 900, 760, 130, pop(lt, 36.36 - 33.94))


# 37.05 "That's why your toilet paper has a pattern."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    bath_bg(ctx)
    roll(ctx, W / 2, 600, 1.3, emboss=1.0, hang=560)
    if T > 38.63:
        thumb_circle(ctx, W / 2, 1100, 230, 200)
    ctx.restore()
    label(ctx, "YOUR TOILET PAPER", W / 2, 280, pop(lt, 37.58 - 37.05), rgb=YELLOW, size=54)


# 39.08 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.68, e2), (5.09, e3), (8.22, e4), (9.61, e5), (12.84, e6), (13.93, e7), (21.20, e8),
           (22.38, e9), (27.12, e10), (31.52, e11), (33.94, e12), (37.05, e13), (39.08, e14)]

SFX = [(0.25, "thud"), (0.78, "thud"), (1.56, "whoosh"), (1.75, "ding"), (1.95, "squish"),
       (3.64, "whoosh"), (4.62, "pop"), (5.05, "whoosh"), (6.02, "tick"), (6.52, "drum"), (8.18, "whoosh"),
       (8.5, "thud"), (8.8, "thud"), (9.1, "thud"), (9.57, "whoosh"), (10.75, "pop"), (11.70, "pop"),
       (12.80, "whoosh"), (13.89, "whoosh"), (14.93, "ding"), (16.43, "squish"), (18.39, "crack"), (19.98, "plop"),
       (21.16, "whoosh"), (21.73, "ding"), (22.34, "whoosh"), (25.46, "thud"), (26.45, "pop"), (27.08, "whoosh"),
       (29.35, "pop"), (30.26, "plop"), (31.48, "whoosh"), (32.4, "squish"), (33.90, "whoosh"), (35.33, "thud"),
       (36.36, "thud"), (37.01, "whoosh"), (38.63, "pop"), (39.04, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1700)
    roll(ctx, W / 2, 820, 1.6, emboss=1.0, hang=560)
    thumb_circle(ctx, W / 2, 1400, 240, 210)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("BUMPS?", WHITE)], y=260, size=170)
