"""v80 (EN) formato «historia»: por qué muchas alcachofas de ducha tienen boquillas de goma.
El agua del grifo lleva minerales; al secarse dejan una costra de cal que tapa los agujeros. Las boquillas de silicona
son blandas: se doblan al frotarlas con el dedo y la cal se desprende. Fuentes: hansgrohe «QuickClean», American
Standard «Easy Clean Spray Nozzles»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.13, 36.42)   # "You see" -> "...ice cube tray."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TILE = (0.72, 0.86, 0.92)
CHROME = (0.80, 0.83, 0.88)
RUBBER = (0.30, 0.32, 0.36)
CRUST = (0.95, 0.94, 0.86)
WATER = (0.55, 0.80, 1.0)


def bath_bg(ctx, wall=TILE, floor_y=1350):
    ctx.rectangle(-300, -300, W + 600, floor_y + 300); fill(ctx, wall)
    for y in range(-300, floor_y, 120):
        ctx.move_to(-300, y); ctx.line_to(W + 300, y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    for x in range(-260, W + 300, 120):
        ctx.move_to(x, -300); ctx.line_to(x, floor_y); stroke(ctx, mix(wall, INKC, 0.12), 3)
    ctx.rectangle(-300, floor_y, W + 600, 1200); fill_ink(ctx, (0.90, 0.90, 0.94), 5)


def nozzles(n_rings=3):
    pts = [(0.0, 0.0)]
    for r in range(1, n_rings + 1):
        k = 6 * r
        for i in range(k):
            a = 2 * math.pi * i / k + 0.2 * r
            pts.append((r / (n_rings + 0.6) * math.cos(a), r / (n_rings + 0.6) * math.sin(a)))
    return pts


NOZ = nozzles(3)


def shower_head(ctx, x, y, s, T, nubs=True, clog=0.0, spray=1.0, rub=None, tilt=0.62, neck=True):
    """Alcachofa vista desde abajo-delante (cara en elipse). nubs = boquillas de goma; clog 0..1 = cal tapando;
    spray 0..1 = chorro; rub = (indice boquilla, 0..1) boquilla doblándose bajo el dedo."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    R = 300
    if spray > 0:
        for i, (u, v) in enumerate(NOZ):
            if clog > 0 and (i * 7 % 10) / 10 < clog:
                continue
            px, py = u * R, v * R * tilt
            for j in range(3):
                q = (T * 2.4 + j / 3 + i * 0.13) % 1.0
                ln = 520 * spray
                ctx.move_to(px * (1 + 0.3 * q), py + 40 + ln * q); ctx.line_to(px * (1 + 0.3 * (q + 0.05)), py + 40 + ln * (q + 0.12))
                stroke(ctx, WATER, 5 + 3 * spray, 0.8)
    if neck:
        ctx.move_to(R * 0.75, -R * tilt * 0.6); ctx.line_to(R * 1.6, -R * 1.6); stroke(ctx, mix(CHROME, INKC, 0.15), 60)
        ctx.move_to(R * 0.75, -R * tilt * 0.6); ctx.line_to(R * 1.6, -R * 1.6); stroke(ctx, CHROME, 44)
    ellipse(ctx, 0, -28, R * 1.04, R * tilt * 1.04); fill_ink(ctx, mix(CHROME, INKC, 0.15), 5)
    ellipse(ctx, 0, 0, R, R * tilt); fill_ink(ctx, CHROME, 5)
    ellipse(ctx, -R * 0.35, -R * tilt * 0.45, R * 0.35, R * tilt * 0.12); fill(ctx, WHITE, 0.5)
    for i, (u, v) in enumerate(NOZ):
        px, py = u * R, v * R * tilt
        plugged = clog > 0 and (i * 7 % 10) / 10 < clog
        if nubs:
            bend = 0.0
            if rub is not None and rub[0] == i:
                bend = rub[1]
            ctx.save(); ctx.translate(px, py)
            ellipse(ctx, 14 * bend, -4, 22, 16); fill_ink(ctx, RUBBER, 3)
            ellipse(ctx, 14 * bend - 6, -9, 7, 4); fill(ctx, WHITE, 0.5)
            circle(ctx, 14 * bend, -4, 5); fill(ctx, (0.05, 0.05, 0.07))
            ctx.restore()
        else:
            circle(ctx, px, py, 9); fill(ctx, (0.08, 0.08, 0.10))
        if plugged:
            ellipse(ctx, px, py - 3, 20, 13); fill_ink(ctx, CRUST, 2)
    ctx.restore()


def glue_gun(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -40, -30, 200, 70, 24); fill_ink(ctx, (0.95, 0.55, 0.20), 4)
    rrect(ctx, 80, 30, 50, 120, 16); fill_ink(ctx, (0.95, 0.55, 0.20), 4)
    ctx.move_to(-40, -10); ctx.line_to(-110, 5); ctx.line_to(-40, 20); ctx.close_path(); fill_ink(ctx, (0.75, 0.76, 0.80), 3)
    ctx.restore()


def bather(ctx, x, y, s, T, mood="normal", foam=0.0):
    """Persona en la ducha (cabeza y hombros) con espuma de champú."""
    worker(ctx, x, y, s, T, col=(0.98, 0.84, 0.70), k=6, mood=mood, hat_kind="none")
    if foam > 0:
        for k in range(7):
            circle(ctx, x - 55 * s + 18 * s * k, y - 60 * s - 12 * s * math.sin(k * 1.3), 26 * s * foam); fill_ink(ctx, WHITE, 3)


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
    """El chico pega boquillas de goma en una alcachofa gigante (acción desde el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bath_bg(ctx)
    shower_head(ctx, 470, 860, 1.25, T, nubs=True, spray=0.0)
    ph = math.sin(T * 8)
    gx, gy = 470 + 1.25 * 150 + 30 * ph, 860 + 1.25 * 40
    glue_gun(ctx, gx + 90, gy + 20, 1.1, rot=-0.25)
    for j in range(3):
        q = (T * 2.0 + j / 3) % 1.0
        circle(ctx, gx - 10, gy + 30 + 200 * q, 8); fill(ctx, (1.0, 1.0, 0.9), 1 - q)
    worker(ctx, 900, 1100, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.8 + 0.2 * ph, hat_kind="none")
    ctx.restore()


# 0.03 "This guy glued rubber nubs on every shower head on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con gomas, chorro lleno ✓ / metal con cal, hilillo ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.06), (dur - 1.65, 1.0)]), W / 2, 950)
        bath_bg(ctx)
        ctx.save(); ctx.rectangle(0, 0, W / 2 - 6, H); ctx.clip()
        shower_head(ctx, 270, 620, 0.62, T, nubs=True, spray=1.0, neck=False)
        ctx.restore()
        ctx.save(); ctx.rectangle(W / 2 + 6, 0, W / 2, H); ctx.clip()
        shower_head(ctx, 810, 620, 0.62, T, nubs=False, clog=0.8, spray=0.35, neck=False)
        ctx.restore()
        ctx.rectangle(W / 2 - 6, 0, 12, H); fill(ctx, WHITE)
        ctx.restore()
        check(ctx, 270, 1200, 1.4, pop(lt, 1.80), ok=True)
        check(ctx, 810, 1200, 1.4, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY THE", ("RUBBER NUBS?", WHITE)], T, t_fin=2.8, size=92)


# 3.53 "See, two companies are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S SHOWERS")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL SHOWERS")
    ctx.restore()
    label(ctx, "BEST SHOWER HEAD", W / 2, 300, pop(lt, 3.99 - 3.53), rgb=YELLOW, size=54)


# 5.01 "His boss sees the nubs. Kid, it looks like a toy."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    shower_head(ctx, 640, 760, 0.75, T, nubs=True, spray=0.0)
    worker(ctx, 190, 900, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 6.00 else "normal", look=1)
    if T > 6.00:
        thumb_circle(ctx, 640, 760, 250, 160)
    ctx.restore()
    label(ctx, "BOSS", 190, 700, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, IT LOOKS LIKE A TOY!", W / 2, 330, pop(lt, 6.61 - 5.01), size=50)


# 8.00 "But the kid keeps gluing."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bath_bg(ctx)
    for k in range(3):
        shower_head(ctx, 330, 560 + k * 280, 0.36, T, nubs=T > 8.27 + 0.35 * k, spray=0.0, neck=False)
    worker(ctx, 860, 950, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.44 "The other company makes shiny metal shower heads with perfect little holes. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    shower_head(ctx, 440, 760, 0.72, T, nubs=False, spray=0.0)
    tw = 0.5 + 0.5 * math.sin(T * 6)
    icon(ctx, "✨", 640, 600, 90 + 30 * tw, 1.0)
    worker(ctx, 900, 980, 0.7, T, col=RIV, k=2, mood="feliz", hat_kind="none")
    if T > 12.88:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1270, 100, pop(lt, 12.88 - 9.44 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL SHOWERS", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SHINY METAL", W / 2, 420, pop(lt, 10.44 - 9.44), rgb=YELLOW, size=52)


# 13.87 "Then the families move in."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.75, 0.45))
    house2(ctx, W / 2, 1250, 1.8, col=(0.95, 0.82, 0.55))
    for k in range(3):
        x = -100 + 260 * clamp((T - 13.9) / 1.0) + k * 150
        worker(ctx, x, 1000 + (k % 2) * 30, 0.5 + 0.1 * (k == 0), T, col=((0.45, 0.70, 0.45), (0.80, 0.55, 0.85), (0.95, 0.65, 0.30))[k],
               k=k, mood="feliz", hat_kind="none")
    ctx.restore()
    label(ctx, "MOVE-IN DAY", W / 2, 330, pop(lt, 14.42 - 13.87), rgb=YELLOW, size=58)


# 15.26 "Month one, the spray gets weaker. Month three, half the holes are plugged. By month six, a guy is standing
#        under a trickle, shampoo still in his hair."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 17.00 else (1 if T < 18.86 else 2)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bath_bg(ctx, wall=(0.95, 0.86, 0.86))
    if stage == 0:
        shower_head(ctx, W / 2, 620, 0.72, T, nubs=False, clog=0.2, spray=0.7)
    elif stage == 1:
        shower_head(ctx, W / 2, 620, 0.72, T, nubs=False, clog=0.55, spray=0.6)
        thumb_circle(ctx, W / 2, 620, 240, 160)
    else:
        bather(ctx, 470, 1000, 1.1, T, mood="triste", foam=1.0)
        shower_head(ctx, 620, 640, 0.55, T, nubs=False, clog=0.9, spray=0.0)
        for j in range(4):
            q = (T * 1.6 + j / 4) % 1.0
            ellipse(ctx, 600 - 90 * q, 720 + 230 * q, 9, 14); fill_ink(ctx, WATER, 2)
    ctx.restore()
    step = ("MONTH 1", "MONTH 3", "MONTH 6")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S SHOWERS", step, col=RED)
    if stage == 0 and T > 15.95:
        label(ctx, "WEAKER", W / 2, 1290, pop(lt, 15.95 - 15.26), rgb=RED, size=58)
    if stage == 1 and T > 18.12:
        label(ctx, "PLUGGED", W / 2, 1290, pop(lt, 18.12 - 15.26), rgb=RED, size=58)
    if stage == 2 and T > 20.89:
        label(ctx, "A TRICKLE", W / 2, 1290, pop(lt, 20.89 - 15.26), rgb=RED, size=58)


# 22.71 "His boss checks the kid's showers. Full spray."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bath_bg(ctx)
    bather(ctx, 470, 1000, 1.1, T, mood="feliz")
    shower_head(ctx, 600, 560, 0.55, T, nubs=True, spray=1.0)
    worker(ctx, 930, 950, 0.6, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 24.45 else "normal")
    ctx.restore()
    label(ctx, "THE KID'S SHOWERS", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "FULL SPRAY", W / 2, 1290, pop(lt, 24.45 - 22.71), rgb=OKG, size=60)


# 25.13 "You see, tap water carries minerals. Every time it dries, it leaves a thin crust that slowly plugs the holes."
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    if T < 27.02:   # gota con minerales
        ctx.move_to(W / 2, 520); ctx.curve_to(W / 2 + 260, 860, W / 2 + 220, 1150, W / 2, 1150)
        ctx.curve_to(W / 2 - 220, 1150, W / 2 - 260, 860, W / 2, 520); fill_ink(ctx, WATER, 6)
        for k in range(14):
            circle(ctx, W / 2 - 140 + (k * 61 % 280), 820 + (k * 37 % 280) + 10 * math.sin(T * 3 + k), 12); fill_ink(ctx, CRUST, 2)
    else:           # agujero de metal tapándose
        ctx.save(); ctx.translate(W / 2, 900); ctx.scale(3.2, 3.2)
        circle(ctx, 0, 0, 120); fill_ink(ctx, CHROME, 3)
        circle(ctx, 0, 0, 40); fill(ctx, (0.08, 0.08, 0.10))
        g = clamp((T - 27.6) / 2.6)
        circle(ctx, 0, 0, 40 * g); fill(ctx, CRUST)
        for k in range(10):
            a = k * 0.63
            circle(ctx, 46 * math.cos(a), 46 * math.sin(a), 10 * g); fill(ctx, CRUST)
        ctx.restore()
    ctx.restore()
    label(ctx, "MINERALS", W / 2, 330, pop(lt, 26.48 - 25.13), rgb=YELLOW, size=58)
    if T > 28.93:
        label(ctx, "CRUST", W / 2, 1290, pop(lt, 28.93 - 25.13), rgb=RED, size=60)


# 30.95 "But soft rubber nubs bend, so one rub of your finger cracks the crust right off."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(2.6, 2.6)
    rrect(ctx, -170, 40, 340, 60, 10); fill_ink(ctx, CHROME, 3)
    bend = 0.0
    if T > 31.72:
        bend = 0.6 * math.sin(clamp((T - 31.72) / 1.6) * math.pi * 2)
    ctx.save(); ctx.translate(0, 40); ctx.rotate(bend * 0.5)
    rrect(ctx, -40, -120, 80, 125, 30); fill_ink(ctx, RUBBER, 3)
    circle(ctx, 0, -100, 10); fill(ctx, (0.05, 0.05, 0.07))
    if T < 33.80:
        rrect(ctx, -48, -135, 96, 40, 14); fill_ink(ctx, CRUST, 2)
    ctx.restore()
    if T > 33.80:   # trozos de cal cayendo
        q = clamp((T - 33.80) / 1.0)
        for k in range(5):
            rrect(ctx, -60 + 30 * k + 20 * q * (k - 2), -120 + 200 * q * q, 22, 14, 4); fill(ctx, CRUST, 1 - q * 0.5)
    ctx.restore()
    fx = W / 2 - 80 + 160 * math.sin(T * 6) * (T > 32.77)
    ellipse(ctx, fx, 620, 110, 70); fill_ink(ctx, (0.98, 0.84, 0.70), 5)
    ctx.restore()
    label(ctx, "SOFT RUBBER", W / 2, 300, pop(lt, 31.47 - 30.95), rgb=YELLOW, size=56)
    if T > 33.80:
        label(ctx, "CRACKS OFF", W / 2, 1290, pop(lt, 33.80 - 30.95), rgb=OKG, size=58)


# 35.11 "Like twisting an ice cube tray."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    tw = 0.25 * math.sin(clamp((T - 35.3) / 0.8) * math.pi)
    ctx.save(); ctx.translate(W / 2, 950); ctx.rotate(tw * 0.3)
    rrect(ctx, -380, -130, 760, 260, 30); fill_ink(ctx, (0.55, 0.80, 0.95), 5)
    for k in range(5):
        pop_up = 60 * clamp((T - 35.6 - 0.08 * k) / 0.3)
        rrect(ctx, -330 + k * 140, -80 - pop_up, 110, 110, 16); fill_ink(ctx, (0.92, 0.97, 1.0), 4)
    ctx.restore()
    ctx.restore()
    label(ctx, "ICE CUBE TRAY", W / 2, 330, pop(lt, 35.30 - 35.11), rgb=YELLOW, size=56)


# 36.42 "In other words, the nubs weren't a toy. They were a cleaning trick."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bath_bg(ctx)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    shower_head(ctx, W / 2, 860, 1.0, T, nubs=True, spray=1.0 if T > 39.03 else 0.0, neck=False)
    ctx.restore()
    if T < 38.52:
        stamp(ctx, "A TOY?", W / 2, 330, (T - 38.11) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "A CLEANING TRICK", W / 2, 330, (T - 39.03) / 0.25, col=OKG, size=80)


# 39.66 "That's why your shower head has rubber nubs."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bath_bg(ctx, wall=(0.88, 0.90, 0.96))
    shower_head(ctx, 480, 780, 0.9, T, nubs=True, spray=0.6)
    if T > 41.16:
        thumb_circle(ctx, 480, 780, 290, 190)
    ctx.restore()
    label(ctx, "YOUR SHOWER", W / 2, 300, pop(lt, 40.21 - 39.66), rgb=YELLOW, size=58)


# 42.03 "Because, just like" -> bucle
def e14(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.53, e2), (5.01, e3), (8.00, e4), (9.44, e5), (13.87, e6), (15.26, e7), (22.71, e8),
           (25.13, e9), (30.95, e10), (35.11, e11), (36.42, e12), (39.66, e13), (42.03, e14)]

SFX = [(0.3, "squish"), (0.9, "squish"), (1.5, "squish"), (1.65, "whoosh"), (1.80, "ding"), (2.00, "thud"),
       (3.5, "whoosh"), (3.99, "pop"), (4.95, "whoosh"), (6.00, "tick"), (6.61, "drum"), (7.95, "whoosh"),
       (8.27, "squish"), (8.62, "squish"), (8.97, "squish"), (9.4, "whoosh"), (10.44, "pop"), (12.88, "pop"),
       (13.85, "whoosh"), (14.42, "bell"), (15.2, "whoosh"), (15.95, "tick"), (17.00, "tick"), (18.12, "thud"),
       (18.86, "tick"), (20.89, "drum"), (22.65, "whoosh"), (24.45, "ding"), (25.1, "whoosh"), (26.48, "pop"),
       (28.93, "thud"), (30.9, "whoosh"), (31.72, "squish"), (33.80, "crack"), (35.05, "whoosh"), (35.6, "pop"),
       (38.11, "thud"), (39.03, "thud"), (39.6, "whoosh"), (41.16, "pop"), (41.98, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bath_bg(ctx, floor_y=1600)
    shower_head(ctx, 480, 1000, 1.25, 0.0, nubs=True, spray=0.0)
    thumb_circle(ctx, 480, 1000, 400, 260)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("RUBBER NUBS?", WHITE)], y=260, size=150)
