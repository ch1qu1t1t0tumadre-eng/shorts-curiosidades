"""v75 (EN) formato «historia»: por qué el papel de aluminio tiene una cara brillante y otra mate.
En la última pasada la hoja es tan fina que se rompería sola en los rodillos, así que se laminan DOS hojas juntas:
la cara que toca el rodillo de acero pulido sale brillante y la que toca la otra hoja sale mate. Reynolds: da igual
qué cara uses para cocinar (salvo el papel antiadherente). Fuentes: Apartment Therapy, Tom's Guide."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(22.93, 34.98)   # "You see" -> "...panini press."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
STEEL = (0.62, 0.66, 0.74)
WALLF = (0.86, 0.90, 0.96)


def fac_bg(ctx, wall=WALLF, floor_y=1300):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, -300, 30, floor_y + 300); fill(ctx, mix(wall, INKC, 0.10))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.50, 0.52, 0.58), 5)


def sheet(ctx, x, y, w, h, shiny=True, rot=0.0, tear=0.0, a=1.0):
    """Hoja de aluminio. shiny = cara brillante (reflejos) o mate (gris liso con motas). tear 0..1 = raja."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-w / 2, -h / 2, w, h)
    if shiny:
        ctx.set_source(vgrad(ctx, -w / 2, -h / 2, w / 2, h / 2, [(0, (0.80, 0.84, 0.90)), (0.35, (0.98, 0.99, 1.0)),
                                                   (0.55, (0.72, 0.76, 0.84)), (0.8, (0.96, 0.97, 1.0)), (1, (0.78, 0.82, 0.88))]))
        ctx.fill()
        for k in range(3):
            ctx.move_to(-w / 2 + w * (0.15 + 0.3 * k), -h / 2); ctx.line_to(-w / 2 + w * (0.05 + 0.3 * k), h / 2)
            stroke(ctx, WHITE, 10, 0.55 * a)
    else:
        fill(ctx, (0.70, 0.71, 0.73), a)
        for k in range(40):
            circle(ctx, -w / 2 + (k * 97 % 100) / 100 * w, -h / 2 + (k * 61 % 100) / 100 * h, 3); fill(ctx, (0.60, 0.61, 0.63), a)
    ctx.rectangle(-w / 2, -h / 2, w, h); ink(ctx, 4)
    if tear > 0:
        pts = zig(-w / 2, -h / 2 + h * 0.3, -w / 2 + w * tear, -h / 2 + h * 0.55, 8, 18, 4)
        crack_path(ctx, pts, 8, col=INKC)
    ctx.restore()


def rollers(ctx, x, y, s, T, speed=1.0, gap=0.0):
    """Laminadora: dos rodillos de acero en un bastidor. gap = separación extra."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        rrect(ctx, sx * 400 - 30, -260, 60, 520, 14); fill_ink(ctx, (0.35, 0.38, 0.46), 5)
    for sy in (-1, 1):
        cy = sy * (95 + gap)
        rrect(ctx, -380, cy - 90, 760, 180, 90); fill_ink(ctx, STEEL, 5)
        ctx.rectangle(-380, cy - 60, 760, 25); fill(ctx, WHITE, 0.45)
        off = (T * 300 * speed * (-sy)) % 120
        for k in range(8):
            xx = -360 + ((k * 120 + off) % 720)
            ctx.move_to(xx, cy - 80); ctx.line_to(xx, cy + 80); stroke(ctx, mix(STEEL, INKC, 0.25), 3)
    ctx.restore()


def foil_roll(ctx, x, y, s, shiny=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -220, -70, 440, 140, 70)
    ctx.set_source(vgrad(ctx, 0, -70, 0, 70, [(0, (0.75, 0.78, 0.84)), (0.4, (0.98, 0.99, 1.0)), (1, (0.62, 0.66, 0.74))])); ctx.fill()
    rrect(ctx, -220, -70, 440, 140, 70); ink(ctx, 4)
    ellipse(ctx, 220, 0, 30, 70); fill_ink(ctx, (0.85, 0.87, 0.90), 4)
    circle(ctx, 220, 0, 18); fill_ink(ctx, (0.75, 0.62, 0.45), 3)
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
    """El chico gira la manivela de una laminadora gigante; sale una hoja con la cara mate arriba."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    fac_bg(ctx)
    sheet(ctx, 470, 1130, 640, 300, shiny=False, rot=0.10)
    rollers(ctx, 470, 760, 0.82, T, speed=1.2)
    ang = T * 4.0                     # manivela
    cx, cy = 470 + 0.82 * 400, 760
    ex, ey = cx + 110 * math.cos(ang), cy + 110 * math.sin(ang)
    ctx.move_to(cx, cy); ctx.line_to(ex, ey); stroke(ctx, INKC, 16)
    circle(ctx, ex, ey, 22); fill_ink(ctx, RED, 4)
    worker(ctx, 900, 420, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.4 + 0.4 * math.sin(ang), hat_kind="none")
    ctx.restore()


# 0.03 "This guy made one side of his foil dull on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: rollo del chico entero ✓ / hoja brillante rota ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.08), (dur - 1.65, 1.0)]), W / 2, 900)
        fac_bg(ctx)
        sheet(ctx, 420, 660, 600, 280, shiny=False)
        sheet(ctx, 420, 1080, 600, 280, shiny=True, tear=clamp((T - 1.9) / 0.8))
        ctx.restore()
        check(ctx, 880, 660, 1.5, pop(lt, 1.80), ok=True)
        check(ctx, 880, 1080, 1.5, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY IS ONE", ("SIDE DULL?", WHITE)], T, t_fin=2.8, size=92)


# 3.24 "See, two foil factories are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S FOIL")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL FOIL")
    ctx.restore()
    label(ctx, "BEST FOIL", W / 2, 300, pop(lt, 3.74 - 3.24), rgb=YELLOW, size=58)


# 5.15 "His boss sees the dull side. Kid, it looks dirty."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    fac_bg(ctx)
    sheet(ctx, 640, 1000, 560, 380, shiny=False)
    worker(ctx, 190, 700, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.01 else "normal", look=1)
    if T > 6.01:
        thumb_circle(ctx, 640, 1000, 300, 210)
    ctx.restore()
    label(ctx, "BOSS", 190, 500, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT LOOKS DIRTY!", W / 2, 330, pop(lt, 6.72 - 5.15), size=52)


# 7.92 "But the kid keeps rolling."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    fac_bg(ctx)
    for k in range(3):
        if T > 8.06 + 0.3 * k:
            foil_roll(ctx, 380, 640 + k * 230, 0.8)
    worker(ctx, 860, 760, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.22 "The other factory makes foil shiny on both sides. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    fac_bg(ctx, wall=(0.96, 0.86, 0.86))
    flip = T > 11.28
    sheet(ctx, 430, 930, 560, 420, shiny=True, rot=0.05 if not flip else -0.05)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 640, 760, 90 + 30 * tw, 1.0)
    worker(ctx, 880, 700, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.19:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1260, 100, pop(lt, 12.19 - 9.22 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL FOIL", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SHINY ON BOTH SIDES", W / 2, 420, pop(lt, 10.56 - 9.22), rgb=YELLOW, size=46)


# 13.11 "Then the rollers speed up."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    fac_bg(ctx, wall=(0.96, 0.86, 0.86))
    sp = 1.0 + 4.0 * clamp((T - 13.9) / 0.6)
    sheet(ctx, W / 2, 1150, 640, 260, shiny=True)
    rollers(ctx, W / 2, 820, 1.0, T, speed=sp)
    for k in range(5):
        ctx.move_to(60, 600 + k * 90); ctx.line_to(60 + 120 * (sp / 5), 600 + k * 90); stroke(ctx, WHITE, 8, 0.6)
    ctx.restore()
    label(ctx, "FASTER", W / 2, 330, pop(lt, 13.90 - 13.11), rgb=RED, size=64)


# 14.58 "Roll one, a tiny tear. Roll ten, the sheets are ripping in half. By lunch, shredded foil everywhere."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.09 else (1 if T < 18.30 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    fac_bg(ctx, wall=(0.96, 0.86, 0.86))
    if stage == 0:
        sheet(ctx, W / 2, 930, 700, 420, shiny=True, tear=0.25 * clamp((T - 15.27) / 0.4))
        if T > 15.27:
            thumb_circle(ctx, W / 2 - 300, 930 - 50, 120, 90)
    elif stage == 1:
        g = ease(clamp((T - 16.9) / 0.6))
        sheet(ctx, W / 2 - 80 * g, 800 - 40 * g, 700, 260, shiny=True, rot=-0.10 * g)
        sheet(ctx, W / 2 + 80 * g, 1080 + 40 * g, 700, 260, shiny=True, rot=0.12 * g)
    else:   # operario enterrado en tiras de papel de aluminio
        worker(ctx, W / 2, 700, 1.1, T, col=RIV, k=2, mood="shock", hat_kind="none", arm=1.0)
        for k in range(26):
            px = 120 + (k * 137 % 840)
            py = 860 + (k * 53 % 380) + 20 * math.sin(T * 3 + k)
            sheet(ctx, px, py, 220, 46, shiny=True, rot=(k * 0.7) % 3.0 - 1.5)
        for k in range(8):   # tiras que vuelan
            q = (T * 0.9 + k / 8) % 1.0
            sheet(ctx, 100 + k * 120, 400 + 500 * q, 120, 30, shiny=True, rot=q * 6 + k)
    ctx.restore()
    step = ("ROLL 1", "ROLL 10", "LUNCH")[stage]
    cal(ctx, W / 2, 360, 0.7, "RIVAL'S FOIL", step, col=RED)
    if stage == 0:
        label(ctx, "TINY TEAR", W / 2, 1290, pop(lt, 15.27 - 14.58), rgb=RED, size=56)
    if stage == 1:
        label(ctx, "RIPPED IN HALF", W / 2, 1290, pop(lt, 17.34 - 14.58), rgb=RED, size=56)
    if stage == 2:
        label(ctx, "SHREDDED", W / 2, 560, pop(lt, 18.96 - 14.58), rgb=RED, size=56)


# 20.41 "His boss checks the kid's rolls. Not one rip."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    fac_bg(ctx)
    for k in range(3):
        foil_roll(ctx, 300 + k * 0, 900 + k * 170, 0.7)
    worker(ctx, 820, 640, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 21.46 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S ROLLS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "NOT ONE RIP", W / 2, 1300, pop(lt, 21.97 - 20.41), rgb=OKG, size=58)


# 22.93 "You see, foil is so thin, one sheet alone tears in the rollers."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    rollers(ctx, W / 2, 820, 1.0, T, speed=1.0)
    sheet(ctx, W / 2, 1150, 640, 200, shiny=True, tear=clamp((T - 25.68) / 0.6))
    ctx.restore()
    label(ctx, "SUPER THIN", W / 2, 330, pop(lt, 24.23 - 22.93), rgb=YELLOW, size=58)
    if T > 25.68:
        label(ctx, "ONE SHEET = RIP", W / 2, 1300, pop(lt, 25.68 - 22.93), rgb=RED, size=54)


# 26.80 "So the kid squeezes two sheets through together."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    g = ease(clamp((T - 27.0) / 0.8))
    sheet(ctx, W / 2 - 30 * (1 - g), 1130, 640, 200, shiny=True)
    sheet(ctx, W / 2 + 30 * (1 - g), 1170 - 40 * g, 640, 200, shiny=True)
    rollers(ctx, W / 2, 800, 1.0, T, speed=1.0)
    ctx.restore()
    label(ctx, "TWO SHEETS", W / 2, 330, pop(lt, 27.82 - 26.80), rgb=YELLOW, size=60)
    label(ctx, "TOGETHER", W / 2, 1300, pop(lt, 28.50 - 26.80), rgb=OKG, size=56)


# 29.02 "The sides touching the polished steel come out shiny. The sides touching each other come out dull."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    if T < 31.39:   # cara que toca el acero: un rodillo pasa por encima y la deja brillante
        sheet(ctx, W / 2, 1000, 760, 440, shiny=True)
        rx = -200 + 1480 * clamp((T - 29.3) / 1.7)
        ctx.save(); ctx.translate(rx, 1000)
        rrect(ctx, -90, -300, 180, 600, 90); fill_ink(ctx, STEEL, 5)
        ctx.rectangle(-60, -300, 25, 600); fill(ctx, WHITE, 0.45)
        ctx.restore()
    else:           # cara que toca la otra hoja: mate
        g = ease(clamp((T - 31.39) / 0.6))
        sheet(ctx, W / 2, 1000, 760, 440, shiny=False)
        sheet(ctx, W / 2 + 700 * (1 - g) * 0 + 40, 980 - 280 * g, 760, 440, shiny=False, rot=-0.10 * g, a=1.0)
    ctx.restore()
    if T < 31.39:
        label(ctx, "TOUCHES STEEL", W / 2, 330, pop(lt, 29.42 - 29.02), rgb=(0.75, 0.80, 0.90), size=54)
        if T > 31.01:
            label(ctx, "SHINY", W / 2, 1300, pop(lt, 31.01 - 29.02), rgb=OKG, size=64)
    else:
        label(ctx, "TOUCHES FOIL", W / 2, 330, pop(lt, 31.80 - 29.02), rgb=(0.75, 0.80, 0.90), size=54)
        if T > 32.99:
            label(ctx, "DULL", W / 2, 1300, pop(lt, 32.99 - 29.02), rgb=YELLOW, size=64)


# 33.32 "Like a sandwich in a panini press."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    close = ease(clamp((T - 33.5) / 0.5))
    rrect(ctx, 200, 620 + 120 * (1 - close), 680, 120, 20); fill_ink(ctx, (0.30, 0.30, 0.34), 5)     # tapa
    rrect(ctx, 230, 760, 620, 70, 30); fill_ink(ctx, (0.92, 0.75, 0.45), 4)                          # pan
    rrect(ctx, 230, 830, 620, 40, 10); fill_ink(ctx, (0.98, 0.85, 0.35), 3)                          # queso
    rrect(ctx, 230, 870, 620, 70, 30); fill_ink(ctx, (0.92, 0.75, 0.45), 4)
    for k in range(6):
        ctx.move_to(270 + k * 100, 765); ctx.line_to(320 + k * 100, 765); stroke(ctx, (0.45, 0.28, 0.12), 8, close)
        ctx.move_to(270 + k * 100, 935); ctx.line_to(320 + k * 100, 935); stroke(ctx, (0.45, 0.28, 0.12), 8, close)
    rrect(ctx, 200, 950, 680, 120, 20); fill_ink(ctx, (0.30, 0.30, 0.34), 5)
    ctx.restore()
    label(ctx, "PANINI PRESS", W / 2, 330, pop(lt, 34.11 - 33.32), rgb=YELLOW, size=56)
    label(ctx, "OUTSIDE: MARKED", W / 2, 1200, pop(lt, 33.93 - 33.32), rgb=WHITE, size=44)
    label(ctx, "INSIDE: SOFT", W / 2, 1290, pop(lt, 34.11 - 33.32), rgb=WHITE, size=44)


# 34.98 "And no, it doesn't matter which side you cook with."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 950)
    fac_bg(ctx, wall=(0.98, 0.92, 0.82))
    rrect(ctx, 150, 860, 780, 340, 30); fill_ink(ctx, (0.25, 0.25, 0.30), 5)            # bandeja
    sheet(ctx, W / 2, 1000, 700, 260, shiny=T < 36.0)
    icon(ctx, "🍗", 400, 980, 160, 1.0)
    icon(ctx, "🥔", 680, 990, 140, 1.0)
    ctx.restore()
    label(ctx, "SHINY SIDE UP?", W / 2, 360, pop(lt, 35.47 - 34.98), rgb=YELLOW, size=56)
    if T > 35.83:
        label(ctx, "SAME RESULT", W / 2, 520, pop(lt, 35.83 - 34.98), rgb=OKG, size=54)
    if T > 36.12:
        stamp(ctx, "MYTH", W / 2, 1290, (T - 36.12) / 0.25, col=RED, size=100)


# 37.05 "In other words, the dull side wasn't a flaw. It was a twin."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    fac_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    if T < 39.36:
        sheet(ctx, W / 2, 960, 640, 400, shiny=False)
    else:
        g = ease(clamp((T - 39.5) / 0.4))
        sheet(ctx, W / 2 - 170 * g, 960, 400, 400, shiny=False, rot=-0.08 * g)
        sheet(ctx, W / 2 + 170 * g, 960, 400, 400, shiny=False, rot=0.08 * g)
    ctx.restore()
    if T < 39.36:
        stamp(ctx, "A FLAW?", W / 2, 330, (T - 38.48) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "A TWIN", W / 2, 330, (T - 39.75) / 0.25, col=OKG, size=120)


# 40.31 "That's why your foil has a dull side."
def e15(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.93, 0.90, 0.86))
    for x in range(-300, W + 300, 140):
        ctx.rectangle(x, -300, 4, H + 600); fill(ctx, (0.85, 0.82, 0.78))
    sheet(ctx, W / 2, 1040, 620, 360, shiny=False, rot=0.06)
    rrect(ctx, 160, 640, 760, 180, 16); fill_ink(ctx, (0.85, 0.20, 0.25), 5)            # caja
    text(ctx, "FOIL", W / 2, 730, 90, WHITE, shadow=False)
    if T > 41.37:
        thumb_circle(ctx, W / 2, 1040, 330, 200)
    ctx.restore()
    label(ctx, "YOUR FOIL", W / 2, 300, pop(lt, 40.92 - 40.31), rgb=YELLOW, size=58)


# 42.34 "Because, just like" -> bucle
def e16(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.24, e2), (5.15, e3), (7.92, e4), (9.22, e5), (13.11, e6), (14.58, e7), (20.41, e8),
           (22.93, e9), (26.80, e10), (29.02, e11), (33.32, e12), (34.98, e13), (37.05, e14), (40.31, e15),
           (42.34, e16)]

SFX = [(0.3, "squish"), (0.95, "squish"), (1.55, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "crack"),
       (3.2, "whoosh"), (3.74, "pop"), (5.1, "whoosh"), (6.01, "tick"), (6.72, "drum"), (7.9, "whoosh"),
       (8.06, "pop"), (8.36, "pop"), (8.66, "pop"), (9.2, "whoosh"), (10.56, "pop"), (12.19, "pop"),
       (13.05, "whoosh"), (13.90, "rise"), (14.55, "whoosh"), (15.27, "crack"), (16.09, "tick"), (16.9, "crack"),
       (18.30, "tick"), (18.96, "crack"), (20.35, "whoosh"), (21.97, "ding"), (22.9, "whoosh"), (25.68, "crack"),
       (26.75, "whoosh"), (27.82, "pop"), (28.5, "ding"), (29.0, "whoosh"), (31.01, "ding"), (32.99, "pop"),
       (33.3, "whoosh"), (33.5, "thud"), (34.95, "whoosh"), (35.83, "ding"), (36.12, "thud"), (38.48, "thud"),
       (39.75, "thud"), (40.25, "whoosh"), (41.37, "pop"), (42.3, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    fac_bg(ctx, floor_y=1500)
    sheet(ctx, W / 2 - 150, 1050, 480, 520, shiny=True, rot=-0.08)
    sheet(ctx, W / 2 + 170, 1080, 480, 520, shiny=False, rot=0.08)
    thumb_circle(ctx, W / 2 + 190, 1080, 260, 290)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY IS ONE", ("SIDE DULL?", WHITE)], y=260, size=150)
