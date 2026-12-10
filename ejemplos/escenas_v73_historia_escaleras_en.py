"""v73 (EN) formato «historia»: por qué las escaleras mecánicas tienen cepillos en los laterales.
Son deflectores de seguridad: entre los peldaños que se mueven y el panel lateral fijo (skirt) hay una rendija donde
se pueden enganchar cordones, zapatos blandos o ropa. Las cerdas avisan al pie y lo apartan hacia el centro. NO son
para limpiar los zapatos (bulo). Fuentes: KONE «Why do escalators have brushes», Mental Floss, Elevator World."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.07, 34.71)   # "You see" -> "...highway shoulder."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
STEEL = (0.70, 0.73, 0.80)
STEP = (0.55, 0.57, 0.63)
MALL = (0.95, 0.90, 0.80)
BRISTLE = (0.15, 0.15, 0.18)


def mall_bg(ctx, wall=MALL, floor_y=1320):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-200, W + 300, 300):
        rrect(ctx, x, 120, 160, 260, 16); fill(ctx, mix(wall, (0.6, 0.8, 1.0), 0.35))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.82, 0.80, 0.84), 5)
    for x in range(-300, W + 300, 120):
        ctx.move_to(x, floor_y); ctx.line_to(x - 200, floor_y + 600); stroke(ctx, (0.74, 0.72, 0.76), 3)


SL = 0.62   # pendiente de la escalera


def escalator(ctx, x, y, s, T, brush=True, speed=1.0, skirt=STEEL, riders=(), glow=0.0):
    """Escalera mecánica de perfil (sube hacia la derecha). (x, y) = centro. brush = cepillo a lo largo del zócalo."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    X0, X1 = -470, 470
    yl = lambda xx: -SL * xx   # línea de las narices de los peldaños
    # bastidor
    ctx.move_to(X0, yl(X0)); ctx.line_to(X1, yl(X1)); ctx.line_to(X1, yl(X1) + 150); ctx.line_to(X0, yl(X0) + 150); ctx.close_path()
    fill_ink(ctx, (0.35, 0.37, 0.44), 5)
    # peldaños (dientes de sierra que se mueven)
    ctx.save(); ctx.rectangle(X0, -600, X1 - X0, 1200); ctx.clip()
    off = (T * 60 * speed) % 80
    for i in range(-2, 14):
        px = X0 + i * 80 + off
        py = yl(px)
        ctx.move_to(px, py); ctx.line_to(px + 80, py); ctx.line_to(px + 80, yl(px + 80)); ctx.line_to(px, py + 60); ctx.close_path()
        fill_ink(ctx, STEP, 3)
        ctx.move_to(px + 6, py + 6); ctx.line_to(px + 74, py + 6); stroke(ctx, YELLOW, 5)
    ctx.restore()
    # zócalo (skirt) por encima de la línea de peldaños
    ctx.move_to(X0, yl(X0) - 20); ctx.line_to(X1, yl(X1) - 20); ctx.line_to(X1, yl(X1) - 90); ctx.line_to(X0, yl(X0) - 90); ctx.close_path()
    fill_ink(ctx, skirt, 4)
    ctx.move_to(X0, yl(X0) - 75); ctx.line_to(X1, yl(X1) - 75); stroke(ctx, WHITE, 6, 0.5)
    if brush:
        for k in range(0, 95):
            bx = X0 + 10 * k
            ctx.move_to(bx, yl(bx) - 26); ctx.line_to(bx + 4, yl(bx) - 2); stroke(ctx, BRISTLE, 4)
        ctx.move_to(X0, yl(X0) - 28); ctx.line_to(X1, yl(X1) - 28); stroke(ctx, (0.95, 0.80, 0.20), 8)
        if glow > 0:
            ctx.move_to(X0, yl(X0) - 14); ctx.line_to(X1, yl(X1) - 14); stroke(ctx, YELLOW, 30, 0.35 * glow)
    # cristal y pasamanos
    ctx.move_to(X0, yl(X0) - 90); ctx.line_to(X1, yl(X1) - 90); ctx.line_to(X1, yl(X1) - 330); ctx.line_to(X0, yl(X0) - 330); ctx.close_path()
    fill(ctx, (0.75, 0.90, 1.0), 0.30)
    ctx.move_to(X0, yl(X0) - 330); ctx.line_to(X1, yl(X1) - 330); stroke(ctx, INKC, 26)
    for (rx, col, mood) in riders:
        worker(ctx, rx, yl(rx) - 330, 0.55, T, col=col, k=int(rx) % 5, mood=mood, hat_kind="none")
    ctx.restore()


def shoe_top(ctx, x, y, s, rot=0.0, col=(0.95, 0.45, 0.30), lace=0.0, stuck=0.0):
    """Zapatilla vista desde arriba. lace = cordón colgando hacia la derecha. stuck = punta metida en la rendija."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -75, -160, 150, 320, 75); fill_ink(ctx, col, 5)
    rrect(ctx, -40, -60, 80, 140, 30); fill_ink(ctx, WHITE, 4)
    for k in range(4):
        ctx.move_to(-30, -40 + k * 30); ctx.line_to(30, -40 + k * 30); stroke(ctx, (0.98, 0.85, 0.20), 7)
    if lace > 0:
        ctx.move_to(20, 50); ctx.curve_to(80, 80, 120 * lace + 60, 40, 160 * lace + 80, 100); stroke(ctx, (0.98, 0.85, 0.20), 9)
    ctx.restore()


def gap_view(ctx, x, y, s, T, brush=True, speed=1.0, hl_gap=0.0):
    """Vista desde arriba de un peldaño junto a la pared: peldaño (estrías) | rendija | zócalo. Cepillo sobre la rendija."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-900, -1200, 1140, 2400); fill(ctx, STEP)
    off = (T * 120 * speed) % 40
    for k in range(-32, 34):
        ctx.move_to(-900, k * 40 + off); ctx.line_to(240, k * 40 + off); stroke(ctx, mix(STEP, INKC, 0.25), 3)
    for k in range(-6, 7):
        ctx.move_to(-900, k * 240 + (T * 120 * speed) % 240); ctx.line_to(240, k * 240 + (T * 120 * speed) % 240); stroke(ctx, YELLOW, 10)
    ctx.rectangle(240, -1200, 30, 2400); fill(ctx, (0.06, 0.06, 0.08))          # rendija
    if hl_gap > 0:
        ctx.rectangle(232, -1200, 46, 2400); stroke(ctx, RED, 10, hl_gap)
    ctx.rectangle(270, -1200, 700, 2400); fill_ink(ctx, STEEL, 5)               # zócalo
    ctx.move_to(330, -1200); ctx.line_to(330, 1200); stroke(ctx, WHITE, 8, 0.4)
    if brush:
        ctx.rectangle(270, -1200, 26, 2400); fill(ctx, (0.95, 0.80, 0.20))
        for k in range(0, 240):
            by = -1200 + k * 10
            ctx.move_to(272, by); ctx.line_to(190 + 8 * math.sin(k * 1.7), by + 3); stroke(ctx, BRISTLE, 4)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -110, -170, 220, 170, 8); fill_ink(ctx, (0.70, 0.85, 0.95), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def glue_gun(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -40, -30, 200, 70, 24); fill_ink(ctx, (0.30, 0.65, 0.95), 4)
    rrect(ctx, 80, 30, 50, 120, 16); fill_ink(ctx, (0.30, 0.65, 0.95), 4)
    ctx.move_to(-40, -10); ctx.line_to(-110, 5); ctx.line_to(-40, 20); ctx.close_path(); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pega una tira de cepillo a lo largo del zócalo de una escalera gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0 * 1.55), (dur, z1 * 1.55)]), 420, 960)
    mall_bg(ctx)
    escalator(ctx, 520, 960, 1.15, T, brush=True)
    gx = 330 + 50 * math.sin(T * 3)
    gy = 960 + SL * (520 - gx) - 30
    for j in range(5):   # gotas de pegamento a lo largo del zócalo
        circle(ctx, gx - 30 - 22 * j, gy + 14 + 22 * j * SL, 7); fill(ctx, (1.0, 1.0, 0.85), 0.8)
    glue_gun(ctx, gx + 30, gy - 40, 0.75, rot=-0.55)
    worker(ctx, gx + 150, gy - 260, 0.55, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.3, hat_kind="none")
    ctx.restore()


# 0.03 "This guy glued brushes on the sides of his escalator on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con cepillo el pie va por el centro ✓ / sin cepillo el cordón entra en la rendija ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        gap_view(ctx, 140, 900, 0.85, T, brush=True)
        shoe_top(ctx, 120, 900, 0.85)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        gap_view(ctx, 680, 900, 0.85, T, brush=False)
        shoe_top(ctx, 760, 900, 0.85, lace=1.0)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1200, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1200, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THE", ("BRUSHES?", WHITE)], T, t_fin=2.8, size=96)


# 3.59 "See, two malls are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S MALL")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL MALL")
    ctx.restore()
    label(ctx, "TWO MALLS", W / 2, 300, pop(lt, 4.09 - 3.59), rgb=YELLOW, size=58)


# 5.14 "His boss sees the brushes. Kid, nobody needs a shoe shine."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    mall_bg(ctx)
    escalator(ctx, 600, 1020, 0.9, T, brush=True)
    worker(ctx, 170, 660, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.07 else "normal", look=1)
    if T > 6.07:
        thumb_circle(ctx, 640, 1020 - 0.9 * SL * 40 - 20, 200, 70)
    ctx.restore()
    label(ctx, "BOSS", 170, 460, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOBODY NEEDS A SHOE SHINE!", W / 2, 330, pop(lt, 6.57 - 5.14), size=40)


# 8.42 "But the kid keeps gluing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    mall_bg(ctx)
    for k in range(3):
        escalator(ctx, 360, 560 + k * 300, 0.42, T, brush=T > 8.72 + 0.35 * k)
    worker(ctx, 860, 760, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.94 "The other mall builds sleek, shiny escalators. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    mall_bg(ctx, wall=(0.97, 0.88, 0.88))
    escalator(ctx, 480, 1000, 0.95, T, brush=False, skirt=(0.88, 0.90, 0.96))
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 300, 900, 90 + 30 * tw, 1.0)
    icon(ctx, "✨", 700, 640, 70 + 30 * (1 - tw), 1.0)
    worker(ctx, 900, 560, 0.6, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.82:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1260, 100, pop(lt, 12.82 - 9.94 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL MALL", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SLEEK & SHINY", W / 2, 420, pop(lt, 10.91 - 9.94), rgb=YELLOW, size=50)


# 13.56 "Then the shoppers arrive."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    mall_bg(ctx, wall=(0.97, 0.88, 0.88))
    riders = [(-300, (0.45, 0.70, 0.45), "feliz"), (-30, (0.80, 0.55, 0.85), "feliz"), (240, (0.95, 0.65, 0.30), "feliz")]
    escalator(ctx, 540, 1060, 0.95, T, brush=False, skirt=(0.88, 0.90, 0.96), riders=riders)
    ctx.restore()
    label(ctx, "SHOPPERS", W / 2, 330, pop(lt, 14.04 - 13.56), rgb=YELLOW, size=60)


# 14.80 "Day one, a shoelace gets tugged. Week one, a sneaker gets stuck at the edge.
#        By month one, shoppers are tripping at the top."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.57 else (1 if T < 18.67 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    if stage == 0:
        gap_view(ctx, 620, 950, 1.0, T, brush=False)
        tug = clamp((T - 15.9) / 0.5)
        shoe_top(ctx, 560 - 50 * tug, 950, 1.0, lace=1.0, rot=0.15 * tug)
    elif stage == 1:
        gap_view(ctx, 620, 950, 1.0, T, brush=False, hl_gap=1.0)
        shoe_top(ctx, 760, 950, 1.0, rot=-0.2 + 0.05 * math.sin(T * 14))
    else:
        mall_bg(ctx, wall=(0.97, 0.88, 0.88))
        escalator(ctx, 470, 1100, 0.85, T, brush=False, skirt=(0.88, 0.90, 0.96))
        fall = ease(clamp((T - 20.17) / 0.6))
        ctx.save(); ctx.translate(820, 700); ctx.rotate(1.1 * fall)
        worker(ctx, 0, 0, 0.8, T, col=(0.80, 0.55, 0.85), k=4, mood="shock", hat_kind="none", arm=1.0)
        ctx.restore()
        icon(ctx, "🛍️", 650 + 120 * fall, 640 - 160 * fall, 110, 1.0, rot=fall * 2)
    ctx.restore()
    step = ("DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 360, 0.7, "RIVAL'S MALL", step, col=RED)
    if stage == 0:
        label(ctx, "TUGGED", W / 2, 1290, pop(lt, 15.90 - 14.80), rgb=RED, size=58)
    if stage == 1:
        label(ctx, "STUCK", W / 2, 1290, pop(lt, 17.82 - 14.80), rgb=RED, size=60)
    if stage == 2:
        label(ctx, "TRIPPING", W / 2, 1290, pop(lt, 20.17 - 14.80), rgb=RED, size=60)


# 21.18 "His boss checks the kid's escalators. Not one fall."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    mall_bg(ctx)
    riders = [(-280, (0.45, 0.70, 0.45), "feliz"), (60, (0.95, 0.65, 0.30), "feliz")]
    escalator(ctx, 470, 1080, 0.9, T, brush=True, riders=riders)
    worker(ctx, 900, 560, 0.75, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 22.37 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S MALL", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "NOT ONE FALL", W / 2, 1300, pop(lt, 23.35 - 21.18), rgb=OKG, size=58)


# 24.07 "You see, there's a tiny gap between the moving steps and the wall."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bg_dark(ctx, T)
    gap_view(ctx, 540, 950, 1.0, T, brush=False, hl_gap=pop(lt, 25.30 - 24.07))
    ctx.restore()
    label(ctx, "TINY GAP", W / 2 + 15, 330, pop(lt, 25.01 - 24.07), rgb=RED, size=60)
    label(ctx, "MOVING STEPS", 300, 1250, pop(lt, 25.89 - 24.07), rgb=YELLOW, size=46)
    label(ctx, "WALL", 940, 1250, pop(lt, 26.86 - 24.07), rgb=(0.80, 0.85, 0.95), size=46)
    arrow(ctx, W / 2 + 15, 420, W / 2 + 15, 620, pop(lt, 25.30 - 24.07), rgb=RED, w=12)


# 27.25 "Feet drift to the side, and laces or soft shoes can get pulled in."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    gap_view(ctx, 540, 950, 1.0, T, brush=False)
    drift = ease(clamp((T - 27.4) / 1.0))
    shoe_top(ctx, 160 + 230 * drift, 950, 1.0, lace=clamp((T - 28.7) / 0.6))
    ctx.restore()
    arrow(ctx, 200, 640, 420, 640, pop(lt, 27.55 - 27.25), rgb=YELLOW, w=12)
    label(ctx, "DRIFT", 300, 540, pop(lt, 27.55 - 27.25), rgb=YELLOW, size=52)
    if T > 30.21:
        label(ctx, "PULLED IN", W / 2, 1280, pop(lt, 30.21 - 27.25), rgb=RED, size=60)


# 30.73 "The bristles tickle your foot and push it back to the middle."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    gap_view(ctx, 540, 950, 1.0, T, brush=True)
    back = ease(clamp((T - 32.0) / 0.8))
    wig = 8 * math.sin(T * 30) * (1 - back) * (T > 31.3)
    shoe_top(ctx, 340 - 160 * back + wig, 950, 1.0)
    ctx.restore()
    label(ctx, "BRISTLES", W / 2 + 60, 330, pop(lt, 30.84 - 30.73), rgb=YELLOW, size=56)
    if T > 31.62:
        label(ctx, "TICKLE!", 800, 620, pop(lt, 31.62 - 30.73), rgb=WHITE, size=50)
    if T > 32.28:
        arrow(ctx, 380, 1180, 160, 1180, pop(lt, 32.28 - 30.73), rgb=OKG, w=12)
        label(ctx, "BACK TO THE MIDDLE", W / 2, 1300, pop(lt, 32.58 - 30.73), rgb=OKG, size=46)


# 33.23 "Like the bumps on a highway shoulder."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.rectangle(80, -300, 640, H + 600); fill(ctx, (0.30, 0.30, 0.34))
    ctx.rectangle(720, -300, 260, H + 600); fill(ctx, (0.45, 0.45, 0.48))
    ctx.rectangle(706, -300, 14, H + 600); fill(ctx, WHITE)
    off = (T * 400) % 60
    for k in range(-2, 40):
        ctx.rectangle(740, k * 60 - off, 70, 24); fill(ctx, (0.62, 0.62, 0.66))
    for k in range(-2, 12):
        ctx.rectangle(395, k * 220 - (T * 400) % 220, 14, 110); fill(ctx, YELLOW)
    sh = 6 * math.sin(T * 60) if 33.4 < T < 33.9 else 0
    icon(ctx, "🚗", 640 - 120 * ease(clamp((T - 33.9) / 0.5)) + sh, 900, 260, 1.0)
    ctx.restore()
    label(ctx, "RUMBLE STRIP", W / 2, 330, pop(lt, 33.60 - 33.23), rgb=YELLOW, size=56)


# 34.71 "And no, they're not for cleaning your shoes."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.05), (dur, 1.0)]), W / 2, 950)
    mall_bg(ctx)
    escalator(ctx, 540, 1060, 0.95, T, brush=True)
    ctx.restore()
    label(ctx, "SHOE CLEANER?", W / 2, 330, pop(lt, 35.28 - 34.71), rgb=YELLOW, size=56)
    check(ctx, W / 2, 520, 1.1, pop(lt, 35.56 - 34.71), ok=False)
    if T > 35.75:
        stamp(ctx, "MYTH", W / 2, 1290, (T - 35.75) / 0.25, col=RED, size=100)


# 36.74 "In other words, the brushes weren't a shoe shine. They were a fence."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bg_dark(ctx, T)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    gap_view(ctx, 540, 950, 1.0, T, brush=True)
    if T > 39.61:
        for k in range(5):   # postes de valla dibujados sobre el cepillo
            yy = 700 + k * 120
            rrect(ctx, 520 + 220 - 40, yy - 10, 150, 20, 8); fill_ink(ctx, OKG, 3)
    ctx.restore()
    if T < 39.26:
        stamp(ctx, "A SHOE SHINE?", W / 2, 330, (T - 38.38) / 0.25, col=RED, size=90)
    else:
        stamp(ctx, "A FENCE", W / 2, 330, (T - 39.61) / 0.25, col=OKG, size=120)


# 40.17 "That's why escalators have brushes."
def e15(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    mall_bg(ctx, wall=(0.88, 0.90, 0.96))
    riders = [(-200, (0.45, 0.70, 0.45), "feliz")]
    escalator(ctx, 540, 1060, 0.95, T, brush=True, riders=riders, glow=pop(lt, 41.47 - 40.17))
    ctx.restore()
    label(ctx, "EVERY MALL", W / 2, 300, pop(lt, 40.76 - 40.17), rgb=YELLOW, size=58)


# 42.32 "Because, just like" -> bucle
def e16(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.59, e2), (5.14, e3), (8.42, e4), (9.94, e5), (13.56, e6), (14.80, e7), (21.18, e8),
           (24.07, e9), (27.25, e10), (30.73, e11), (33.23, e12), (34.71, e13), (36.74, e14), (40.17, e15),
           (42.32, e16)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.5, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.55, "whoosh"), (4.09, "pop"), (5.1, "whoosh"), (6.07, "tick"), (6.57, "drum"), (8.4, "whoosh"),
       (8.72, "squish"), (9.07, "squish"), (9.42, "squish"), (9.9, "whoosh"), (10.91, "pop"), (12.82, "pop"),
       (13.5, "whoosh"), (14.04, "bell"), (14.75, "whoosh"), (15.90, "crack"), (16.57, "tick"), (17.82, "thud"),
       (18.67, "tick"), (20.17, "thud"), (21.15, "whoosh"), (23.35, "ding"), (24.0, "whoosh"), (25.30, "pop"),
       (27.2, "whoosh"), (30.21, "crack"), (30.7, "whoosh"), (31.62, "squish"), (32.28, "ding"), (33.2, "whoosh"),
       (33.4, "drum"), (34.7, "whoosh"), (35.56, "thud"), (35.75, "thud"), (38.38, "thud"), (39.61, "thud"),
       (40.1, "whoosh"), (41.47, "pop"), (42.28, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    mall_bg(ctx, floor_y=1500)
    escalator(ctx, 540, 1100, 1.1, 0.0, brush=True)
    thumb_circle(ctx, 500, 1100 + 0.66 * 1.1 * 40 - 50, 300, 90)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THE", ("BRUSHES?", WHITE)], y=260, size=170)
