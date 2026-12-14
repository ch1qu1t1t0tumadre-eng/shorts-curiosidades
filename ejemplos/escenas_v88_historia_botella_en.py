"""v88 (EN) formato «historia»: por qué las botellas de refresco tienen «pies» (base petaloide).
El gas empuja en todas direcciones; un fondo plano se abomba hacia fuera (la botella cojea y se cae);
una forma redondeada reparte la presión y los pies le dan apoyo. Fuentes: patentes US3727783A «Noneverting bottom
for thermoplastic bottles», US5484072 «Self-standing polyester containers for carbonated beverages», US10858138B2."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.51, 36.08)   # "You see" -> "...wants to be round."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
SODA = (0.98, 0.55, 0.12)
PLAST = (0.86, 0.95, 0.92)
LABELC = (0.20, 0.62, 0.45)
CAPC = (0.15, 0.55, 0.30)
STORE = (0.93, 0.90, 0.82)


def store_bg(ctx, wall=STORE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for x in range(-260, W + 300, 180):
        ctx.rectangle(x, -300, 8, floor_y + 300); fill(ctx, mix(wall, INKC, 0.06))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.80, 0.78, 0.74), 5)


def factory_bg(ctx, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, (0.78, 0.82, 0.86))
    for x in range(-200, W + 300, 260):
        ctx.rectangle(x, -300, 18, floor_y + 300); fill(ctx, (0.70, 0.74, 0.78))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.52, 0.55, 0.60), 5)


def shelf(ctx, y):
    rrect(ctx, -200, y, W + 400, 36, 6); fill_ink(ctx, (0.75, 0.55, 0.35), 4)


def bottle(ctx, x, y, s, feet=True, bulge=0.0, rot=0.0, T=0.0, fizz=True, label_col=LABELC):
    """Botella de refresco de lado. (x, y) = punto de apoyo en el suelo. feet=True: base con 3 lóbulos visibles;
    feet=False: fondo plano que se abomba con bulge 0..1 (la botella se apoya en la barriga)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    lift = 60 * bulge if not feet else 0
    ctx.translate(0, -lift)
    soft_shadow(ctx, 0, lift, 110, 14, 0.3)
    base = -46 if feet else 0
    # pies / barriga
    if feet:
        for fx, ry in ((-68, 34), (0, 30), (68, 34)):
            ellipse(ctx, fx, -30, 38, ry + 4); fill_ink(ctx, SODA, 4)
    elif bulge > 0.01:
        ellipse(ctx, 0, 0, 96, 6 + 62 * bulge); fill_ink(ctx, SODA, 4)
    # cuerpo
    ctx.move_to(-100, base); ctx.line_to(-100, -470); ctx.curve_to(-100, -560, -36, -570, -36, -620)
    ctx.line_to(-36, -660); ctx.line_to(36, -660); ctx.line_to(36, -620); ctx.curve_to(36, -570, 100, -560, 100, -470)
    ctx.line_to(100, base); ctx.close_path(); fill_ink(ctx, SODA, 5)
    # aire arriba (plástico transparente)
    ctx.move_to(-96, -500); ctx.curve_to(-96, -560, -34, -566, -34, -616); ctx.line_to(-34, -656); ctx.line_to(34, -656)
    ctx.line_to(34, -616); ctx.curve_to(34, -566, 96, -560, 96, -500); ctx.close_path(); fill(ctx, PLAST)
    rrect(ctx, -46, -716, 92, 62, 12); fill_ink(ctx, CAPC, 4)
    rrect(ctx, -100, -360, 200, 120, 6); fill_ink(ctx, label_col, 3)
    text(ctx, "FIZZ", 0, -298, 54, WHITE, shadow=False)
    ctx.rectangle(-70, -470, 22, 380); fill(ctx, WHITE, 0.35)
    if fizz:
        for j in range(6):
            q = (T * 0.9 + j / 6) % 1.0
            circle(ctx, -50 + 20 * j, base - 20 - 400 * q, 7); fill(ctx, WHITE, 0.6 * (1 - q))
    ctx.restore()


def mallet(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -14, -20, 28, 260, 10); fill_ink(ctx, (0.70, 0.48, 0.28), 4)
    rrect(ctx, -80, -80, 160, 90, 20); fill_ink(ctx, (0.35, 0.37, 0.42), 5)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico golpea con un mazo el fondo de una botella gigante puesta boca abajo: le salen pies."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    factory_bg(ctx)
    ph = math.sin(T * 7)
    bottle(ctx, 330, 650, 0.95, feet=True, rot=math.pi, T=T)    # boca abajo: los pies arriba
    rrect(ctx, 230, 1310, 200, 50, 10); fill_ink(ctx, (0.55, 0.57, 0.62), 5)   # soporte
    hit = max(0.0, ph)
    worker(ctx, 840, 900, 0.95, T, col=KID, k=1, mood="feliz", arm=0.9, hat_kind="none")
    hx, hy = 420 + 60 * hit, 575 - 140 * hit
    ctx.move_to(hx + 40, hy + 20); ctx.line_to(780, 980); stroke(ctx, INKC, 30)
    ctx.move_to(hx + 40, hy + 20); ctx.line_to(780, 980); stroke(ctx, (0.70, 0.48, 0.28), 20)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.6 + 0.4 * hit)
    rrect(ctx, -95, -55, 190, 110, 24); fill_ink(ctx, (0.35, 0.37, 0.42), 6)
    ctx.restore()
    if ph < -0.6:
        for j in range(4):
            a = j * 1.57 + 0.4
            ctx.move_to(330 + 120 * math.cos(a), 640 + 90 * math.sin(a)); ctx.line_to(330 + 190 * math.cos(a), 640 + 140 * math.sin(a))
            stroke(ctx, YELLOW, 10)
    ctx.restore()


# 0.03 "This guy molded feet onto his soda bottles on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con pies, de pie ✓ / fondo plano, tirada ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        store_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        bottle(ctx, 270, 1150, 0.95, feet=True, T=T)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        tip = clamp((T - 1.9) / 0.5)
        bottle(ctx, 960, 1150, 0.62 + 0.33 * (1 - tip), feet=False, bulge=0.8, rot=-1.42 * tip, T=T, label_col=RIV)
        if tip > 0.9:
            for j in range(5):
                circle(ctx, 700 + 60 * j, 1180 + 10 * (j % 2), 26); fill(ctx, SODA, 0.8)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1240, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1240, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY DOES IT", ("HAVE FEET?", WHITE)], T, t_fin=2.8, size=100)


# 3.27 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S BOTTLES"), (800, RIV, "RIVAL BOTTLES")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
        for c in range(3):
            rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -70, -150, 140, 150, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -620, 40, WHITE, shadow=False)
        ctx.restore()
    ctx.restore()
    label(ctx, "BEST SODA BOTTLE", W / 2, 300, pop(lt, 3.71 - 3.27), rgb=YELLOW, size=54)


# 4.84 "His boss sees the bumps. Kid, it won't even stand straight."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    factory_bg(ctx)
    bottle(ctx, 580, 1250, 1.1, feet=True, T=T)
    worker(ctx, 170, 1000, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.79 else "normal", look=1)
    if T > 5.79:
        thumb_circle(ctx, 580, 1215, 200, 90)
    ctx.restore()
    label(ctx, "BOSS", 170, 800, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT WON'T EVEN STAND STRAIGHT!", W / 2, 330, pop(lt, 6.17 - 4.84), size=46)


# 7.90 "But the kid keeps molding feet."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    factory_bg(ctx)
    for k in range(4):
        has = T > 8.3 + 0.3 * k
        bottle(ctx, 140 + 170 * k, 1250, 0.62, feet=has, T=T)
    worker(ctx, 880, 860, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.63 "The other company makes a smooth, flat bottom. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    store_bg(ctx, wall=(0.95, 0.86, 0.86))
    bottle(ctx, 330, 1250, 1.1, feet=False, T=T, label_col=RIV)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 330, 1180, 80 + 30 * tw, pop(lt, 11.21 - 9.63))
    worker(ctx, 860, 900, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 11.99:
        for k in range(3):
            icon(ctx, "❤️", 620 + k * 150, 560, 100, pop(lt, 11.99 - 9.63 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL BOTTLES", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "FLAT BOTTOM", W / 2, 420, pop(lt, 11.21 - 9.63), rgb=YELLOW, size=52)


def truck(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 90, 260, 20, 0.35)
    rrect(ctx, -300, -300, 420, 360, 16); fill_ink(ctx, col, 5)
    rrect(ctx, 130, -170, 170, 230, 16); fill_ink(ctx, mix(col, WHITE, 0.2), 5)
    rrect(ctx, 165, -140, 100, 70, 8); fill(ctx, (0.75, 0.88, 1.0))
    text(ctx, "SODA", -90, -110, 70, WHITE, shadow=False)
    for sx in (-200, -40, 220):
        circle(ctx, sx, 70, 46); fill_ink(ctx, (0.15, 0.15, 0.18), 4)
    ctx.restore()


# 12.86 "Then the trucks fill up."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.40, 0.40, 0.44))
    for k in range(5):
        if T > 12.9 + 0.12 * k:
            bottle(ctx, 120 + 90 * k, 700, 0.35, feet=k % 2 == 0, T=T, fizz=False)
    truck(ctx, 600 + 120 * clamp((T - 13.3) / 0.8), 1120, 1.0, (0.85, 0.30, 0.25))
    ctx.restore()
    label(ctx, "TO THE STORES", W / 2, 300, pop(lt, 13.33 - 12.86), rgb=YELLOW, size=58)


# 14.02 "Day one, perfect. Day three, the flat bottoms bulge out like a belly.
#        By week two, the bottles rock, tip over, and crash off the shelves, spraying soda everywhere."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.15 else (1 if T < 17.88 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    store_bg(ctx, wall=(0.95, 0.86, 0.86))
    shelf(ctx, 1210)
    for k in range(3):
        bx = 230 + 300 * k
        if stage == 0:
            bottle(ctx, bx, 1210, 0.95, feet=False, T=T, label_col=RIV)
        elif stage == 1:
            b = clamp((T - 16.77) / 0.6)
            bottle(ctx, bx, 1210, 0.95, feet=False, bulge=b, rot=0.08 * b * math.sin(T * 6 + k), T=T, label_col=RIV)
        else:
            rock = 0.2 * math.sin(T * 9 + k) * clamp((T - 18.85) / 0.4)
            fall = clamp((T - (19.9 + 0.25 * k)) / 0.5)
            yy = 1210 + 260 * clamp((T - (20.75 + 0.2 * k)) / 0.5)
            bottle(ctx, bx + 80 * fall, yy, 0.95, feet=False, bulge=1.0, rot=rock + 1.5 * fall, T=T, label_col=RIV)
    if stage == 2 and T > 21.61:
        for j in range(18):
            q = (T * 1.3 + j / 18) % 1.0
            circle(ctx, 120 + 47 * j, 1300 - 320 * q + 200 * q * q, 16); fill(ctx, SODA, 0.85 * (1 - q))
    ctx.restore()
    step = ("DAY 1", "DAY 3", "WEEK 2")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S BOTTLES", step, col=RED)
    if stage == 0 and T > 14.59:
        label(ctx, "PERFECT", W / 2, 1290, pop(lt, 14.59 - 14.02), rgb=OKG, size=58)
    if stage == 1 and T > 16.77:
        label(ctx, "BULGING", W / 2, 1290, pop(lt, 16.77 - 14.02), rgb=RED, size=58)
    if stage == 2 and T > 20.46:
        label(ctx, "CRASH!", W / 2, 1290, pop(lt, 20.46 - 14.02), rgb=RED, size=64)


# 22.95 "His bottles stand there, calm."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    store_bg(ctx)
    shelf(ctx, 1210)
    for k in range(3):
        bottle(ctx, 200 + 260 * k, 1210, 0.9, feet=True, T=T)
    worker(ctx, 930, 850, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S BOTTLES", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 24.04:
        label(ctx, "CALM", W / 2, 420, pop(lt, 24.04 - 22.95), rgb=OKG, size=60)


def big_bottle_cut(ctx, x, y, s, T, a_arrows, bottom="flat", bend=0.0):
    """Corte de la botella vista de lado, con flechas de presión saliendo hacia fuera."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, 0); ctx.line_to(-200, -560); ctx.curve_to(-200, -700, -70, -720, -70, -800)
    ctx.line_to(70, -800); ctx.curve_to(70, -720, 200, -700, 200, -560); ctx.line_to(200, 0)
    if bottom == "flat":
        ctx.curve_to(120, 240 * bend, -120, 240 * bend, -200, 0)
    else:
        ctx.curve_to(200, 240, -200, 240, -200, 0)
    ctx.close_path(); fill_ink(ctx, SODA, 6)
    for j in range(10):
        q = (T * 0.8 + j / 10) % 1.0
        circle(ctx, -150 + 33 * j, -40 - 600 * q, 9); fill(ctx, WHITE, 0.6 * (1 - q))
    if a_arrows > 0:
        pts = [(-200, -450, -330, -450), (200, -450, 330, -450), (-200, -200, -330, -200), (200, -200, 330, -200),
               (0, -820, 0, -930)]
        pts += [(0, 30 + 180 * bend, 0, 170 + 180 * bend)] if bottom == "flat" else \
            [(0, 175, 0, 300), (-140, 120, -230, 220), (140, 120, 230, 220)]
        for x0, y0, x1, y1 in pts:
            arrow(ctx, x0, y0, x1, y1, a_arrows, rgb=YELLOW, w=14)
    ctx.restore()


# 24.51 "You see, the fizz inside pushes on every inch of the bottle."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 900)
    bg_dark(ctx, T)
    big_bottle_cut(ctx, W / 2, 1130, 0.82, T, clamp((T - 25.82) / 0.6))
    ctx.restore()
    label(ctx, "THE FIZZ PUSHES", W / 2, 300, pop(lt, 25.07 - 24.51), rgb=YELLOW, size=56)
    if T > 26.71:
        label(ctx, "EVERYWHERE", W / 2, 1290, pop(lt, 26.71 - 24.51), rgb=YELLOW, size=58)


# 27.51 "A flat bottom bends out under that push."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.25)]), W / 2, 1000)
    bg_dark(ctx, T)
    big_bottle_cut(ctx, W / 2, 1000, 1.0, T, 1.0, bottom="flat", bend=clamp((T - 28.3) / 0.8))
    ctx.restore()
    label(ctx, "FLAT BOTTOM", W / 2, 300, pop(lt, 27.65 - 27.51), rgb=RED, size=58)
    if T > 28.3:
        label(ctx, "BENDS OUT", W / 2, 1290, pop(lt, 28.3 - 27.51), rgb=RED, size=58)


# 29.75 "A round bottom spreads it evenly, and the little feet give that round bottom something to stand on."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 1000)
    bg_dark(ctx, T)
    feet_a = clamp((T - 31.84) / 0.5)
    if feet_a > 0:
        ctx.save(); ctx.translate(W / 2, 1000)
        for fx in (-150, 0, 150):
            ellipse(ctx, fx, 210 + 10 * (fx == 0), 70 * feet_a, 60 * feet_a); fill_ink(ctx, SODA, 6)
        ctx.restore()
    big_bottle_cut(ctx, W / 2, 1000, 1.0, T, 1.0 if T < 31.4 else 0.0, bottom="round")
    if T > 33.42:
        ctx.rectangle(150, 1278, 780, 14); fill(ctx, (0.80, 0.80, 0.85))
    ctx.restore()
    label(ctx, "ROUND = EVEN PUSH", W / 2, 300, pop(lt, 30.25 - 29.75), rgb=OKG, size=54)
    if T > 31.84:
        label(ctx, "+ FEET TO STAND", W / 2, 420, pop(lt, 31.84 - 29.75), rgb=YELLOW, size=54)


# 33.91 "Like a balloon. It always wants to be round."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    sq = 0.45 * clamp((T - 34.3) / 0.4) * (1 - clamp((T - 35.1) / 0.5))
    ellipse(ctx, W / 2, 850, 300 * (1 + 0.6 * sq), 340 * (1 - sq)); fill_ink(ctx, (0.92, 0.25, 0.45), 6)
    ellipse(ctx, W / 2 - 110, 720, 50, 80); fill(ctx, WHITE, 0.5)
    ctx.move_to(W / 2, 1190 - 340 * sq); ctx.curve_to(W / 2 - 40, 1260, W / 2 + 40, 1300, W / 2, 1360); stroke(ctx, INKC, 5)
    if sq > 0.05:
        for sx in (-1, 1):
            rrect(ctx, W / 2 + sx * (300 * (1 + 0.6 * sq) + 60) - 40, 780, 80, 140, 30); fill_ink(ctx, (0.95, 0.80, 0.65), 5)
    ctx.restore()
    label(ctx, "BALLOON", W / 2, 300, pop(lt, 34.12 - 33.91), rgb=YELLOW, size=60)
    if T > 35.5:
        label(ctx, "ALWAYS ROUND", W / 2, 1290, pop(lt, 35.5 - 33.91), rgb=OKG, size=58)


# 36.08 "In other words, the bumps weren't a mistake. They were armor."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    store_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    bottle(ctx, W / 2, 1250, 1.0, feet=True, T=T)
    ctx.restore()
    if T < 38.09:
        stamp(ctx, "MISTAKE?", W / 2, 360, (T - 37.47) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "ARMOR", W / 2, 360, (T - 38.39) / 0.25, col=OKG, size=120)
        if T > 38.39:
            icon(ctx, "🛡️", 860, 650, 150, pop(lt, 38.39 - 36.08))


# 38.81 "That's why your soda bottle has feet."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    store_bg(ctx, wall=(0.88, 0.92, 0.96))
    bottle(ctx, W / 2, 1250, 1.35, feet=True, T=T)
    if T > 40.21:
        thumb_circle(ctx, W / 2, 1205, 240, 100)
    ctx.restore()
    label(ctx, "YOUR SODA BOTTLE", W / 2, 300, pop(lt, 39.24 - 38.81), rgb=YELLOW, size=56)


# 40.52 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.27, e2), (4.84, e3), (7.90, e4), (9.63, e5), (12.86, e6), (14.02, e7), (22.95, e8),
           (24.51, e9), (27.51, e10), (29.75, e11), (33.91, e12), (36.08, e13), (38.81, e14), (40.52, e15)]

SFX = [(0.2, "thud"), (0.65, "thud"), (1.1, "thud"), (1.65, "whoosh"), (1.80, "ding"), (2.2, "crack"),
       (3.23, "whoosh"), (3.71, "pop"), (4.80, "whoosh"), (5.79, "tick"), (6.17, "drum"), (7.86, "whoosh"),
       (8.3, "pop"), (8.6, "pop"), (8.9, "pop"), (9.59, "whoosh"), (11.21, "pop"), (11.99, "pop"),
       (12.82, "whoosh"), (13.3, "rise"), (13.98, "whoosh"), (14.59, "ding"), (15.15, "tick"), (16.77, "squish"),
       (17.88, "tick"), (20.46, "crack"), (21.61, "squish"), (22.91, "whoosh"), (24.04, "ding"), (24.47, "whoosh"),
       (25.82, "rise"), (27.47, "whoosh"), (28.3, "squish"), (29.71, "whoosh"), (31.84, "pop"), (33.87, "whoosh"),
       (34.3, "squish"), (35.5, "ding"), (37.47, "thud"), (38.39, "thud"), (38.77, "whoosh"), (40.21, "pop"),
       (40.48, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    store_bg(ctx, floor_y=1600)
    bottle(ctx, W / 2, 1560, 1.65, feet=True, T=0.3)
    thumb_circle(ctx, W / 2, 1490, 300, 120)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY DOES IT", ("HAVE FEET?", WHITE)], y=260, size=150)
