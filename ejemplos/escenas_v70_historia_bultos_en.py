"""v70 (EN) formato «historia»: por qué las rampas de los pasos de peatones tienen bultitos amarillos
(«truncated domes» / detectable warnings: una rampa lisa se nota igual que la calzada; los bultos se notan
distintos bajo el bastón o el zapato y avisan "para, aquí empieza la calle"; como las bandas sonoras del arcén, pero para los pies)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.62, 38.99)   # "You see" -> "...but for your feet."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
MANC = (0.40, 0.42, 0.55)       # abrigo del hombre del bastón
CONC = (0.80, 0.80, 0.82)       # hormigón (cara de arriba)
CONC2 = (0.62, 0.62, 0.66)      # bordillo (cara frontal)
ASPH = (0.30, 0.30, 0.34)
PLATE = (1.0, 0.80, 0.10)
DOME = (0.88, 0.66, 0.05)
CARC = (0.95, 0.62, 0.18)
TIRE = (0.12, 0.12, 0.14)

# geometría de la esquina (vista 3/4): acera alta a la izquierda, rampa, calzada a la derecha
SX, RW, SY, STY = 300, 340, 1050, 1190
DX, DY = 70, -170


def gy(x):
    """Altura del borde delantero del suelo en x."""
    if x < SX:
        return SY
    if x < SX + RW:
        return SY + (x - SX) / RW * (STY - SY)
    return STY


def foot_y(x):
    return gy(x) + DY * 0.45


def corner(ctx, T, plate=1.0, stripes=True):
    """Esquina con rampa. plate = 0..1 cuánto de la placa amarilla está puesta (0 = rampa lisa)."""
    P = pal(T)
    sky(ctx, T, P)
    # edificios al fondo
    for k, (bx, bh, bc) in enumerate(((60, 420, (0.85, 0.72, 0.62)), (360, 520, (0.72, 0.78, 0.86)), (700, 460, (0.88, 0.82, 0.70)))):
        ctx.rectangle(bx, SY + DY - bh, 300, bh + 40); fill_ink(ctx, bc, 4)
        for r in range(3):
            for c in range(3):
                rrect(ctx, bx + 30 + c * 90, SY + DY - bh + 40 + r * 120, 60, 70, 6); fill(ctx, (0.75, 0.88, 1.0))
    # calzada (todo lo de abajo)
    ctx.rectangle(-300, STY + DY, W + 700, 1400); fill(ctx, ASPH)
    if stripes:   # paso de cebra
        for k in range(6):
            x0 = SX + RW + 50 + k * 120
            ctx.move_to(x0, STY + 30); ctx.line_to(x0 + 60, STY + 30); ctx.line_to(x0 + 60 + DX * 0.9, STY + DY * 0.9 + 30 - 30)
            ctx.line_to(x0 + DX * 0.9, STY + DY * 0.9); ctx.close_path(); fill(ctx, WHITE, 0.9)
            ctx.rectangle(x0, STY + 30, 60, 330); fill(ctx, WHITE, 0.9)
    # cara frontal del bordillo
    ctx.move_to(-300, SY); ctx.line_to(SX, SY); ctx.line_to(SX + RW, STY); ctx.line_to(-300, STY); ctx.close_path(); fill_ink(ctx, CONC2, 5)
    # cara de arriba: acera
    ctx.move_to(-300, SY); ctx.line_to(SX, SY); ctx.line_to(SX + DX, SY + DY); ctx.line_to(-300 + DX, SY + DY); ctx.close_path()
    fill_ink(ctx, CONC, 5)
    for xx in range(-200, SX, 180):
        ctx.move_to(xx, SY); ctx.line_to(xx + DX, SY + DY); stroke(ctx, mix(CONC, INKC, 0.25), 3)
    # rampa
    ctx.move_to(SX, SY); ctx.line_to(SX + RW, STY); ctx.line_to(SX + RW + DX, STY + DY); ctx.line_to(SX + DX, SY + DY); ctx.close_path()
    fill_ink(ctx, mix(CONC, WHITE, 0.15), 5)
    if plate > 0:
        draw_plate(ctx, plate)


def draw_plate(ctx, p=1.0):
    x0 = SX + RW * 0.42
    x1 = x0 + (SX + RW - x0) * p
    ctx.move_to(x0, gy(x0)); ctx.line_to(x1, gy(x1)); ctx.line_to(x1 + DX, gy(x1) + DY); ctx.line_to(x0 + DX, gy(x0) + DY); ctx.close_path()
    fill_ink(ctx, PLATE, 4)
    nu, nv = 6, 5
    for i in range(nu):
        u = (i + 0.5) / nu
        x = x0 + (SX + RW - x0) * u
        if x > x1:
            continue
        for j in range(nv):
            v = (j + 0.5) / nv
            cx, cy = x + DX * v, gy(x) + DY * v
            ellipse(ctx, cx, cy + 3, 11, 6); fill(ctx, DOME)
            ellipse(ctx, cx - 2, cy, 9, 5); fill(ctx, mix(PLATE, WHITE, 0.4))


def hammer(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -190); stroke(ctx, INKC, 22); ctx.move_to(0, 0); ctx.line_to(0, -190); stroke(ctx, WOOD, 14)
    rrect(ctx, -60, -230, 120, 55, 10); fill_ink(ctx, (0.55, 0.58, 0.65), 4)
    ctx.restore()


def caneman(ctx, x, T, s=0.75, k=6, tap=0.0, mood="normal", tip_dx=170):
    """Hombre con gafas oscuras y bastón blanco (punta roja). Pies sobre el suelo en x."""
    y = foot_y(x) - 300 * s
    worker(ctx, x, y, s, T, col=MANC, k=k, mood=mood, hat_kind="none", arm=0.2)
    bob = 5 * math.sin(T * 5 + k)
    hy = y + bob
    # gafas
    for sx in (-1, 1):
        rrect(ctx, x + (sx * 22 - 18) * s, hy - 14 * s, 36 * s, 24 * s, 8 * s); fill(ctx, (0.08, 0.08, 0.10))
    ctx.move_to(x - 4 * s, hy - 4 * s); ctx.line_to(x + 4 * s, hy - 4 * s); stroke(ctx, INKC, 4 * s)
    # bastón
    hx, hyy = x + 100 * s, hy + 135 * s
    tx = x + tip_dx * s + 25 * s * math.sin(T * 6) * (1 - tap)
    ty = foot_y(tx) + 5
    ctx.move_to(hx, hyy); ctx.line_to(tx, ty); stroke(ctx, INKC, 13 * s + 4)
    ctx.move_to(hx, hyy); ctx.line_to(tx, ty); stroke(ctx, WHITE, 13 * s)
    mx, my = hx + (tx - hx) * 0.82, hyy + (ty - hyy) * 0.82
    ctx.move_to(mx, my); ctx.line_to(tx, ty); stroke(ctx, RED, 13 * s)
    return tx, ty


def taps(ctx, x, y, T, a=1.0):
    ph = (T * 3) % 1.0
    for r in (0, 1):
        q = (ph + r * 0.5) % 1.0
        ellipse(ctx, x, y, 20 + 60 * q, 8 + 22 * q); stroke(ctx, YELLOW, 6, a * (1 - q))


def car_side(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 230, 18, 0.35)
    ctx.new_path(); ctx.move_to(-250, -40); ctx.line_to(-250, -110); ctx.curve_to(-200, -125, -150, -130, -110, -135)
    ctx.curve_to(-70, -215, 70, -215, 110, -135); ctx.line_to(210, -120); ctx.curve_to(250, -110, 262, -80, 262, -40)
    ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.new_path(); ctx.move_to(-85, -138); ctx.curve_to(-55, -195, 55, -195, 85, -138); ctx.close_path()
    fill_ink(ctx, (0.75, 0.90, 1.0), 4)
    for wx in (-160, 170):
        circle(ctx, wx, -40, 50); fill_ink(ctx, TIRE, 5)
        circle(ctx, wx, -40, 20); fill(ctx, (0.75, 0.75, 0.80))
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico clava a martillazos la placa amarilla de bultos en la rampa (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), 520, 1000)
    corner(ctx, T, plate=1.0)
    ph = abs(math.sin(T * 5.0))
    px = SX + RW * 0.75
    worker(ctx, 860, foot_y(860) - 300 * 0.95, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    hammer(ctx, 880, foot_y(860) - 160, -1.1 - 0.9 * ph, 1.0)
    if ph < 0.25:   # golpe: chispitas y polvo
        for j in range(6):
            a = j / 6 * math.pi
            ctx.move_to(px + 40 * math.cos(a), gy(px) - 60 - 40 * math.sin(a)); ctx.line_to(px + 80 * math.cos(a), gy(px) - 60 - 80 * math.sin(a))
            stroke(ctx, YELLOW, 7)
    ctx.restore()


# 0.03 "This guy glued yellow bumps on his sidewalk on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.35, 1.25)
    else:   # corte: con bultos el hombre para en el borde ✓ / rampa lisa, baja a la calzada ✗
        ctx.set_source_rgb(0.12, 0.12, 0.16); ctx.paint()
        for (cy, plate, ok, t0) in ((640, 1.0, True, 1.85), (1110, 0.0, False, 2.05)):
            ctx.save(); rrect(ctx, 30, cy - 228, W - 60, 456, 30); ctx.clip()
            ctx.translate(W / 2, cy); ctx.scale(0.78, 0.78); ctx.translate(-560, -1000)
            corner(ctx, T, plate=plate)
            if ok:
                tx, ty = caneman(ctx, SX + RW * 0.22, T, s=0.7, tap=1.0, tip_dx=210, mood="feliz")
                taps(ctx, tx, ty, T)
            else:
                caneman(ctx, SX + RW + 80, T, s=0.7, k=3, mood="shock")
            ctx.restore()
            rrect(ctx, 30, cy - 228, W - 60, 456, 30); stroke(ctx, WHITE, 8)
            check(ctx, 930, cy - 110, 1.1, pop(lt, t0), ok=ok)
    gancho(ctx, ["WHY ARE THESE", ("BUMPS HERE?", WHITE)], T, t_fin=2.8, size=92)


def crew_sign(ctx, x, y, col, name):
    rrect(ctx, x - 170, y - 50, 340, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, x, y - 10, 40, WHITE, shadow=False)


# 3.31 "See, two crews build city crosswalks."
def e2(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    corner(ctx, T, plate=0.0)
    worker(ctx, 150, foot_y(150) - 240, 0.8, T, col=KID, k=1, mood="feliz", hat=YELLOW)
    worker(ctx, 900, foot_y(900) - 240, 0.8, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95), hat_kind="cap")
    ctx.restore()
    crew_sign(ctx, 230, 600, KID, "KID'S CREW")
    crew_sign(ctx, 850, 600, RIV, "RIVAL CREW")
    label(ctx, "CITY CROSSWALKS", W / 2, 300, pop(lt, 4.51 - 3.31), rgb=YELLOW, size=56)


# 5.52 "His boss sees the bumps. Kid, people are gonna trip."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), 560, 1000)
    corner(ctx, T, plate=1.0)
    worker(ctx, 150, foot_y(150) - 300, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.49 else "normal", look=1)
    if T > 6.49:
        thumb_circle(ctx, SX + RW * 0.72 + DX / 2, gy(SX + RW * 0.72) + DY / 2, 170, 110)
    ctx.restore()
    label(ctx, "BOSS", 150, 610, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, PEOPLE ARE GONNA TRIP!", W / 2, 330, pop(lt, 6.99 - 5.52), size=44)


# 8.35 "But the kid keeps gluing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), 520, 1000)
    corner(ctx, T, plate=ease(clamp((T - 8.4) / 1.0)))
    ph = abs(math.sin(T * 6.0))
    worker(ctx, 860, foot_y(860) - 285, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    hammer(ctx, 880, foot_y(860) - 160, -1.1 - 0.9 * ph, 1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.73 "The other crew pours a perfect, smooth ramp. Clean. Easy. Everybody loves it."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), 520, 1000)
    corner(ctx, T, plate=0.0)
    worker(ctx, 900, foot_y(900) - 240, 0.8, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95), hat_kind="cap")
    for j in range(3):   # brillo de rampa lisa
        q = (T * 1.5 + j / 3) % 1.0
        text(ctx, "✦", SX + 80 + j * 90 + DX / 2, gy(SX + 80 + j * 90) + DY / 2 - 10, 40 + 30 * q, WHITE, a=1 - q, shadow=False)
    if T > 13.08:
        for k in range(3):
            icon(ctx, "❤️", 250 + k * 280, 700, 100, pop(lt, 13.1 - 9.73 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL: SMOOTH RAMP", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    if T > 12.43:
        label(ctx, "CLEAN" if T < 12.83 else "CLEAN · EASY", W / 2, 420, pop(lt, 12.43 - 9.73), rgb=YELLOW, size=50)


# 14.15 "Then people start walking. Day one, a man with a white cane slows down. Week one, he can't find
#        where the sidewalk ends. By month one, he steps right into traffic. Honk!"
def e6(ctx, lt, dur, T):
    stage = 0 if T < 15.34 else (1 if T < 17.73 else (2 if T < 20.14 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 1000)
    corner(ctx, T, plate=0.0)
    mx = (120 + 120 * clamp((T - 14.2) / 3.0), 280 + 120 * clamp((T - 15.4) / 2.2), SX + RW * 0.7 + 60 * clamp((T - 17.8) / 2.2),
          SX + RW + 60 + 30 * clamp((T - 20.2) / 1.0))[stage]
    if stage == 3:
        cx = 1400 - 540 * ease(clamp((T - 21.0) / 1.3))
        car_side(ctx, cx, STY + 250, 0.7, CARC)
    caneman(ctx, mx, T, s=0.7, k=5, mood="shock" if stage == 3 and T > 22.4 else "normal")
    if stage == 2:
        text(ctx, "?", mx + 20, foot_y(mx) - 300, 120, WHITE, a=pop(lt, 18.5 - 14.15))
    if stage == 3 and T > 22.59:
        text(ctx, "HONK!", 860, STY - 20, 80, YELLOW, a=pop(lt, 22.59 - 14.15))
    ctx.restore()
    step = ("GO!", "DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "SMOOTH RAMP", step, col=RED)


# 23.11 "His boss checks the kid's corner. The cane taps the bumps, and the man stops right at the edge."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), 560, 1000)
    corner(ctx, T, plate=1.0)
    mx = 180 + (SX + RW * 0.22 - 180) * ease(clamp((T - 23.2) / 1.8))
    tap = 1.0 if T > 25.08 else 0.0
    tx, ty = caneman(ctx, mx, T, s=0.7, k=5, tap=tap, mood="feliz" if T > 26.57 else "normal", tip_dx=210)
    if T > 25.08:
        taps(ctx, tx, ty, T)
    worker(ctx, 930, foot_y(930) - 270, 0.9, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 26.5 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S CORNER", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 25.08:
        label(ctx, "TAP TAP", W / 2, 420, pop(lt, 25.08 - 23.11), rgb=YELLOW, size=50)
    if T > 26.57:
        label(ctx, "STOPS AT THE EDGE", W / 2, 540, pop(lt, 26.57 - 23.11), rgb=OKG, size=50)


def texture_card(ctx, x, y, w, h, kind, a=1.0):
    """Primer plano del tacto: liso (rampa), áspero (calle) o bultos."""
    rrect(ctx, x - w / 2, y - h / 2, w, h, 26)
    fill_ink(ctx, {"smooth": mix(CONC, WHITE, 0.15), "street": (0.42, 0.42, 0.46), "bumps": PLATE}[kind], 5, a)
    if kind == "bumps":
        for i in range(4):
            for j in range(3):
                cx, cy = x - w / 2 + (i + 0.5) * w / 4, y - h / 2 + (j + 0.5) * h / 3
                circle(ctx, cx, cy, 22); fill(ctx, DOME, a)
                circle(ctx, cx - 6, cy - 6, 10); fill(ctx, mix(PLATE, WHITE, 0.5), a)
    elif kind == "street":
        for i in range(30):
            circle(ctx, x - w / 2 + 20 + (i * 37) % (w - 40), y - h / 2 + 20 + (i * 53) % (h - 40), 4); fill(ctx, (0.45, 0.45, 0.50), a)


# 27.62 "You see, if you can't see the curb, a smooth ramp feels exactly like the street."  (azul)
def e8(ctx, lt, dur, T):
    ctx.set_source_rgb(0.20, 0.26, 0.42); ctx.paint()
    a1 = pop(lt, 29.54 - 27.62)
    texture_card(ctx, 290, 860, 380, 300, "smooth", a1)
    label(ctx, "SMOOTH RAMP", 290, 650, a1, rgb=WHITE, size=44)
    a2 = pop(lt, 31.17 - 27.62)
    texture_card(ctx, 790, 860, 380, 300, "street", a2)
    label(ctx, "STREET", 790, 650, a2, rgb=WHITE, size=44)
    if T > 30.09:
        text(ctx, "=", W / 2, 860, 140, YELLOW, a=pop(lt, 30.09 - 27.62))
        label(ctx, "FEELS THE SAME", W / 2, 1180, pop(lt, 30.50 - 27.62), rgb=RED, size=56)
    label(ctx, "CAN'T SEE THE CURB?", W / 2, 330, pop(lt, 28.21 - 27.62), rgb=YELLOW, size=54)


# 31.79 "Those bumps feel totally different under a cane or a shoe, so they mean stop, the road starts here."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 900)
    ctx.set_source_rgb(0.20, 0.26, 0.42); ctx.paint()
    texture_card(ctx, W / 2, 900, 760, 460, "bumps")
    # punta del bastón botando sobre los bultos
    tx = W / 2 - 200 + 400 * ((T * 0.5) % 1.0)
    jump = 30 * abs(math.sin(T * 14))
    ctx.move_to(tx - 260, 420); ctx.line_to(tx, 760 - jump); stroke(ctx, INKC, 26); ctx.move_to(tx - 260, 420); ctx.line_to(tx, 760 - jump); stroke(ctx, WHITE, 18)
    ctx.move_to(tx - 50, 760 - jump - 60 * 0.7); ctx.line_to(tx, 760 - jump); stroke(ctx, RED, 18)
    if T > 34.2:
        icon(ctx, "👟", W / 2 + 240, 1020, 220, pop(lt, 34.30 - 31.79))
    ctx.restore()
    label(ctx, "FEELS DIFFERENT", W / 2, 330, pop(lt, 33.12 - 31.79), rgb=YELLOW, size=56)
    if T > 35.48:
        label(ctx, "STOP · ROAD STARTS HERE", W / 2, 1230, pop(lt, 35.48 - 31.79), rgb=OKG, size=50)


# 36.86 "Like the rumble strip on a highway, but for your feet."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    ctx.rectangle(-300, -300, W + 600, 2600); fill(ctx, (0.42, 0.68, 0.38))
    ctx.rectangle(180, -300, 720, 2600); fill_ink(ctx, ASPH, 5)
    ctx.rectangle(820, -300, 14, 2600); fill(ctx, WHITE)
    sc = T * 600
    for j in range(-2, 40):
        yy = j * 60 + (sc % 60)
        rrect(ctx, 845, yy, 50, 26, 8); fill(ctx, (0.12, 0.12, 0.15))
    for k in range(-2, 16):
        yy = k * 200 + (sc % 200)
        ctx.rectangle(530, yy, 18, 110); fill(ctx, (1.0, 0.85, 0.2))
    # coche visto desde arriba con la rueda sobre las bandas
    ctx.save(); ctx.translate(800 + 6 * math.sin(T * 40), 900)
    soft_shadow(ctx, 0, 10, 110, 190, 0.35)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rrect(ctx, sx * 95 - 18, sy * 110 - 40, 36, 80, 12); fill_ink(ctx, TIRE, 3)
    rrect(ctx, -90, -190, 180, 380, 60); fill_ink(ctx, CARC, 5)
    rrect(ctx, -70, -110, 140, 70, 18); fill(ctx, (0.65, 0.82, 1.0))
    ctx.restore()
    ctx.restore()
    text(ctx, "BRRR", 640, 640, 70, YELLOW, a=pop(lt, 37.16 - 36.86))
    label(ctx, "RUMBLE STRIP", W / 2, 330, pop(lt, 37.16 - 36.86), rgb=YELLOW, size=56)
    if T > 38.24:
        label(ctx, "BUT FOR YOUR FEET", W / 2, 1220, pop(lt, 38.24 - 36.86), rgb=WHITE, size=52)


# 38.99 "In other words, the bumps weren't for tripping. They were a warning."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.1, dur=dur), 560, 1000)
    corner(ctx, T, plate=1.0)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    ctx.restore()
    if T < 41.4:
        stamp(ctx, "FOR TRIPPING?", W / 2, 330, (T - 40.70) / 0.25, col=RED, size=100)
    else:
        stamp(ctx, "A WARNING", W / 2, 330, (T - 41.52) / 0.25, col=OKG, size=110)


# 42.01 "That's why every crosswalk ramp has yellow bumps."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.15)]), 560, 1000)
    corner(ctx, T, plate=1.0)
    if T > 43.4:
        thumb_circle(ctx, SX + RW * 0.72 + DX / 2, gy(SX + RW * 0.72) + DY / 2, 180, 115)
    ctx.restore()
    label(ctx, "EVERY CROSSWALK", W / 2, 300, pop(lt, 42.43 - 42.01), rgb=YELLOW, size=56)


# 44.48 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.25, 1.35, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.31, e2), (5.52, e3), (8.35, e4), (9.73, e5), (14.15, e6), (23.11, e7), (27.62, e8),
           (31.79, e9), (36.86, e10), (38.99, e11), (42.01, e12), (44.48, e13)]

SFX = [(0.2, "thud"), (0.8, "thud"), (1.4, "thud"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (3.25, "whoosh"),
       (4.51, "pop"), (6.49, "tick"), (6.99, "drum"), (8.6, "thud"), (9.2, "thud"), (9.7, "whoosh"), (12.43, "pop"),
       (13.1, "pop"), (14.1, "whoosh"), (15.34, "tick"), (18.5, "pop"), (21.0, "whoosh"), (22.59, "drum"), (23.05, "whoosh"),
       (25.08, "tick"), (26.57, "ding"), (27.55, "whoosh"), (30.09, "thud"), (31.75, "whoosh"), (33.12, "tick"),
       (35.48, "ding"), (36.8, "whoosh"), (37.16, "rise"), (38.95, "thud"), (40.70, "thud"), (41.52, "thud"),
       (41.95, "whoosh"), (43.4, "pop"), (44.4, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.55, 560, 1020)
    corner(ctx, 10.0, plate=1.0)
    thumb_circle(ctx, SX + RW * 0.72 + DX / 2, gy(SX + RW * 0.72) + DY / 2, 175, 112)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THESE", ("BUMPS?", WHITE)], y=260, size=175)
