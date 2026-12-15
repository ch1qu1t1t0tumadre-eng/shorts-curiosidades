"""v97 (EN) formato «historia»: por qué las tiritas tienen agujeritos.
Las perforaciones de la tira adhesiva dejan salir el vapor de agua y el sudor de la piel: sin ellas la humedad
queda atrapada, la piel se macera (blanca y arrugada) y el adhesivo se suelta; la almohadilla sigue tapando la
herida. Fuentes: Biology Insights «Why do bandages have holes?» («allowing trapped water vapor to escape»);
e-firstaidsupplies «Why do Band-Aids have holes?» («the moisture underneath ... to naturally evaporate»)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(23.13, 35.74)   # "You see" -> "...steamy bathroom."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TAN = (0.93, 0.74, 0.55)
TAN_D = (0.80, 0.60, 0.42)
PAD = (0.98, 0.96, 0.92)
SKIN = (0.96, 0.78, 0.64)
SKIN_W = (0.96, 0.95, 0.92)
VAP = (0.85, 0.93, 1.0)
CLINIC = (0.88, 0.94, 0.96)


def clinic_bg(ctx, floor_y=1380):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, CLINIC)
    for y in range(-300, floor_y, 180):
        ctx.rectangle(-300, y, W + 600, 6); fill(ctx, mix(CLINIC, INKC, 0.05))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.62, 0.70, 0.74), 5)


def bandage(ctx, x, y, s, holes=1.0, rot=0.0, peel=0.0, shine=False, holes_upto=1.0):
    """Tirita centrada en (x, y), 600x200 a escala 1. holes 0..1 = opacidad de agujeros;
    holes_upto 0..1 = hasta dónde (de izquierda a derecha) hay agujeros. peel: la punta derecha se levanta."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 110, 280, 18, 0.25)
    # parte izquierda + centro
    rrect(ctx, -300, -100, 420 if peel > 0 else 600, 200, 100 if peel == 0 else 90); fill_ink(ctx, TAN, 5)
    if peel > 0:
        ctx.save(); ctx.translate(110, 0); ctx.rotate(-0.9 * peel)
        rrect(ctx, -20, -100, 210, 200, 90); fill_ink(ctx, TAN, 5)
        ctx.restore()
    rrect(ctx, -110, -80, 220, 160, 20); fill_ink(ctx, PAD, 4)
    if shine:
        ctx.rectangle(-280, -70, 560, 22); fill(ctx, WHITE, 0.45)
    if holes > 0:
        for i in range(-5, 6):
            for j in range(-1, 2):
                hx = 50 * i; hy = 55 * j
                if abs(hx) < 125:
                    continue
                if peel > 0 and hx > 100:
                    continue
                if (hx + 300) / 600 > holes_upto:
                    continue
                circle(ctx, hx, hy, 9); fill(ctx, TAN_D, holes)
    ctx.restore()


def arm(ctx, x, y, s, T, kind="holes", wet=0.0, white=0.0, peel=0.0, vapor=0.0):
    """Antebrazo horizontal con tirita. kind: holes | sealed."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -460, -120, 920, 240, 120); fill_ink(ctx, SKIN, 6)
    circle(ctx, 470, 0, 130); fill_ink(ctx, SKIN, 6)
    for k in range(4):
        rrect(ctx, 520, -110 + 60 * k, 110, 46, 23); fill_ink(ctx, SKIN, 5)
    if white > 0:
        rrect(ctx, -230, -95, 460, 190, 90); fill(ctx, SKIN_W, white)
        for k in range(5):
            ctx.move_to(-200 + 90 * k, -70); ctx.curve_to(-180 + 90 * k, -20, -220 + 90 * k, 20, -200 + 90 * k, 70)
            stroke(ctx, (0.80, 0.78, 0.74), 4, white)
    bandage(ctx, 0, 0, 0.72, holes=1.0 if kind == "holes" else 0.0, peel=peel, shine=kind == "sealed")
    if wet > 0:
        for k in range(7):
            circle(ctx, -170 + 55 * k, 20 + 25 * math.sin(k * 2.1), 11 * wet); fill(ctx, (0.55, 0.78, 1.0), 0.85)
    if vapor > 0:
        for k in range(6):
            q = (T * 0.9 + k / 6) % 1.0
            vx = -180 + 70 * k + 15 * math.sin(T * 3 + k)
            ctx.move_to(vx, -80 - 220 * q); ctx.curve_to(vx + 20, -110 - 220 * q, vx - 20, -140 - 220 * q, vx, -170 - 220 * q)
            stroke(ctx, VAP, 10, vapor * (1 - q))
    ctx.restore()


def spike_roller(ctx, x, y, T):
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -150, -45, 300, 90, 40); fill_ink(ctx, (0.62, 0.64, 0.70), 5)
    for k in range(7):
        px = -130 + 43 * k + (T * 120) % 43
        if -140 < px < 140:
            ctx.move_to(px - 10, 45); ctx.line_to(px, 75); ctx.line_to(px + 10, 45); fill_ink(ctx, (0.85, 0.86, 0.90), 3)
    ctx.move_to(150, 0); ctx.line_to(260, -110); ctx.line_to(360, -110); stroke(ctx, INKC, 18)
    rrect(ctx, 330, -135, 120, 50, 20); fill_ink(ctx, (0.25, 0.50, 0.85), 4)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico pasa un rodillo de pinchos por una tirita gigante y le hace agujeritos."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    clinic_bg(ctx)
    q = 0.5 + 0.5 * math.sin(T * 2.6)
    rx = 160 + 760 * q
    bandage(ctx, W / 2, 1050, 1.45, holes=1.0, rot=-0.08, holes_upto=1.0)
    spike_roller(ctx, rx - 120, 860 + 50 * (rx - W / 2) / 1000, T)
    worker(ctx, 880, 430, 0.75, T, col=KID, k=1, mood="feliz", arm=0.9, hat_kind="cap")
    ctx.restore()


# 0.03 "This guy poked tiny holes in every bandage on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.60:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: brazo con tirita agujereada ✓ / tirita sellada, piel blanca y despegada ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.60, [(0, 1.06), (dur - 1.60, 1.0)]), W / 2, 950)
        clinic_bg(ctx)
        ctx.restore()
        arm(ctx, 470, 680, 0.75, T, kind="holes", vapor=1.0)
        arm(ctx, 470, 1100, 0.75, T, kind="sealed", wet=1.0, white=clamp((T - 1.8) / 0.6),
            peel=clamp((T - 2.2) / 0.5))
        check(ctx, 960, 680, 1.3, pop(lt, 1.75), ok=True)
        check(ctx, 960, 1100, 1.3, pop(lt, 1.95), ok=False)
    gancho(ctx, ["WHY THE", ("TINY HOLES?", WHITE)], T, t_fin=2.9, size=110)


# 3.50 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    for bx, col, name in ((280, KID, "KID'S COMPANY"), (800, RIV, "RIVAL COMPANY")):
        ctx.save(); ctx.translate(bx, 1250); ctx.scale(0.9, 0.9)
        ctx.rectangle(-220, -520, 440, 520); fill_ink(ctx, (0.95, 0.95, 0.95), 5)
        for k in range(3):
            rrect(ctx, -180 + 125 * k, -440, 100, 120, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
        rrect(ctx, -60, -170, 120, 170, 8); fill_ink(ctx, (0.45, 0.45, 0.50), 4)
        rrect(ctx, -215, -620, 430, 80, 16); fill_ink(ctx, col, 4)
        text(ctx, name, 0, -580, 34, WHITE, shadow=False)
        ctx.restore()
    bandage(ctx, W / 2, 800, 0.55, holes=0.0)
    ctx.restore()
    label(ctx, "BEST BANDAGE", W / 2, 300, pop(lt, 4.52 - 3.50), rgb=YELLOW, size=56)


# 5.03 "His boss sees the holes. Kid, the germs will walk right in."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    clinic_bg(ctx)
    bandage(ctx, 650, 1030, 0.95, holes=1.0)
    worker(ctx, 190, 900, 0.95, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.07 else "normal", look=1)
    if T > 6.98:
        for k in range(3):
            icon(ctx, "🦠", 520 + 130 * k, 820 - 30 * k, 80, pop(lt, 6.98 - 5.03 + 0.12 * k))
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THE GERMS WILL WALK RIGHT IN!", W / 2, 330, pop(lt, 6.40 - 5.03), size=46)


# 8.17 "But the kid keeps poking."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.12), (dur, 1.03)]), W / 2, 950)
    clinic_bg(ctx)
    for k in range(3):
        hu = clamp((T - (8.4 + 0.3 * k)) / 0.3)
        bandage(ctx, 380, 760 + 220 * k, 0.75, holes=1.0 if hu > 0 else 0.0, holes_upto=hu)
    worker(ctx, 880, 820, 0.8, T, col=KID, k=1, mood="feliz", arm=1.0, hat_kind="cap")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.63 "The other company makes a solid, sealed strip. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    clinic_bg(ctx)
    bandage(ctx, 420, 1050, 0.95, holes=0.0, shine=True)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 420, 830, 90 + 30 * tw, pop(lt, 11.35 - 9.63))
    worker(ctx, 900, 820, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="cap")
    if T > 12.20:
        for k in range(3):
            icon(ctx, "❤️", 700 + k * 130, 560, 90, pop(lt, 12.20 - 9.63 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL BANDAGE", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SOLID & SEALED", W / 2, 420, pop(lt, 11.35 - 9.63), rgb=YELLOW, size=52)


# 13.00 "Then people start wearing them."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    clinic_bg(ctx)
    k = clamp((T - 13.3) / 0.6)
    arm(ctx, 480, 900, 1.0, T, kind="sealed")
    ctx.restore()
    label(ctx, "ON THE ARM", W / 2, 300, pop(lt, 13.96 - 13.00), rgb=YELLOW, size=56)


# 14.38 "Hour one, perfect. Hour six, sweat gets trapped underneath.
#        By day two, the skin turns white and wrinkly, and the strip slides right off."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.61 else (1 if T < 17.91 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    clinic_bg(ctx)
    wet = 0.0 if stage == 0 else (clamp((T - 16.38) / 0.5) if stage == 1 else 1.0)
    white = 0.0 if stage < 2 else clamp((T - 19.07) / 0.6)
    peel = 0.0 if stage < 2 else clamp((T - 20.86) / 0.6)
    arm(ctx, 480, 900, 1.0, T, kind="sealed", wet=wet, white=white, peel=peel)
    ctx.restore()
    step = ("HOUR 1", "HOUR 6", "DAY 2")[stage]
    cal(ctx, W / 2, 230, 0.6, "RIVAL BANDAGE", step, col=RED)
    if stage == 0 and T > 15.21:
        label(ctx, "PERFECT", W / 2, 1300, pop(lt, 15.21 - 14.38), rgb=OKG, size=58)
    if stage == 1 and T > 16.38:
        label(ctx, "TRAPPED SWEAT", W / 2, 1300, pop(lt, 16.38 - 14.38), rgb=RED, size=58)
    if stage == 2 and T > 19.43 and T < 20.86:
        label(ctx, "WHITE & WRINKLY", W / 2, 1300, pop(lt, 19.43 - 14.38), rgb=RED, size=56)
    if stage == 2 and T > 20.86:
        label(ctx, "IT FALLS OFF", W / 2, 1300, pop(lt, 20.86 - 14.38), rgb=RED, size=58)


# 21.92 "His bandages stay put."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    clinic_bg(ctx)
    arm(ctx, 480, 900, 1.0, T, kind="holes", vapor=1.0)
    ctx.restore()
    label(ctx, "THE KID'S BANDAGE", W / 2, 300, pop(lt, 0.15), rgb=(0.35, 0.60, 1.0), size=50)
    if T > 22.53:
        label(ctx, "STAYS PUT", W / 2, 1300, pop(lt, 22.53 - 21.92), rgb=OKG, size=58)


def skin_cut(ctx, T, cover=None, vapor=1.0, trapped=0.0, lift=0.0):
    """Piel en corte (capas) con vapor que sube. cover: None | sealed | holes."""
    ctx.rectangle(-300, 1000, W + 600, 600); fill_ink(ctx, SKIN, 6)
    ctx.rectangle(-300, 1150, W + 600, 500); fill(ctx, (0.92, 0.62, 0.55))
    ctx.rectangle(-300, 1000, W + 600, 30); fill(ctx, mix(SKIN, SKIN_W, trapped))
    # herida
    ctx.move_to(470, 1000); ctx.line_to(540, 1070); ctx.line_to(610, 1000); fill(ctx, (0.80, 0.20, 0.22))
    yb = 930 - 60 * lift
    if cover:
        if cover == "sealed":
            ctx.save(); ctx.translate(840, yb); ctx.rotate(-0.25 * lift); ctx.translate(-840, -yb)
        rrect(ctx, 140, yb, 800, 50, 20); fill_ink(ctx, TAN, 5)
        if cover == "sealed":
            ctx.restore()
        rrect(ctx, 400, yb + 50, 280, 30, 8); fill_ink(ctx, PAD, 4)
        if cover == "holes":
            for k in range(12):
                hx = 170 + 64 * k
                if 380 < hx < 700:
                    continue
                ctx.rectangle(hx, yb - 2, 16, 54); fill(ctx, CLINIC)
    # vapor
    for k in range(10):
        q = (T * 0.8 + k / 10) % 1.0
        vx = 180 + 75 * k
        if cover == "sealed":
            vy = 990 - 40 * q
            circle(ctx, vx, vy, 10 + 6 * trapped); fill(ctx, (0.55, 0.78, 1.0), 0.8 * vapor)
        else:
            if cover == "holes" and 380 < vx < 700:
                continue
            if cover == "holes":
                vx = 170 + 64 * round((vx - 170) / 64) + 8
            vy = 990 - 600 * q
            ctx.move_to(vx, vy); ctx.curve_to(vx + 20, vy - 30, vx - 20, vy - 60, vx, vy - 90)
            stroke(ctx, VAP, 10, vapor * (1 - q))


# 23.13 "You see, your skin is always letting out water vapor."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    skin_cut(ctx, T, cover=None, vapor=pop(lt, 24.43 - 23.13))
    ctx.restore()
    label(ctx, "YOUR SKIN", W / 2, 1300, pop(lt, 23.75 - 23.13), rgb=YELLOW, size=58)
    if T > 24.96:
        label(ctx, "WATER VAPOR", W / 2, 300, pop(lt, 24.96 - 23.13), rgb=VAP, size=60)


# 25.64 "Seal it in, and the skin soaks like a finger in the bath. It gets soft, and the glue lets go."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    skin_cut(ctx, T, cover="sealed", trapped=clamp((T - 26.9) / 0.8), lift=clamp((T - 29.4) / 0.6))
    if 27.55 < T < 28.32:
        icon(ctx, "🛁", 860, 600, 170, pop(lt, 27.55 - 25.64))
    ctx.restore()
    label(ctx, "SEALED IN", W / 2, 300, pop(lt, 25.64 - 25.64 + 0.1), rgb=RED, size=58)
    if T > 26.90 and T < 29.40:
        label(ctx, "SKIN SOAKS", W / 2, 1300, pop(lt, 26.90 - 25.64), rgb=RED, size=58)
    if T > 29.40:
        label(ctx, "GLUE LETS GO", W / 2, 1300, pop(lt, 29.40 - 25.64), rgb=RED, size=58)


# 30.23 "The tiny holes let that vapor escape, while the pad still covers the cut."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    skin_cut(ctx, T, cover="holes", vapor=pop(lt, 31.34 - 30.23))
    if T > 32.44:
        thumb_circle(ctx, 540, 1000, 200, 110)
    ctx.restore()
    label(ctx, "TINY HOLES", W / 2, 300, pop(lt, 30.38 - 30.23), rgb=YELLOW, size=58)
    if T > 31.85 and T < 32.44:
        label(ctx, "VAPOR ESCAPES", W / 2, 1300, pop(lt, 31.85 - 30.23), rgb=OKG, size=58)
    if T > 32.44:
        label(ctx, "PAD COVERS THE CUT", W / 2, 1300, pop(lt, 32.44 - 30.23), rgb=OKG, size=54)


# 33.78 "Like opening a window in a steamy bathroom."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.80, 0.88, 0.90))
    op = clamp((T - 34.4) / 0.6)
    rrect(ctx, 290, 420, 500, 620, 14); fill_ink(ctx, (0.55, 0.78, 1.0), 7)
    ctx.save(); ctx.translate(290, 420); ctx.rotate(-0.7 * op)
    rrect(ctx, 0, 0, 250, 620, 8); fill_ink(ctx, (0.90, 0.96, 1.0), 6)
    ctx.restore()
    for k in range(9):
        q = (T * 0.7 + k / 9) % 1.0
        sx = 150 + 90 * k
        sy = 1300 - 700 * q
        if op > 0.3:
            sx = sx + (540 - sx) * q * op
            sy = 1300 - 900 * q
        circle(ctx, sx, sy, 60 + 30 * q); fill(ctx, WHITE, 0.75 * (1 - q) * (1 - 0.4 * op))
    ctx.restore()
    label(ctx, "STEAMY BATHROOM", W / 2, 300, pop(lt, 34.93 - 33.78), rgb=YELLOW, size=58)


# 35.74 "In other words, the holes weren't a flaw. They were vents."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    clinic_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    bandage(ctx, W / 2, 1000, 1.5, holes=1.0)
    ctx.restore()
    if T < 37.77:
        stamp(ctx, "A FLAW?", W / 2, 420, (T - 37.36) / 0.25, col=RED, size=110)
    else:
        stamp(ctx, "VENTS", W / 2, 420, (T - 38.48) / 0.25, col=OKG, size=120)


# 38.70 "That's why your bandage has tiny holes."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    clinic_bg(ctx)
    bandage(ctx, W / 2, 1000, 1.5, holes=1.0)
    if T > 39.84:
        thumb_circle(ctx, 290, 1000, 140, 170)
    ctx.restore()
    label(ctx, "YOUR BANDAGE", W / 2, 300, pop(lt, 39.20 - 38.70), rgb=YELLOW, size=58)


# 40.88 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.50, e2), (5.03, e3), (8.17, e4), (9.63, e5), (13.00, e6), (14.38, e7), (21.92, e8),
           (23.13, e9), (25.64, e10), (30.23, e11), (33.78, e12), (35.74, e13), (38.70, e14), (40.88, e15)]

SFX = [(0.3, "tick"), (0.8, "tick"), (1.56, "whoosh"), (1.75, "ding"), (1.95, "thud"),
       (3.46, "whoosh"), (4.52, "pop"), (4.99, "whoosh"), (6.07, "tick"), (6.40, "drum"), (8.13, "whoosh"),
       (8.4, "pop"), (8.7, "pop"), (9.0, "pop"), (9.59, "whoosh"), (11.35, "pop"), (12.20, "pop"),
       (12.96, "whoosh"), (14.34, "whoosh"), (15.21, "ding"), (16.38, "plop"), (19.43, "squish"), (20.86, "thud"),
       (21.88, "whoosh"), (22.53, "ding"), (23.09, "whoosh"), (24.96, "rise"), (25.60, "whoosh"), (29.40, "crack"),
       (30.19, "whoosh"), (31.85, "rise"), (32.44, "pop"), (33.74, "whoosh"), (34.4, "squish"),
       (35.70, "whoosh"), (37.36, "thud"), (38.48, "thud"), (38.66, "whoosh"), (39.84, "pop"), (40.84, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    clinic_bg(ctx, floor_y=1700)
    bandage(ctx, W / 2, 1150, 1.65, holes=1.0, rot=-0.08)
    thumb_circle(ctx, 250, 1170, 150, 190)
    thumb_arrow(ctx, 420, 760, 290, 950)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("TINY HOLES?", WHITE)], y=260, size=150)
