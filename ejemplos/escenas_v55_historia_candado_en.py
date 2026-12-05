"""v55 (EN) formato «historia»: por qué los candados tienen un agujerito abajo
(el agua siempre acaba entrando en la cerradura; si no puede salir, oxida las piezas y se congela;
el agujerito de drenaje la deja salir, como el agujero de una maceta)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(27.12, 37.55)   # "You see" -> "flower pot."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
BRASS = (0.93, 0.72, 0.28)
STEEL = (0.80, 0.82, 0.88)
ICE = (0.80, 0.93, 1.0)
WATERC = (0.30, 0.60, 1.0)
RUST = (0.72, 0.36, 0.16)


def padlock(ctx, x, y, s, hole=True, rust=0.0, water=0.0, ice=0.0, open_=0.0):
    """Candado. (x, y) = centro del cuerpo. water 0..1 = nivel de agua dentro (visto en corte); ice 0..1 = bloque de hielo."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 230, 200, 24, 0.3)
    # arco (grillete)
    ctx.save(); ctx.translate(0, -60 * open_)
    ctx.new_path(); ctx.arc(0, -150, 120, math.pi, 0); stroke(ctx, INKC, 62)
    ctx.new_path(); ctx.arc(0, -150, 120, math.pi, 0); stroke(ctx, STEEL, 48)
    for sx in (-120, 120):
        if sx < 0 or open_ < 0.5:
            ctx.rectangle(sx - 26, -150, 52, 60 + (0 if sx < 0 else 0)); fill_ink(ctx, STEEL, 5)
    ctx.restore()
    # cuerpo
    rrect(ctx, -190, -110, 380, 330, 40); fill_ink(ctx, mix(BRASS, RUST, rust), 6)
    rrect(ctx, -150, -80, 60, 270, 26); fill(ctx, WHITE, 0.22)
    if water > 0:
        h = 300 * water
        ctx.save(); rrect(ctx, -170, -90, 340, 290, 30); ctx.clip()
        ctx.rectangle(-180, 210 - h, 360, h); fill(ctx, WATERC, 0.75)
        ctx.restore()
    if rust > 0:
        for j in range(6):
            circle(ctx, -120 + 48 * j, 120 + 40 * math.sin(j * 2.1), 18 + 8 * (j % 2)); fill(ctx, RUST, 0.8 * rust)
    # bocallave
    circle(ctx, 0, 30, 30); fill(ctx, INKC)
    ctx.move_to(-14, 40); ctx.line_to(14, 40); ctx.line_to(8, 110); ctx.line_to(-8, 110); ctx.close_path(); fill(ctx, INKC)
    if hole:
        ellipse(ctx, 90, 220, 18, 8); fill(ctx, INKC)
    if ice > 0:
        rrect(ctx, -260, -330, 520, 620, 40); fill_ink(ctx, ICE, 6, 0.75 * ice)
        for k in range(4):
            ctx.move_to(-220 + 110 * k, -280); ctx.line_to(-170 + 110 * k, -220); stroke(ctx, WHITE, 8 * ice)
    ctx.restore()


def drops(ctx, x, y, s, T, n=4, a=1.0):
    for k in range(n):
        q = (T * 1.4 + k / n) % 1.0
        dy = 260 * s * q
        ctx.save(); ctx.translate(x, y + dy)
        ctx.move_to(0, -18 * s); ctx.curve_to(14 * s, 4 * s, 12 * s, 16 * s, 0, 16 * s); ctx.curve_to(-12 * s, 16 * s, -14 * s, 4 * s, 0, -18 * s)
        fill_ink(ctx, WATERC, 3, a * (1 - q * 0.6)); ctx.restore()


def drill(ctx, x, y, s, T):
    """Taladro de mano apuntando hacia arriba (la broca toca (x, y))."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-8, 0, 16, 90); fill_ink(ctx, STEEL, 4)
    for k in range(4):   # espiral girando
        yy = 10 + ((T * 160 + k * 22) % 88)
        ctx.move_to(-8, yy); ctx.line_to(8, yy + 8); stroke(ctx, INKC, 3)
    rrect(ctx, -40, 90, 80, 60, 14); fill_ink(ctx, (0.30, 0.30, 0.36), 4)
    rrect(ctx, -70, 150, 140, 120, 30); fill_ink(ctx, (0.95, 0.55, 0.15), 5)
    rrect(ctx, -30, 270, 60, 130, 22); fill_ink(ctx, (0.30, 0.30, 0.36), 5)
    ctx.restore()


def gate(ctx, x, y, s, open_=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(7):
        ctx.rectangle(-330 + k * 100 - 10, -300, 20, 500); fill_ink(ctx, (0.35, 0.37, 0.45), 4)
    ctx.rectangle(-350, -260, 700, 30); fill_ink(ctx, (0.35, 0.37, 0.45), 4)
    ctx.rectangle(-350, 120, 700, 30); fill_ink(ctx, (0.35, 0.37, 0.45), 4)
    ctx.restore()


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    rrect(ctx, -200, -500, 400, 70, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -465, 38, WHITE, shadow=False)
    ctx.restore()
    padlock(ctx, x - 65 * s, y - 195 * s, 0.25 * s, hole=(col == KID))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico taladra la base de un candado gigante (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    padlock(ctx, 450, 760, 1.25, hole=True)
    hx, hy = 450 + 90 * 1.25, 760 + 220 * 1.25
    sh = 4 * math.sin(T * 60)
    drill(ctx, hx + sh, hy + 2, 1.0, T)
    for j in range(6):   # virutas de latón
        q = (T * 2.5 + j / 6) % 1.0
        circle(ctx, hx + (60 + 120 * q) * (1 if j % 2 else -1), hy + 20 + 200 * q * q, 8); fill(ctx, BRASS)
    worker(ctx, 860, 860, 1.05, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.7, hat_kind="none")
    ctx.move_to(790, 1000); ctx.line_to(hx + 60, hy + 220); stroke(ctx, INKC, 14)
    ctx.restore()


# 0.03 "This guy drilled a hole in the bottom of his padlocks on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: con agujero gotea ✓ / sellado, congelado ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900); sky(ctx, T, P)
        ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
        padlock(ctx, 280, 950, 0.7, hole=True)
        drops(ctx, 280 + 90 * 0.7, 950 + 225 * 0.7, 1.0, T)
        padlock(ctx, 800, 950, 0.7, hole=False, ice=1.0)
        check(ctx, 280, 560, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 560, 2.0, pop(lt, 2.05), ok=False)
        ctx.restore()
    gancho(ctx, ["WHY DO PADLOCKS", ("HAVE A TINY HOLE?", WHITE)], T, t_fin=2.8, size=96)


# 3.63 "See, two companies are racing to sell the toughest lock in town."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    shop(ctx, 280, 1200, 0.95, KID, "KID'S LOCKS")
    shop(ctx, 800, 1200, 0.95, RIV, "RIVAL LOCKS")
    ctx.restore()
    label(ctx, "TOUGHEST LOCK", W / 2, 300, pop(lt, 5.58 - 3.63), rgb=YELLOW, size=56)


# 6.83 "His boss sees the hole. Kid, now it's broken."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    padlock(ctx, 650, 900, 0.95, hole=True)
    worker(ctx, 180, 760, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.85 else "normal", look=1)
    if T > 7.85:
        thumb_circle(ctx, 650 + 90 * 0.95, 900 + 220 * 0.95, 70, 55)
    ctx.restore()
    label(ctx, "BOSS", 180, 560, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOW IT'S BROKEN!", W / 2, 330, pop(lt, 8.21 - 6.83), size=48)


# 9.66 "But the kid keeps drilling."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    n = 1 + int(clamp((T - 9.7) / 1.0) * 2)
    for k in range(n):
        padlock(ctx, 200 + k * 250, 1050, 0.5, hole=True)
    worker(ctx, 920, 760, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 11.03 "The other company makes a perfect lock, sealed tight. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    padlock(ctx, W / 2, 950, 1.05, hole=False)
    worker(ctx, 930, 560, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 13.70:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1250, 100, pop(lt, 13.75 - 11.03 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SEALED TIGHT", W / 2, 440, pop(lt, 12.93 - 11.03), rgb=YELLOW, size=50)


# 14.76 "Then the rain comes. Day one, a little water gets in. Day five, the night freezes.
#        By morning, every sealed lock is a block of ice, and nobody can open the gate."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 16.21 else (1 if T < 17.86 else (2 if T < 19.64 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P, sun=False); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    gate(ctx, W / 2, 900, 1.2)
    if stage <= 1:
        rain(ctx, T, a=0.9)
    water = (0.0, 0.35, 0.6, 0.6)[stage]
    ice = 0.0 if stage < 2 else (ease(clamp((T - 17.9) / 1.2)) if stage == 2 else 1.0)
    padlock(ctx, W / 2, 980, 0.8, hole=False, water=water, ice=ice)
    if stage == 3:
        worker(ctx, 170, 820, 0.75, T, col=(0.55, 0.75, 0.45), k=5, mood="triste", hat_kind="none")
        check(ctx, 900, 700, 1.3, pop(lt, 23.1 - 14.76), ok=False)
    ctx.restore()
    step = ("RAIN", "DAY 1", "DAY 5", "MORN")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S LOCK", step, col=RED)


# 23.99 "His boss checks the kid's locks. Click. Open. Every time."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    gate(ctx, W / 2 + 120, 900, 1.0)
    op = ease(clamp((T - 25.75) / 0.25))
    padlock(ctx, 640, 980, 0.75, hole=True, open_=op)
    drops(ctx, 640 + 90 * 0.75, 980 + 222 * 0.75, 0.9, T, n=3)
    worker(ctx, 150, 760, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 25.75 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S LOCKS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 25.75:
        text(ctx, "CLICK!", 640, 560, 80, YELLOW)
    label(ctx, "OPEN", 900, 700, pop(lt, 26.0 - 23.99), rgb=OKG, size=54)
    if T > 26.41:
        check(ctx, 900, 560, 1.2, pop(lt, 26.41 - 23.99), ok=True)


# 27.12 "You see, water always finds a way into a lock. With no way out, it sits inside, rusts the parts,
#        and freezes solid. The tiny hole lets it drain right out."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    drain = T > 33.71
    if not drain:
        rust = clamp((T - 31.78) / 0.8)
        ice = clamp((T - 33.0) / 0.5)
        padlock(ctx, W / 2, 950, 1.15, hole=False, water=clamp((T - 27.6) / 1.6) * 0.6, rust=rust, ice=ice)
        for k in range(5):   # gotas entrando por arriba
            q = (T * 1.2 + k / 5) % 1.0
            if T < 29.7:
                circle(ctx, W / 2 - 160 + 80 * k, 450 + 250 * q, 14); fill(ctx, WATERC, 0.9)
        if T < 29.67:
            label(ctx, "WATER GETS IN", W / 2, 320, pop(lt, 27.57 - 27.12), rgb=(0.45, 0.70, 1.0), size=54)
        elif T < 31.78:
            label(ctx, "NO WAY OUT", W / 2, 320, pop(lt, 29.67 - 27.12), rgb=RED, size=58)
        elif T < 33.3:
            label(ctx, "RUST", W / 2, 320, pop(lt, 31.78 - 27.12), rgb=RUST, size=60)
        else:
            label(ctx, "FROZEN", W / 2, 320, pop(lt, 33.3 - 27.12), rgb=ICE, size=60)
    else:
        q = clamp((T - 33.8) / 1.5)
        padlock(ctx, W / 2, 900, 1.15, hole=True, water=0.6 * (1 - q))
        drops(ctx, W / 2 + 90 * 1.15, 900 + 225 * 1.15, 1.2, T, n=5)
        label(ctx, "DRAIN HOLE", W / 2, 320, pop(lt, 34.24 - 27.12), rgb=OKG, size=60)


# 35.73 "Like the hole at the bottom of a flower pot."
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    # maceta
    ctx.move_to(330, 760); ctx.line_to(750, 760); ctx.line_to(690, 1150); ctx.line_to(390, 1150); ctx.close_path()
    fill_ink(ctx, (0.80, 0.42, 0.25), 6)
    rrect(ctx, 300, 720, 480, 70, 16); fill_ink(ctx, (0.85, 0.48, 0.30), 6)
    for k in range(3):   # planta
        ctx.move_to(540, 720); ctx.curve_to(540 + 120 * (k - 1), 600, 540 + 160 * (k - 1), 520, 540 + 140 * (k - 1), 470); stroke(ctx, (0.25, 0.60, 0.30), 14)
        ellipse(ctx, 540 + 140 * (k - 1), 460, 50, 28); fill_ink(ctx, (0.35, 0.72, 0.38), 4)
    ellipse(ctx, 540, 1150, 30, 10); fill(ctx, INKC)
    drops(ctx, 540, 1170, 1.0, T, n=4)
    label(ctx, "FLOWER POT", W / 2, 320, pop(lt, 0.2), rgb=YELLOW, size=56)


# 37.55 "In other words, the hole wasn't a weakness. It was a drain."
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    sky(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    padlock(ctx, W / 2, 900, 1.4, hole=True)
    if T > 40.3:
        drops(ctx, W / 2 + 90 * 1.4, 900 + 225 * 1.4, 1.3, T, n=4)
    ctx.restore()
    if T < 40.3:
        stamp(ctx, "WEAKNESS?", W / 2, 330, (T - 39.36) / 0.25, col=RED, size=105)
    else:
        stamp(ctx, "A DRAIN", W / 2, 330, (T - 40.52) / 0.25, col=OKG, size=130)


# 40.95 "That's why the padlock on your gate has a tiny hole."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1350, P, col=(0.55, 0.50, 0.48))
    gate(ctx, W / 2, 900, 1.2)
    padlock(ctx, W / 2, 980, 0.85, hole=True)
    if T > 42.9:
        thumb_circle(ctx, W / 2 + 90 * 0.85, 980 + 220 * 0.85, 75, 60)
    ctx.restore()
    label(ctx, "YOUR GATE", W / 2, 300, pop(lt, 42.24 - 40.95), rgb=YELLOW, size=54)


# 43.43 "Because, just like" -> bucle
def e12(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.63, e2), (6.83, e3), (9.66, e4), (11.03, e5), (14.76, e6), (23.99, e7), (27.12, e8),
           (35.73, e9), (37.55, e10), (40.95, e11), (43.43, e12)]

SFX = [(0.2, "squish"), (0.9, "squish"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "crack"), (3.6, "whoosh"), (5.58, "pop"),
       (7.85, "tick"), (8.21, "drum"), (9.9, "pop"), (10.4, "pop"), (11.0, "whoosh"), (12.93, "pop"), (13.75, "pop"),
       (14.7, "whoosh"), (16.3, "squish"), (18.0, "crack"), (19.7, "thud"), (23.95, "whoosh"), (25.75, "tick"),
       (26.0, "ding"), (27.1, "whoosh"), (29.67, "thud"), (31.78, "squish"), (33.3, "crack"), (33.71, "pop"),
       (35.7, "whoosh"), (37.5, "thud"), (39.36, "thud"), (40.52, "thud"), (40.9, "whoosh"), (42.9, "pop"), (43.4, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    sky(ctx, T, P); ground(ctx, 1550, P, col=(0.55, 0.50, 0.48))
    padlock(ctx, W / 2, 1050, 1.6, hole=True)
    thumb_circle(ctx, W / 2 + 90 * 1.6, 1050 + 220 * 1.6, 90, 75)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["WHAT IS", ("THIS HOLE?", WHITE)], y=260, size=165)
