"""v65 (EN) formato «historia»: por qué las clavijas del enchufe tienen agujeros
(dentro de muchos enchufes las pinzas metálicas tienen bultitos que encajan en los agujeros y sujetan la clavija;
como el clic de la hebilla del cinturón de seguridad)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.40, 33.95)   # "You see" -> "In other words"

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
WALL = (0.66, 0.76, 0.62)      # verde salvia
WALL2 = (0.74, 0.68, 0.84)     # morado suave (explicación)
PLUGC = (0.96, 0.94, 0.88)
METAL = (0.86, 0.84, 0.76)
BRASS = (0.85, 0.66, 0.30)
HOLEC = (0.12, 0.11, 0.14)
DRILLC = (0.95, 0.55, 0.12)


def wall(ctx, col=WALL, floor_y=1320):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, col)
    for x in range(-240, W + 300, 90):   # papel pintado a rayas suaves
        ctx.rectangle(x, -300, 30, floor_y + 300); fill(ctx, mix(col, WHITE, 0.12))
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.62, 0.48, 0.36), 5)
    ctx.rectangle(-300, floor_y - 30, W + 600, 30); fill_ink(ctx, (0.92, 0.90, 0.86), 4)


def plug_up(ctx, x, y, s, holes=(1.0, 1.0), shine=0.0, cord=RIV, T=0.0):
    """Clavija vista de frente con las dos patas hacia arriba. (x, y) = centro de la base de las patas.
    holes = cuánto se ve el agujero de cada pata (0..1)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # cable
    ctx.move_to(0, 230); ctx.curve_to(0, 420, -120, 480, -160, 700); stroke(ctx, INKC, 46);
    ctx.move_to(0, 230); ctx.curve_to(0, 420, -120, 480, -160, 700); stroke(ctx, cord, 34)
    soft_shadow(ctx, 0, 240, 170, 20, 0.3)
    rrect(ctx, -150, 0, 300, 240, 50); fill_ink(ctx, PLUGC, 6)
    for k in range(3):
        rrect(ctx, -110 + k * 80, 150, 60, 14, 7); fill(ctx, mix(PLUGC, INKC, 0.15))
    for i, px in enumerate((-80, 80)):
        rrect(ctx, px - 28, -330, 56, 340, 10); fill_ink(ctx, METAL, 5)
        ctx.rectangle(px - 16, -320, 10, 300); fill(ctx, WHITE, 0.5)
        h = holes[i]
        if h > 0:
            circle(ctx, px, -250, 17 * h); fill(ctx, HOLEC)
        if shine > 0:
            sx = px + 10 * math.sin(T * 3 + i)
            ctx.move_to(sx - 30, -200); ctx.line_to(sx + 30, -260); stroke(ctx, WHITE, 8 * shine)
    ctx.restore()


def drill(ctx, x, y, s, T, on=True):
    """Taladro visto de lado, broca apuntando a la izquierda. (x, y) = punta de la broca."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sh = 3 * math.sin(T * 60) if on else 0
    ctx.translate(sh, 0)
    # broca con rayas que giran
    ctx.rectangle(0, -12, 150, 24); fill_ink(ctx, (0.75, 0.77, 0.82), 3)
    for k in range(5):
        xx = (k * 30 + (T * 400 if on else 0)) % 150
        ctx.move_to(xx, -12); ctx.line_to(xx + 14, 12); stroke(ctx, (0.45, 0.47, 0.52), 4)
    rrect(ctx, 150, -34, 60, 68, 12); fill_ink(ctx, (0.25, 0.25, 0.28), 4)       # portabrocas
    rrect(ctx, 205, -70, 260, 140, 50); fill_ink(ctx, DRILLC, 5)                  # cuerpo
    ctx.move_to(330, 60); ctx.line_to(300, 250); ctx.line_to(390, 250); ctx.line_to(410, 60); ctx.close_path(); fill_ink(ctx, DRILLC, 5)
    rrect(ctx, 280, 240, 140, 70, 14); fill_ink(ctx, (0.25, 0.25, 0.28), 4)       # batería
    rrect(ctx, 300, 70, 30, 50, 8); fill(ctx, (0.25, 0.25, 0.28))                 # gatillo
    ctx.restore()


def sparks(ctx, x, y, T, n=12, a=1.0):
    for j in range(n):
        q = (T * 2.8 + j / n) % 1.0
        ang = -2.6 + (j * 0.83 % 1.0) * 2.2
        r = 30 + 230 * q
        xx, yy = x + r * math.cos(ang), y + r * math.sin(ang) + 260 * q * q
        circle(ctx, xx, yy, 9 * (1 - q) + 3); fill(ctx, (1.0, 0.85, 0.3) if j % 2 else METAL, a * (1 - q))


def outlet_side(ctx, xw, y, s=1.0):
    """Pared vista de lado (a la izquierda de xw) con la caja del enchufe."""
    ctx.save(); ctx.translate(xw, y); ctx.scale(s, s)
    rrect(ctx, -60, -150, 70, 300, 14); fill_ink(ctx, (0.95, 0.95, 0.93), 5)
    ctx.restore()


def plug_side(ctx, xw, y, s, out=0.0, cord=RIV, holes=True, rot=0.0, cord_to=None):
    """Clavija de lado enchufada en la pared en xw (patas hacia la izquierda). out = px que se ha salido."""
    ctx.save(); ctx.translate(xw + out, y); ctx.rotate(rot); ctx.scale(s, s)
    if cord_to is None:
        ctx.move_to(200, 0); ctx.curve_to(320, 0, 360, 120, 420, 260); stroke(ctx, INKC, 30)
        ctx.move_to(200, 0); ctx.curve_to(320, 0, 360, 120, 420, 260); stroke(ctx, cord, 20)
    if out > 0:   # se ven las patas
        for dy in (-40, 40):
            ctx.rectangle(-110, dy - 12, 120, 24); fill_ink(ctx, METAL, 4)
            if holes:
                circle(ctx, -60, dy, 9); fill(ctx, HOLEC)
    rrect(ctx, 10, -95, 190, 190, 40); fill_ink(ctx, PLUGC, 5)
    ctx.restore()
    if cord_to is not None:
        x0 = xw + out + 200 * s
        ctx.move_to(x0, y); ctx.curve_to(x0 + 150, y, cord_to[0] - 150, cord_to[1], cord_to[0], cord_to[1]); stroke(ctx, INKC, 30 * s)
        ctx.move_to(x0, y); ctx.curve_to(x0 + 150, y, cord_to[0] - 150, cord_to[1], cord_to[0], cord_to[1]); stroke(ctx, cord, 20 * s)


def lamp(ctx, x, y, s, on=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if on > 0:
        ctx.move_to(-150, -60); ctx.line_to(150, -60); ctx.line_to(260, 420); ctx.line_to(-260, 420); ctx.close_path()
        fill(ctx, (1.0, 0.95, 0.6), 0.35 * on)
    ctx.move_to(-110, -260); ctx.line_to(110, -260); ctx.line_to(150, -60); ctx.line_to(-150, -60); ctx.close_path()
    fill_ink(ctx, mix((0.95, 0.85, 0.55), (1, 1, 0.8), on), 5)
    ctx.rectangle(-12, -60, 24, 380); fill_ink(ctx, (0.35, 0.30, 0.28), 4)
    rrect(ctx, -110, 310, 220, 40, 14); fill_ink(ctx, (0.35, 0.30, 0.28), 4)
    ctx.restore()


def wall_outlet_front(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 10, 130, 200, 0.25)
    rrect(ctx, -110, -190, 220, 380, 26); fill_ink(ctx, (0.97, 0.97, 0.95), 5)
    for cy in (-85, 85):
        rrect(ctx, -70, cy - 60, 140, 120, 40); fill_ink(ctx, (0.93, 0.93, 0.90), 3)
        rrect(ctx, -45, cy - 40, 16, 50, 4); fill(ctx, HOLEC)
        rrect(ctx, 29, cy - 40, 16, 50, 4); fill(ctx, HOLEC)
        ellipse(ctx, 0, cy + 30, 14, 16); fill(ctx, HOLEC)
    circle(ctx, 0, 0, 10); fill_ink(ctx, (0.85, 0.85, 0.82), 2)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-230, -520, 460, 520); fill_ink(ctx, (0.86, 0.84, 0.80), 5)
    for k in range(3):   # dientes de sierra del tejado de fábrica
        ctx.move_to(-230 + k * 153, -520); ctx.line_to(-230 + k * 153, -640); ctx.line_to(-77 + k * 153, -520); ctx.close_path(); fill_ink(ctx, mix(col, WHITE, 0.3), 4)
    ctx.rectangle(150, -760, 50, 240); fill_ink(ctx, (0.55, 0.50, 0.50), 4)
    for c in range(3):
        rrect(ctx, -190 + c * 135, -420, 100, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -70, -180, 140, 180, 8); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -215, -300, 430, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -260, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico taladra un agujero en la pata de una clavija gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 900)
    wall(ctx)
    plug_up(ctx, 380, 900, 1.55, holes=(1.0, 0.55 + 0.45 * abs(math.sin(T * 2.0))), cord=KID, T=T)
    hx, hy = 380 + 80 * 1.55, 900 - 250 * 1.55     # agujero de la pata derecha
    worker(ctx, 900, 800, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    ctx.move_to(850, 880); ctx.line_to(hx + 10 + 310 * 0.85, hy + 230 * 0.85); stroke(ctx, INKC, 14)
    drill(ctx, hx + 10, hy, 0.85, T)
    sparks(ctx, hx + 20, hy, T)
    ctx.restore()


# 0.03 "This guy drilled holes in his plugs on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con agujeros se queda dentro ✓ / lisa se sale ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        wall(ctx)
        ctx.rectangle(-300, 450, 150 + 300, 900); fill(ctx, mix(WALL, INKC, 0.25))
        ctx.rectangle(-300, 1000, 150 + 300, 300); fill(ctx, mix(WALL, INKC, 0.25))
        outlet_side(ctx, 150, 720); outlet_side(ctx, 150, 1120)
        plug_side(ctx, 150, 720, 1.2, out=0, cord=KID)
        out = 60 + 140 * ease(clamp((T - 1.9) / 0.6))
        plug_side(ctx, 150, 1120, 1.2, out=out, cord=RIV, holes=False, rot=0.12 * clamp((T - 1.9) / 0.6))
        ctx.restore()
        check(ctx, 820, 640, 1.7, pop(lt, 1.85), ok=True)
        check(ctx, 820, 1060, 1.7, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY DO PLUGS", ("HAVE HOLES?", WHITE)], T, t_fin=2.8, size=96)


# 2.85 "See, two factories are racing to make the best plug."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.95, KID, "KID'S FACTORY")
    building(ctx, 800, 1250, 0.95, RIV, "RIVAL FACTORY")
    ctx.restore()
    label(ctx, "BEST PLUG WINS", W / 2, 300, pop(lt, 4.91 - 2.85), rgb=YELLOW, size=56)


# 5.54 "His boss sees the holes. Kid, you're wasting metal."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    wall(ctx)
    plug_up(ctx, 640, 1000, 1.25, holes=(1.0, 1.0), cord=KID)
    worker(ctx, 190, 880, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 6.54 else "normal", look=1)
    if T > 6.54:
        thumb_circle(ctx, 640, 1000 - 250 * 1.25, 190, 80)
    ctx.restore()
    label(ctx, "BOSS", 190, 640, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, YOU'RE WASTING METAL!", W / 2, 330, pop(lt, 6.97 - 5.54), size=44)


# 8.32 "But the kid keeps drilling."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    wall(ctx)
    n = 1 + int(clamp((T - 8.4) / 0.9) * 2)
    for k in range(n):
        plug_up(ctx, 180 + k * 260, 1050, 0.62, holes=(1.0, 1.0), cord=KID)
    drill(ctx, 180 + (n - 1) * 260 + 50, 1050 - 155, 0.6, T)
    worker(ctx, 930, 860, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.65 "The other factory makes solid, perfect prongs. Shiny. Strong. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    wall(ctx, col=mix(WALL, (0.95, 0.80, 0.80), 0.35))
    plug_up(ctx, 470, 1000, 1.3, holes=(0, 0), shine=pop(lt, 12.22 - 9.65), T=T)
    worker(ctx, 910, 760, 0.65, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.23:
        for k in range(3):
            icon(ctx, "❤️", 220 + k * 320, 1220, 100, pop(lt, 13.3 - 9.65 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL FACTORY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    if T > 12.22:
        label(ctx, "SHINY" if T < 12.72 else "STRONG", W / 2, 430, pop(lt, 12.22 - 9.65), rgb=YELLOW, size=52)


# 14.35 "Then people plug them in. Day one, a lamp flickers. Week one, a cord gets tugged, and the plug slides right out.
#        By month one, chargers are falling out of every wall."
def e6(ctx, lt, dur, T):
    stage = 0 if T < 15.61 else (1 if T < 16.99 else (2 if T < 20.01 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    wall(ctx)
    ctx.rectangle(-300, -300, 300 + 170, 1620); fill_ink(ctx, mix(WALL, INKC, 0.25), 5)
    if stage < 3:
        outlet_side(ctx, 170, 820)
        if stage == 0:
            out = 220 * (1 - ease(clamp((T - 14.4) / 0.6)))
        elif stage == 1:
            out = 25
        else:
            out = 25 + 330 * ease(clamp((T - 18.6) / 0.9))
        fall = 0 if stage < 2 else 300 * clamp((T - 19.5) / 0.5) ** 2
        on = 1.0
        if stage == 1:
            on = 1.0 if math.sin(T * 40) > -0.2 else 0.15
        if stage == 2 and T > 19.3:
            on = 0.0
        lamp(ctx, 760, 1000, 0.9, on=on)
        plug_side(ctx, 170, 820 + fall, 1.0, out=out, cord=RIV, holes=False, rot=0.4 * clamp((T - 19.4) / 0.5),
                  cord_to=(760 - 10, 1000 + 0.9 * 300))
        if stage == 2 and T < 19.3:
            arrow(ctx, 600, 1180, 900, 1180, pop(lt, 17.79 - 14.35), rgb=RED, w=16)
            label(ctx, "TUG", 750, 1100, pop(lt, 17.79 - 14.35), rgb=RED, size=46)
    else:
        for k in range(3):
            yy = 560 + k * 300
            outlet_side(ctx, 170, yy)
            t0 = 20.3 + 0.45 * k
            q = clamp((T - t0) / 0.7)
            plug_side(ctx, 170, yy + 900 * q * q, 0.75, out=60 + 120 * q, cord=RIV, holes=False, rot=1.2 * q)
            if T > t0 + 0.6:
                text(ctx, "THUD!", 700, 1180, 60, YELLOW, a=clamp((t0 + 1.3 - T) / 0.4) if T < t0 + 1.3 else 0)
    ctx.restore()
    step = ("PLUG IN", "DAY 1", "WEEK 1", "MONTH 1")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S PLUGS", step, col=RED)


# 22.70 "His boss checks the kid's plugs. Click. Still in."
def e7(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    wall(ctx)
    ctx.rectangle(-300, -300, 300 + 170, 1620); fill_ink(ctx, mix(WALL, INKC, 0.25), 5)
    outlet_side(ctx, 170, 760)
    tug = 18 * max(0.0, math.sin((T - 24.9) * 14)) if T > 24.9 else 0
    out = 120 * (1 - ease(clamp((T - 23.9) / 0.5))) + tug
    plug_side(ctx, 170, 760, 1.1, out=out, cord=KID)
    worker(ctx, 830, 860, 0.9, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 24.9 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S PLUGS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 24.45:
        stamp(ctx, "CLICK!", 470, 560, (T - 24.45) / 0.2, col=YELLOW, size=90)
    label(ctx, "STILL IN", 470, 1050, pop(lt, 24.88 - 22.70), rgb=OKG, size=58)


def clips_section(ctx, T, p, snap_t, click_x=430):
    """Corte del enchufe: dos pinzas con bultitos; la pata entra hasta p (0..1); el agujero encaja en el bultito."""
    ctx.save(); ctx.translate(W / 2, 770); ctx.scale(1.25, 1.25); ctx.translate(-470, -770)
    r = _clips(ctx, T, p, click_x)
    ctx.restore()
    return r


def _clips(ctx, T, p, click_x):
    # carcasa
    rrect(ctx, 90, 560, 760, 420, 30); fill_ink(ctx, (0.97, 0.97, 0.95), 6)
    ctx.rectangle(110, 640, 720, 260); fill(ctx, (0.30, 0.28, 0.34))
    tip = 1300 - (1300 - 170) * ease(p)          # punta de la pata (avanza hacia la izquierda)
    hole = tip + 260
    aligned = abs(hole - click_x) < 25
    sp = 0 if aligned else 14                     # las pinzas se abren cuando el bultito pisa metal
    if tip < click_x + 40 and not aligned:
        sp = 14
    elif tip >= click_x + 40:
        sp = 0
    # pata
    ctx.rectangle(tip, 735, 1400, 70); fill_ink(ctx, METAL, 5)
    circle(ctx, hole, 770, 26 if not aligned else 30); fill(ctx, HOLEC)
    # pinzas
    for sgn, yb in ((-1, 735), (1, 805)):
        y0 = yb + sgn * (40 + sp)
        ctx.rectangle(150, min(y0, y0 + sgn * 0) - (40 if sgn < 0 else 0), 620, 40); fill_ink(ctx, BRASS, 4)
        by = yb + sgn * sp
        ctx.save(); ctx.translate(click_x, by)
        if aligned:
            ctx.translate(0, -sgn * 18)
        ctx.arc(0, 0, 30, 0 if sgn > 0 else math.pi, math.pi if sgn > 0 else 2 * math.pi)
        ctx.restore(); fill_ink(ctx, BRASS, 4)
    return aligned


# 25.40 "You see, inside many outlets, the metal clips have tiny bumps."  (azul)
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 800)
    wall(ctx, col=WALL2, floor_y=1500)
    ctx.restore()
    clips_section(ctx, T, 0.0, 99)
    label(ctx, "INSIDE THE OUTLET", W / 2, 330, pop(lt, 25.99 - 25.40), rgb=WHITE, size=52)
    label(ctx, "METAL CLIPS", W / 2, 470, pop(lt, 27.10 - 25.40), rgb=BRASS, size=50)
    if T > 27.92:
        for sgn in (-1, 1):
            thumb_circle(ctx, W / 2 + (430 - 470) * 1.25, 770, 110, 135)
        label(ctx, "TINY BUMPS", W / 2, 1120, pop(lt, 27.92 - 25.40), rgb=YELLOW, size=56)


# 28.79 "When you push a plug in, those bumps snap into the holes and hold it there."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), 600, 800)
    wall(ctx, col=WALL2, floor_y=1500)
    ctx.restore()
    p = clamp((T - 29.0) / 1.5)
    al = clips_section(ctx, T, p, 30.54)
    if al:
        text(ctx, "CLICK!", W / 2 - 50, 430, 90, YELLOW)
        label(ctx, "LOCKED IN", W / 2, 1120, pop(lt, 31.66 - 28.79), rgb=OKG, size=58)
    else:
        arrow(ctx, 1000, 1080, 700, 1080, pop(lt, 0.1), rgb=WHITE, w=16)
        label(ctx, "PUSH", 850, 1160, pop(lt, 0.1), rgb=WHITE, size=46)


def buckle(ctx, x, y, s, p):
    """Hebilla del cinturón (a la derecha) y la lengüeta que entra desde la izquierda (p 0..1)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    tx = -520 + 400 * ease(p)
    # cinta
    ctx.rectangle(-1000, -55, tx + 1000 - 120, 110); fill_ink(ctx, (0.25, 0.27, 0.32), 4)
    # lengüeta metálica con su agujero
    ctx.move_to(tx - 130, -70); ctx.line_to(tx + 120, -50); ctx.line_to(tx + 120, 50); ctx.line_to(tx - 130, 70); ctx.close_path(); fill_ink(ctx, METAL, 4)
    rrect(ctx, tx + 20, -22, 60, 44, 10); fill(ctx, HOLEC)
    # hebilla
    rrect(ctx, -60, -120, 380, 240, 50); fill_ink(ctx, (0.18, 0.18, 0.22), 5)
    rrect(ctx, 120, -60, 150, 120, 20); fill_ink(ctx, RED, 4)
    text(ctx, "PRESS", 195, 0, 34, WHITE, shadow=False)
    ctx.restore()


# 32.21 "Like a seatbelt clicking into its buckle."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 900)
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.30, 0.32, 0.40))
    for k in range(6):
        rrect(ctx, -100 + k * 220, 300, 180, 1100, 60); fill(ctx, (0.36, 0.38, 0.47))
    ctx.restore()
    p = clamp((T - 32.3) / 0.75)
    buckle(ctx, 560, 900, 1.3, p)
    if p >= 1:
        text(ctx, "CLICK!", W / 2, 640, 90, YELLOW)
    label(ctx, "SEATBELT", W / 2, 320, pop(lt, 32.58 - 32.21), rgb=WHITE, size=56)


# 33.95 "In other words, the holes weren't missing metal. They were a lock."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 1000)
    wall(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    plug_up(ctx, W / 2, 1050, 1.5, holes=(1.0, 1.0), cord=KID)
    if T > 36.5:
        for px in (-80, 80):
            thumb_circle(ctx, W / 2 + px * 1.5, 1050 - 250 * 1.5, 60, 60, rgb=OKG)
    ctx.restore()
    if T < 36.45:
        stamp(ctx, "MISSING METAL?", W / 2, 330, (T - 35.57) / 0.25, col=RED, size=92)
    else:
        stamp(ctx, "A LOCK", W / 2, 330, (T - 36.54) / 0.25, col=OKG, size=120)


# 37.04 "That's why the plugs in your house have two little holes."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    wall(ctx)
    wall_outlet_front(ctx, 270, 820, 1.2)
    plug_up(ctx, 700, 1000, 0.95, holes=(1.0, 1.0), cord=(0.25, 0.25, 0.28))
    if T > 39.34:
        thumb_circle(ctx, 700, 1000 - 250 * 0.95, 140, 70)
    ctx.restore()
    label(ctx, "YOUR HOUSE", W / 2, 300, pop(lt, 38.16 - 37.04), rgb=YELLOW, size=54)
    label(ctx, "2 LITTLE HOLES", W / 2, 1220, pop(lt, 39.34 - 37.04), rgb=WHITE, size=50)


# 39.90 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (2.85, e2), (5.54, e3), (8.32, e4), (9.65, e5), (14.35, e6), (22.70, e7), (25.40, e8),
           (28.79, e9), (32.21, e10), (33.95, e11), (37.04, e12), (39.90, e13)]

SFX = [(0.1, "rise"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "thud"), (2.8, "whoosh"), (4.91, "pop"),
       (6.54, "tick"), (6.97, "drum"), (8.5, "rise"), (9.6, "whoosh"), (12.22, "ding"), (13.3, "pop"),
       (14.4, "pop"), (16.43, "tick"), (17.79, "whoosh"), (19.8, "thud"), (20.9, "thud"), (21.4, "thud"),
       (22.65, "whoosh"), (24.45, "pop"), (24.88, "ding"), (25.35, "whoosh"), (27.92, "pop"), (28.75, "whoosh"),
       (30.54, "pop"), (32.2, "whoosh"), (33.05, "pop"), (33.9, "thud"), (35.57, "thud"), (36.54, "thud"),
       (37.0, "whoosh"), (39.34, "pop"), (39.85, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    wall(ctx, floor_y=1600)
    plug_up(ctx, W / 2, 1150, 1.9, holes=(1.0, 1.0), cord=KID)
    thumb_circle(ctx, W / 2, 1150 - 250 * 1.9, 280, 120)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHY THESE", ("HOLES?", WHITE)], y=260, size=175)
