"""v84 (EN) formato «historia»: por qué las tapas de los tarros tienen un botón (safety button).
El tarro se cierra al vacío: la presión de fuera empuja el botón hacia abajo. Si entra aire (cierre roto o comida
estropeada), el vacío desaparece y el botón salta: aviso de que el contenido puede no ser seguro. Es el «pop» al abrir.
Fuentes: Tedium (historia del botón de seguridad, patente de 3M «pressure change indicator»), Penn State Extension."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.37, 34.47)   # "You see" -> "...open a new one."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
GOLDL = (0.93, 0.76, 0.30)
SAUCE = (0.80, 0.18, 0.12)
FUZZ = (0.45, 0.70, 0.25)
GLASS = (0.82, 0.92, 0.98)
KITCH = (0.96, 0.90, 0.78)


def kitchen_bg(ctx, wall=KITCH, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 90):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.08), 2)
    ctx.rectangle(-300, floor_y - 40, W + 600, 1200); fill_ink(ctx, (0.62, 0.45, 0.30), 5)


def lid_top(ctx, x, y, s, state="down", rough=0.0):
    """Tapa vista desde arriba en perspectiva. state: down (botón hundido), up (botón saltado), flat (sin botón)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    R, k = 300, 0.55
    ctx.rectangle(-R, 0, 2 * R, 70); fill(ctx, mix(GOLDL, INKC, 0.25))
    ellipse(ctx, 0, 70, R, R * k); fill_ink(ctx, mix(GOLDL, INKC, 0.25), 5)
    ctx.move_to(-R, 0); ctx.line_to(-R, 70); stroke(ctx, INKC, 5)
    ctx.move_to(R, 0); ctx.line_to(R, 70); stroke(ctx, INKC, 5)
    for i in range(24):   # estrías del canto
        xx = -R + (i + 0.5) * 2 * R / 24
        ctx.move_to(xx, 10 + 6 * (1 - (xx / R) ** 2)); ctx.line_to(xx, 60 + 30 * (1 - (xx / R) ** 2)); stroke(ctx, mix(GOLDL, INKC, 0.4), 3)
    ellipse(ctx, 0, 0, R, R * k); fill_ink(ctx, GOLDL, 5)
    ellipse(ctx, 0, 0, R * 0.82, R * k * 0.82); stroke(ctx, mix(GOLDL, INKC, 0.25), 4)
    ellipse(ctx, -R * 0.35, -R * k * 0.45, R * 0.30, R * k * 0.10); fill(ctx, WHITE, 0.45)
    if state == "down":
        ellipse(ctx, 0, 0, R * 0.30, R * k * 0.30); fill_ink(ctx, mix(GOLDL, INKC, 0.30), 4)
        ellipse(ctx, 0, 8, R * 0.22, R * k * 0.20); fill(ctx, mix(GOLDL, INKC, 0.12))
        ellipse(ctx, 0, 14, R * 0.15, R * k * 0.08); fill(ctx, WHITE, 0.35)
    elif state == "up":
        ellipse(ctx, 0, 10, R * 0.31, R * k * 0.31); fill(ctx, INKC, 0.25)
        ctx.save(); ctx.translate(0, -26)
        ctx.move_to(-R * 0.30, 0); ctx.curve_to(-R * 0.30, -70, R * 0.30, -70, R * 0.30, 0)
        ctx.curve_to(R * 0.30, R * k * 0.30, -R * 0.30, R * k * 0.30, -R * 0.30, 0); fill_ink(ctx, mix(GOLDL, WHITE, 0.15), 4)
        ellipse(ctx, -R * 0.10, -30, R * 0.10, 12); fill(ctx, WHITE, 0.6)
        ctx.restore()
    ctx.restore()


def jar(ctx, x, y, s, T, state="down", rot=0.0, fuzz=0.0, hiss=0.0, bad=0.0, open_=0.0):
    """Tarro de salsa de lado (y = base). state del botón: down/up/flat. fuzz 0..1 = moho verde; hiss = aire entrando;
    bad = salsa oscureciéndose; open_ 0..1 = tapa levantada."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    soft_shadow(ctx, 0, 0, 150, 20, 0.3)
    rrect(ctx, -140, -380, 280, 380, 50); fill_ink(ctx, GLASS, 5)
    sc = mix(SAUCE, (0.35, 0.22, 0.12), bad)
    rrect(ctx, -126, -300, 252, 286, 42); fill(ctx, sc)
    for k in range(5):
        circle(ctx, -80 + 40 * k, -200 + 30 * math.sin(k * 1.7), 12); fill(ctx, mix(sc, WHITE, 0.25))
    if fuzz > 0:
        for k in range(9):
            circle(ctx, -110 + 27 * k, -300 + 10 * math.sin(k * 2.1), 34 * fuzz); fill_ink(ctx, FUZZ, 3)
            circle(ctx, -100 + 27 * k, -318 + 8 * math.cos(k * 1.3), 20 * fuzz); fill(ctx, mix(FUZZ, WHITE, 0.3))
    rrect(ctx, -110, -360, 30, 300, 14); fill(ctx, WHITE, 0.35)
    rrect(ctx, -150, -250, 300, 110, 10); fill_ink(ctx, (0.98, 0.95, 0.85), 4)
    text(ctx, "SAUCE", 0, -195, 52, SAUCE, shadow=False)
    ly = -380 - 140 * open_
    ctx.save(); ctx.translate(0, ly); ctx.rotate(-0.5 * open_)
    rrect(ctx, -150, -60, 300, 64, 14); fill_ink(ctx, GOLDL, 5)
    for i in range(10):
        ctx.move_to(-135 + 30 * i, -50); ctx.line_to(-135 + 30 * i, -6); stroke(ctx, mix(GOLDL, INKC, 0.35), 3)
    if state == "up":
        ctx.move_to(-50, -60); ctx.curve_to(-50, -120, 50, -120, 50, -60); fill_ink(ctx, mix(GOLDL, WHITE, 0.15), 4)
    elif state == "down":
        ctx.move_to(-50, -61); ctx.curve_to(-40, -50, 40, -50, 50, -61); stroke(ctx, INKC, 4)
    ctx.restore()
    if hiss > 0:
        for j in range(4):
            q = (T * 1.5 + j / 4) % 1.0
            sx = 170 + 90 * q
            ctx.move_to(sx, -400 + 30 * math.sin(q * 9 + j)); ctx.line_to(sx - 50, -400 + 30 * math.sin(q * 9 + j + 0.6))
            stroke(ctx, (0.6, 0.85, 1.0), 8, hiss * (1 - q))
            ctx.move_to(-sx, -400 + 30 * math.sin(q * 9 + j)); ctx.line_to(-sx + 50, -400 + 30 * math.sin(q * 9 + j + 0.6))
            stroke(ctx, (0.6, 0.85, 1.0), 8, hiss * (1 - q))
    ctx.restore()


def press_tool(ctx, x, y, s, down=0.0):
    """Prensa / martillo de goma que hunde el botón. down 0..1."""
    ctx.save(); ctx.translate(x, y - 120 * (1 - down)); ctx.scale(s, s)
    rrect(ctx, -26, -420, 52, 330, 18); fill_ink(ctx, (0.55, 0.35, 0.20), 4)
    rrect(ctx, -110, -110, 220, 110, 30); fill_ink(ctx, (0.20, 0.22, 0.26), 5)
    ellipse(ctx, -50, -85, 40, 10); fill(ctx, WHITE, 0.3)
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


def shelf(ctx, y):
    rrect(ctx, -200, y, W + 400, 40, 6); fill_ink(ctx, (0.75, 0.55, 0.35), 4)


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico hunde a golpes un botón en una tapa gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    kitchen_bg(ctx)
    lid_top(ctx, 500, 860, 1.22, state="down")
    ph = abs(math.sin(T * 5))
    press_tool(ctx, 500, 845, 1.0, down=1 - ph)
    if ph < 0.25:
        for k in range(6):
            a = k * math.pi / 3
            ctx.move_to(500 + 120 * math.cos(a), 845 + 60 * math.sin(a)); ctx.line_to(500 + 170 * math.cos(a), 845 + 85 * math.sin(a))
            stroke(ctx, WHITE, 8, 1 - ph * 4)
    worker(ctx, 880, 1050, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6 + 0.4 * ph, hat_kind="none")
    ctx.restore()


# 0.00 "This guy pressed a weird bump into every jar lid on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: tarro del chico con botón saltado = aviso ✓ / tapa plana con moho escondido ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        kitchen_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        jar(ctx, 270, 1150, 1.15, T, state="up", fuzz=0.8, bad=0.6)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        jar(ctx, 810, 1150, 1.15, T, state="flat", fuzz=0.8, bad=0.6)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        label(ctx, "WARNS YOU", 270, 1260, pop(lt, 1.80), rgb=OKG, size=50)
        label(ctx, "NO WARNING", 810, 1260, pop(lt, 2.00), rgb=RED, size=50)
        check(ctx, 270, 1150 - 1.15 * 560, 1.2, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1150 - 1.15 * 560, 1.2, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THE", ("BUMP ON THE LID?", WHITE)], T, t_fin=2.8, size=88)


# 3.79 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S JARS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL JARS")
    ctx.restore()
    label(ctx, "BEST JAR LID", W / 2, 300, pop(lt, 4.23 - 3.79), rgb=YELLOW, size=56)


# 5.29 "His boss sees the bumps. Kid, the lids look broken."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    kitchen_bg(ctx)
    lid_top(ctx, 650, 820, 0.75, state="down")
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.44 else "normal", look=1)
    if T > 6.44:
        thumb_circle(ctx, 650, 820, 140, 100)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, THE LIDS LOOK BROKEN!", W / 2, 330, pop(lt, 6.83 - 5.29), size=48)


# 8.19 "But the kid keeps pressing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    kitchen_bg(ctx)
    for k in range(3):
        lid_top(ctx, 330, 560 + k * 290, 0.42, state="down" if T > 8.44 + 0.35 * k else "flat")
    worker(ctx, 860, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.75 "The other company makes perfect flat lids. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.97, 0.88, 0.88))
    lid_top(ctx, 440, 780, 0.80, state="flat")
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 660, 620, 90 + 30 * tw, 1.0)
    worker(ctx, 900, 980, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.04:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1230, 100, pop(lt, 12.04 - 9.75 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL LIDS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "PERFECT & FLAT", W / 2, 420, pop(lt, 10.74 - 9.75), rgb=YELLOW, size=52)


# 12.98 "Then the jars hit the stores."
def e6(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.90, 0.94, 0.98))
    for row, yy in enumerate((780, 1240)):
        shelf(ctx, yy)
        for k in range(4):
            sl = clamp((T - 13.1 - 0.12 * (k + 4 * row)) / 0.3)
            jar(ctx, 160 + k * 255, yy - 300 * (1 - sl), 0.62, T, state="flat")
    ctx.restore()
    label(ctx, "STORE SHELVES", W / 2, 300, pop(lt, 14.19 - 12.98), rgb=YELLOW, size=58)


# 14.71 "Week one, a few lids leak air. Week two, the sauce inside starts going bad.
#        By week four, a family opens one. Green fuzz everywhere."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 16.62 else (1 if T < 19.09 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.97, 0.88, 0.88))
    if stage == 0:
        jar(ctx, W / 2, 1200, 1.3, T, state="flat", hiss=1.0)
    elif stage == 1:
        jar(ctx, W / 2, 1200, 1.3, T, state="flat", bad=clamp((T - 17.4) / 1.4))
    else:
        o = clamp((T - 20.55) / 0.5)
        f = clamp((T - 21.01) / 0.6)
        jar(ctx, 560, 1200, 1.25, T, state="flat", bad=1.0, fuzz=f, open_=o)
        worker(ctx, 180, 900, 0.75, T, col=(0.80, 0.55, 0.85), k=4, hat_kind="none", mood="shock" if f > 0.3 else "normal", look=1)
        worker(ctx, 930, 920, 0.65, T, col=(0.45, 0.70, 0.45), k=5, hat_kind="none", mood="shock" if f > 0.3 else "normal", look=-1)
    ctx.restore()
    step = ("WEEK 1", "WEEK 2", "WEEK 4")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S JARS", step, col=RED)
    if stage == 0 and T > 15.93:
        label(ctx, "LEAKING AIR", W / 2, 1290, pop(lt, 15.93 - 14.71), rgb=RED, size=58)
    if stage == 1 and T > 18.53:
        label(ctx, "GOING BAD", W / 2, 1290, pop(lt, 18.53 - 14.71), rgb=RED, size=58)
    if stage == 2 and T > 21.47:
        label(ctx, "GREEN FUZZ!", W / 2, 1290, pop(lt, 21.47 - 14.71), rgb=RED, size=60)


# 22.56 "His boss checks the kid's jars. One bump has popped up. Everybody leaves that one on the shelf."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.90, 0.94, 0.98))
    shelf(ctx, 1150)
    for k in range(4):
        st = "up" if (k == 2 and T > 24.59) else "down"
        if k == 2 or T < 25.8 or k > 3 - int(clamp((T - 25.8) / 0.4) * 3):
            jar(ctx, 160 + k * 255, 1150, 0.62, T, state=st)
    if T > 24.59:
        thumb_circle(ctx, 160 + 2 * 255, 1150 - 0.62 * 470, 110, 80)
    worker(ctx, 930, 560, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 24.59 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S JARS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 25.57:
        label(ctx, "SKIP THAT ONE", W / 2, 1290, pop(lt, 25.57 - 22.56), rgb=OKG, size=58)


# 27.37 "You see, a sealed jar has a vacuum that sucks the bump down. If air sneaks in, the bump pops up."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    air = T > 31.03
    up = clamp((T - 32.05) / 0.2)
    ctx.save(); ctx.translate(W / 2, 980); ctx.scale(1.6, 1.6)
    rrect(ctx, -220, -260, 440, 420, 40); fill_ink(ctx, GLASS, 5)
    rrect(ctx, -200, -140, 400, 280, 30); fill(ctx, SAUCE)
    # tapa en corte
    rrect(ctx, -240, -300, 480, 46, 10); fill_ink(ctx, GOLDL, 4)
    hgt = -40 + 90 * up
    ctx.move_to(-80, -300); ctx.curve_to(-60, -300 - hgt, 60, -300 - hgt, 80, -300); stroke(ctx, INKC, 10)
    ctx.move_to(-80, -300); ctx.curve_to(-60, -300 - hgt, 60, -300 - hgt, 80, -300); stroke(ctx, GOLDL, 6)
    if not air:   # flechas: el vacío tira hacia abajo
        for k in (-1, 0, 1):
            q = (T * 1.2 + k * 0.3) % 1.0
            arrow(ctx, k * 120, -230 + 30 * q, k * 60, -160 + 30 * q, rgb=(0.6, 0.85, 1.0), w=10)
        text(ctx, "VACUUM", 0, -200, 52, WHITE)
    else:
        for j in range(5):
            q = ((T - 31.03) * 1.6 + j / 5) % 1.0
            circle(ctx, -260 + 120 * q, -300 + 60 * q + 20 * math.sin(j), 14); fill(ctx, (0.6, 0.85, 1.0), 1 - q)
            circle(ctx, 260 - 120 * q, -300 + 60 * q + 20 * math.cos(j), 14); fill(ctx, (0.6, 0.85, 1.0), 1 - q)
        text(ctx, "AIR IN", 0, -200, 52, WHITE)
    ctx.restore()
    ctx.restore()
    label(ctx, "SEALED = PULLED DOWN", W / 2, 330, pop(lt, 28.98 - 27.37), rgb=YELLOW, size=52)
    if T > 32.05:
        label(ctx, "POPS UP!", W / 2, 1290, pop(lt, 32.05 - 27.37), rgb=RED, size=62)


# 32.67 "That's the pop you hear when you open a new one."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    kitchen_bg(ctx)
    o = clamp((T - 33.06) / 0.25)
    jar(ctx, W / 2, 1220, 1.25, T, state="up" if o > 0 else "down", open_=0.25 * o)
    ellipse(ctx, W / 2 + 40, 1220 - 1.25 * 420, 170, 70); fill_ink(ctx, (0.98, 0.84, 0.70), 5)
    ctx.restore()
    if T > 33.06:
        stamp(ctx, "POP!", W / 2, 360, (T - 33.06) / 0.2, col=YELLOW, size=150)


# 34.47 "In other words, the bumps weren't broken. They were alarms."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    kitchen_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    lid_top(ctx, W / 2, 860, 1.1, state="up" if T > 36.99 else "down")
    if T > 36.99:
        for k in range(8):
            a = k * math.pi / 4 + T
            ctx.move_to(W / 2 + 120 * math.cos(a), 800 + 70 * math.sin(a)); ctx.line_to(W / 2 + 190 * math.cos(a), 800 + 110 * math.sin(a))
            stroke(ctx, RED, 10, 0.8)
    ctx.restore()
    if T < 36.52:
        stamp(ctx, "BROKEN?", W / 2, 330, (T - 36.28) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "ALARMS", W / 2, 330, (T - 36.99) / 0.25, col=OKG, size=130)


# 37.65 "That's why the lid on your jar has a button."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    kitchen_bg(ctx, wall=(0.92, 0.94, 0.88))
    jar(ctx, 500, 1250, 1.35, T, state="down")
    if T > 39.14:
        thumb_circle(ctx, 500, 1250 - 1.35 * 440, 130, 90)
    ctx.restore()
    label(ctx, "YOUR JAR", W / 2, 300, pop(lt, 38.46 - 37.65), rgb=YELLOW, size=58)


# 39.92 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.79, e2), (5.29, e3), (8.19, e4), (9.75, e5), (12.98, e6), (14.71, e7), (22.56, e8),
           (27.37, e9), (32.67, e10), (34.47, e11), (37.65, e12), (39.92, e13)]

SFX = [(0.31, "thud"), (0.94, "thud"), (1.57, "thud"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.75, "whoosh"), (4.23, "pop"), (5.25, "whoosh"), (6.44, "tick"), (6.83, "drum"), (8.15, "whoosh"),
       (8.44, "thud"), (8.79, "thud"), (9.14, "thud"), (9.7, "whoosh"), (10.74, "pop"), (12.04, "pop"),
       (12.95, "whoosh"), (13.3, "pop"), (14.68, "whoosh"), (15.93, "tick"), (16.62, "tick"), (18.53, "thud"),
       (19.09, "tick"), (21.47, "drum"), (22.52, "whoosh"), (24.59, "pop"), (25.57, "ding"), (27.33, "whoosh"),
       (28.98, "squish"), (32.05, "pop"), (32.63, "whoosh"), (33.06, "pop"), (34.43, "whoosh"), (36.28, "thud"),
       (36.99, "thud"), (37.6, "whoosh"), (39.14, "pop"), (39.88, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    kitchen_bg(ctx, floor_y=1600)
    lid_top(ctx, W / 2, 1000, 1.45, state="up")
    thumb_circle(ctx, W / 2, 960, 190, 140)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("BUMP ON THE LID?", WHITE)], y=260, size=140)
