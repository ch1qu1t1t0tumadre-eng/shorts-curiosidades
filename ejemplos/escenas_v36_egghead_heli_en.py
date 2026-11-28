"""v36 (EN) estilo «EGGHEAD»: por qué los helicópteros llevan un rotor en la cola (par de reacción: si el motor
gira el rotor hacia un lado, el rotor gira el fuselaje hacia el otro; el rotor de cola empuja de lado y lo anula)."""
import os
from kit import *  # noqa
from estilo_v3 import *  # noqa
from egghead import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
ESTILO_SUBTITULO = "limpio"
Y_SUBTITULO = 1450
TAM_SUBTITULO = 120

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg")
B = {i: os.path.join(D, f"b{i}_hd.jpg") for i in range(1, 9)}

KID = (0.22, 0.48, 0.88)
RIVC = (0.85, 0.22, 0.22)
BOSSC = (0.45, 0.32, 0.22)
NAVY = (0.15, 0.20, 0.35)
GREEN = (0.30, 0.88, 0.45)
CYAN = (0.35, 0.85, 1.0)


def kid(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=KID, hat="helmet", hatcol=(1.0, 0.80, 0.20), k=1, **kw)


def boss(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=BOSSC, hat="cap", hatcol=NAVY, mustache=True, tie=(0.80, 0.10, 0.10), k=3, **kw)


def rival(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=RIVC, hat="beanie", hatcol=(0.95, 0.95, 0.97), k=5, **kw)


def zk(lt, dur, z0, z1):
    return keyframes(lt, [(0, z0), (dur, z1)])


def mp(x, y, zoom, cx, cy):
    return cx + zoom * (x - cx), cy + zoom * (y - cy)


def ring(ctx, x, y, r, a, w=12, col=(1, 0.2, 0.2)):
    ctx.new_path(); ctx.set_line_width(w); ctx.set_source_rgba(*col, a)
    ctx.arc(x, y, r * (0.6 + 0.4 * a), 0, math.tau); ctx.stroke()


def spin_blur(ctx, x, y, r, T, a=0.6):
    """Disco borroso de hélice girando."""
    for k in range(3):
        ang = T * 25 + k * 2.1
        ctx.new_path(); ctx.arc(x, y, r, ang, ang + 1.2); stroke(ctx, WHITE, 10, a * (0.8 - 0.2 * k))
        ctx.new_path(); ctx.arc(x, y, r * 0.7, ang + 3, ang + 4.0); stroke(ctx, WHITE, 8, a * (0.6 - 0.15 * k))


def curved_arrow(ctx, x, y, rx, ry, a0, a1, col, w, a):
    """Flecha curva sobre una elipse de a0 a a1 (radianes; a1 > a0 sentido horario en pantalla)."""
    if a <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry / rx)
    ctx.new_path()
    if a1 >= a0:
        ctx.arc(0, 0, rx, a0, a1)
    else:
        ctx.arc_negative(0, 0, rx, a0, a1)
    ctx.restore(); stroke(ctx, col, w, a)
    ex, ey = x + rx * math.cos(a1), y + ry * math.sin(a1)
    sg = 1 if a1 >= a0 else -1
    tx, ty = -rx * math.sin(a1) * sg, ry * math.cos(a1) * sg
    L = math.hypot(tx, ty) or 1; tx, ty = tx / L, ty / L
    nx, ny = -ty, tx
    ctx.new_path(); ctx.move_to(ex + tx * 40, ey + ty * 40)
    ctx.line_to(ex + nx * 26, ey + ny * 26); ctx.line_to(ex - nx * 26, ey - ny * 26); ctx.close_path()
    fill(ctx, col, a)


def hook_frame(ctx, lt, T, zoom):
    cx, cy = 540, 900
    bg(ctx, B[1], zoom=zoom, cx=cx, cy=cy)
    tx, ty = mp(148, 878, zoom, cx, cy)
    spin_blur(ctx, tx, ty, 70 * zoom, T, 0.7)
    ring(ctx, tx, ty, 120 * zoom, 1.0)
    kid(ctx, 780, 1720, 1.1, T, arm=0.85, look=-0.7, mood="happy")


# 0.03 "This guy stuck a tiny propeller on the tail of his helicopter on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.29:
        hook_frame(ctx, lt, T, zk(lt, 1.29, 1.0, 1.06))
    else:   # "propeller" -> corte: primer plano de la hélice de cola
        z = keyframes(lt - 1.29, [(0, 1.3), (dur - 1.29, 1.15)])
        bg(ctx, B[3], zoom=z, cx=621, cy=600)
        hx, hy = mp(621, 540, z, 621, 600)
        spin_blur(ctx, hx, hy, 300 * z, T, 0.5)
        ring(ctx, hx, hy, 360 * z, pop(lt, 1.35))
    gancho(ctx, ["WHY DO HELICOPTERS", ("HAVE A TAIL FAN?", WHITE)], T, t_fin=3.4, size=92)


# 4.10 "See, two teams are racing to build the first helicopter."
def e2(ctx, lt, dur, T):
    bg(ctx, B[2], zoom=zk(lt, dur, 1.15, 1.02), cx=540, cy=900)
    label(ctx, "THE KID", 290, 300, pop(lt, 0.3), rgb=KID, size=50)
    label(ctx, "RIVAL", 820, 300, pop(lt, 0.5), rgb=RIVC, size=50)
    if T > 5.92:
        label(ctx, "FIRST HELICOPTER WINS", W / 2, 170, pop(lt, 5.92 - 4.10), rgb=YELLOW, size=46)


# 6.83 "His boss sees the tail. Kid, that's a ceiling fan on a stick."
def e3(ctx, lt, dur, T):
    bg(ctx, B[3], zoom=zk(lt, dur, 1.05, 1.15), cx=621, cy=600, blur=3)
    spin_blur(ctx, 621, 540, 310, T, 0.35)
    boss(ctx, 230, 1700, 1.1, T, mood="shock" if T > 9.3 else "angry", arm2=0.55 if T > 7.4 else 0.0, look=0.6,
         talk=8.1 < T < 10.1)
    kid(ctx, 870, 1700, 0.95, T, mood="normal", look=-0.6)
    bubble(ctx, "KID, THAT'S A CEILING FAN!", W / 2, 300, pop(lt, 8.17 - 6.83), size=42)


# 10.18 "The other team builds one giant rotor. Clean. Simple. Everybody loves it."
def e4(ctx, lt, dur, T):
    bg(ctx, B[4], zoom=zk(lt, dur, 1.0, 1.1), cx=540, cy=800)
    rival(ctx, 820, 1700, 1.1, T, mood="smug", arm=0.8 if T > 11.37 else 0.1, look=-0.5)
    if T > 11.59:
        label(ctx, "ONE GIANT ROTOR", W / 2, 260, pop(lt, 11.59 - 10.18), rgb=RIVC, size=50)
    if T > 12.39:
        label(ctx, "CLEAN", 250, 1050, pop(lt, 12.39 - 10.18), rgb=WHITE, size=46)
    if T > 13.06:
        label(ctx, "SIMPLE", 250, 1170, pop(lt, 13.06 - 10.18), rgb=YELLOW, size=46)
    if T > 13.44:
        for k in range(3):
            icon(ctx, "❤️", 330 + k * 150, 400 - 25 * math.sin(T * 3 + k), 100, pop(lt, 13.44 - 10.18 + 0.15 * k))


# 14.37 "Then the test flight."
def e5(ctx, lt, dur, T):
    bg(ctx, B[5], zoom=zk(lt, dur, 1.05, 1.2), cx=540, cy=900)
    label(ctx, "TEST FLIGHT", W / 2, 300, pop(lt, 0.2), rgb=YELLOW, size=58)
    rival(ctx, 270, 1720, 0.95, T, mood="smug", arm2=0.9)
    kid(ctx, 820, 1720, 0.95, T, mood="normal", arm=0.6)


# 15.53 "The rotor spins up, and the whole helicopter starts spinning the other way. Faster and faster, like a top."
def e6(ctx, lt, dur, T):
    ts = 17.69
    ang = 0.0 if T < ts else -0.9 * (T - ts) ** 2
    z = 1.0 if T < ts else 2.25
    ctx.save()
    if T >= ts:
        ctx.translate(648, 1026); ctx.rotate(ang); ctx.translate(-648, -1026)
    bg(ctx, B[6], zoom=z, cx=648, cy=1026, shake=0.6 if T > 19.1 else 0.2, T=T)
    ctx.restore()
    if T < ts:
        curved_arrow(ctx, 648, 820, 300, 70, -2.6, 0.2, CYAN, 14, pop(lt, 15.98 - 15.53))
        label(ctx, "ROTOR SPINS", W / 2, 300, pop(lt, 15.98 - 15.53), rgb=CYAN, size=50)
    else:
        curved_arrow(ctx, 540, 1000, 380, 380, 0.4, -2.3, RED, 18, pop(lt, ts - 15.53))
        label(ctx, "BODY SPINS THE OTHER WAY", W / 2, 260, pop(lt, ts - 15.53), rgb=RED, size=42)
        if T > 20.58:
            stamp(ctx, "LIKE A TOP", W / 2, 520, (T - 20.58) / 0.25, size=86)


# 21.00 "The kid's helicopter lifts off perfectly straight."
def e7(ctx, lt, dur, T):
    lift = ease(clamp((T - 21.4) / 1.5))
    ctx.save(); ctx.translate(0, 60 * (1 - lift))
    bg(ctx, B[7], zoom=zk(lt, dur, 1.08, 1.12), cx=540, cy=900)
    ctx.restore()
    tx, ty = mp(68, 392, 1.1, 540, 900)
    spin_blur(ctx, tx, ty + 60 * (1 - lift), 60, T, 0.6)
    label(ctx, "THE KID'S HELICOPTER", W / 2, 1000, pop(lt, 0.2), rgb=KID, size=46)
    kid(ctx, 250, 1720, 1.0, T, arm=0.95, arm2=0.9 + 0.08 * math.sin(T * 8), mood="happy")
    if T > 22.67:
        check(ctx, 820, 1200, 1.3, pop(lt, 22.67 - 21.0), ok=True)
        label(ctx, "STRAIGHT", 820, 1060, pop(lt, 22.67 - 21.0), rgb=GREEN, size=46)


def top_view(ctx, x, y, s, T, rot, tail_on):
    """Helicóptero visto desde arriba (esquema)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 60); ctx.line_to(0, 470); stroke(ctx, (0.20, 0.42, 0.82), 26)
    ctx.save(); ctx.scale(1, 1.45); circle(ctx, 0, 0, 110); ctx.restore()
    fill_ink(ctx, (0.25, 0.50, 0.90), 6)
    ctx.save(); ctx.translate(0, -70); ctx.scale(1, 0.7); circle(ctx, 0, 0, 70); ctx.restore(); fill(ctx, (0.7, 0.9, 1.0), 0.9)
    # tail rotor
    ctx.new_path(); ctx.move_to(-10, 430); ctx.line_to(-10, 510); stroke(ctx, (0.15, 0.15, 0.2), 14)
    if tail_on:
        ctx.new_path(); ctx.move_to(-10, 410); ctx.line_to(-10, 530); stroke(ctx, WHITE, 8, 0.6)
    # main rotor disc
    circle(ctx, 0, 0, 330); fill(ctx, WHITE, 0.10)
    for k in range(2):
        a = T * 14 + k * math.pi / 2
        ctx.new_path(); ctx.move_to(-330 * math.cos(a), -330 * math.sin(a)); ctx.line_to(330 * math.cos(a), 330 * math.sin(a))
        stroke(ctx, (0.15, 0.15, 0.2), 16, 0.8)
    circle(ctx, 0, 0, 22); fill(ctx, (0.15, 0.15, 0.2))
    ctx.restore()


# 23.44 "You see, when the engine pushes the rotor one way, the rotor pushes the body the other way.
#        The tail propeller pushes sideways and cancels that spin."
def e8(ctx, lt, dur, T):
    bg(ctx, B[7], zoom=1.1, cx=540, cy=900, blur=8, dark=0.55)
    label(ctx, "SEEN FROM ABOVE", W / 2, 180, pop(lt, 0.15), rgb=WHITE, size=46)
    t_body, t_tail = 26.26, 28.62
    rot = 0.0
    if T > t_body:
        rot = -0.35 * ease(clamp((T - t_body) / 1.6))
    if T > t_tail:
        rot = -0.35 * (1 - ease(clamp((T - t_tail) / 1.2)))
    top_view(ctx, 540, 760, 0.9, T, rot, T > 27.95)
    if T > 24.41:
        curved_arrow(ctx, 540, 760, 360, 360, -2.4, -0.7, CYAN, 16, pop(lt, 24.41 - 23.44))
        label(ctx, "ROTOR", 860, 380, pop(lt, 24.41 - 23.44), rgb=CYAN, size=46)
    if T > t_body:
        a = pop(lt, t_body - 23.44) * (1 - ease(clamp((T - 29.7) / 0.6)) * 0.7)
        curved_arrow(ctx, 540, 760, 150, 150, 1.6, 3.4, RED, 16, a)
        label(ctx, "BODY", 220, 900, a, rgb=RED, size=46)
    if T > 27.95:
        a = pop(lt, 27.95 - 23.44)
        bx, by = 540 + math.sin(-rot) * 0, 760 + 0.9 * 470
        ctx.new_path(); ctx.move_to(bx + 10, by); ctx.line_to(bx + 230, by); stroke(ctx, GREEN, 18, a)
        ctx.new_path(); ctx.move_to(bx + 270, by); ctx.line_to(bx + 220, by - 30); ctx.line_to(bx + 220, by + 30)
        ctx.close_path(); fill(ctx, GREEN, a)
        label(ctx, "TAIL PUSH", bx + 160, by - 80, a, rgb=GREEN, size=42)
    if T > 29.70:
        stamp(ctx, "CANCELED", W / 2, 1290, (T - 29.70) / 0.25, col=(0.30, 0.78, 0.40), size=80)


# 30.78 "Like an office chair: swing your arms one way, and the chair turns the other."
def e9(ctx, lt, dur, T):
    bg(ctx, B[8], zoom=zk(lt, dur, 1.0, 1.06), cx=540, cy=1200)
    label(ctx, "OFFICE CHAIR", W / 2, 230, pop(lt, 0.15), rgb=YELLOW, size=52)
    sw = math.sin((T - 31.64) * 5) if T > 31.64 else 0.0
    kid(ctx, 540, 1250, 0.75, T, arm=0.5 + 0.35 * sw, arm2=0.5 - 0.35 * sw, mood="happy", look=-sw * 0.6)
    if T > 31.64:
        curved_arrow(ctx, 540, 860, 300, 60, -2.6, -0.5, CYAN, 14, pop(lt, 31.64 - 30.78))
        label(ctx, "ARMS", 880, 780, pop(lt, 31.64 - 30.78), rgb=CYAN, size=44)
    if T > 33.06:
        curved_arrow(ctx, 540, 1330, 330, 70, 0.3, -3.4 + 0.5, RED, 14, pop(lt, 33.06 - 30.78))
        label(ctx, "CHAIR", 180, 1250, pop(lt, 33.06 - 30.78), rgb=RED, size=44)


# 34.04 "In other words, the tiny fan wasn't a joke. It was the steering wheel."
def e10(ctx, lt, dur, T):
    bg(ctx, B[3], zoom=punch(lt, big=1.5, end=1.3, dur=dur), cx=621, cy=540)
    spin_blur(ctx, 621, 540, 330, T, 0.4)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.15); ctx.paint()
    if T > 36.22:
        stamp(ctx, "NOT A JOKE", W / 2, 300, (T - 36.22) / 0.25, size=96)
    if T > 37.08:
        stamp(ctx, "STEERING", W / 2, 1230, (T - 37.08) / 0.25, col=(0.30, 0.78, 0.40), size=110)


# 37.76 "That's why helicopters have a little rotor on the tail."
def e11(ctx, lt, dur, T):
    z = zk(lt, dur, 2.0, 2.3)
    bg(ctx, B[1], zoom=z, cx=0, cy=878)
    tx, ty = 148 * z, 878
    spin_blur(ctx, tx, ty, 70 * z, T, 0.6)
    ring(ctx, tx, ty, 120 * z, pop(lt, 39.29 - 37.76))
    label(ctx, "EVERY HELICOPTER", W / 2, 300, pop(lt, 38.21 - 37.76), rgb=YELLOW, size=52)
    if T > 39.29:
        label(ctx, "HAS A TAIL ROTOR", W / 2, 420, pop(lt, 39.29 - 37.76), rgb=GREEN, size=52)


# 40.41 "Because, just like" -> bucle (mismo encuadre que el fotograma 0)
def e12(ctx, lt, dur, T):
    hook_frame(ctx, lt, T, 1.0)


ESCENAS = [(0.0, e1), (4.10, e2), (6.83, e3), (10.18, e4), (14.37, e5), (15.53, e6), (21.00, e7), (23.44, e8),
           (30.78, e9), (34.04, e10), (37.76, e11), (40.41, e12)]

SFX = [(0.1, "pop"), (1.29, "whoosh"), (1.35, "pop"), (4.05, "whoosh"), (4.4, "pop"), (4.6, "pop"), (5.92, "ding"),
       (6.8, "whoosh"), (8.17, "drum"), (10.15, "whoosh"), (11.59, "ding"), (12.39, "pop"), (13.06, "pop"),
       (13.44, "pop"), (14.33, "whoosh"), (15.0, "rise"), (15.5, "whoosh"), (15.98, "rise"), (17.69, "thud"),
       (19.13, "rise"), (20.58, "thud"), (20.97, "whoosh"), (21.4, "rise"), (22.67, "ding"), (23.4, "whoosh"),
       (24.41, "pop"), (26.26, "thud"), (27.95, "pop"), (29.70, "ding"), (30.75, "whoosh"), (31.64, "pop"),
       (33.06, "pop"), (34.0, "whoosh"), (36.22, "thud"), (37.08, "thud"), (37.72, "whoosh"), (39.29, "pop"),
       (40.38, "whoosh")]


def MINIATURA(ctx):
    bg(ctx, B[1], zoom=1.6, cx=300, cy=860)
    thumb_vignette(ctx, 0.35)
    thumb_text(ctx, ["WHY DO HELICOPTERS", ("HAVE A TAIL FAN?", WHITE)], y=260, size=120)
    tx, ty = mp(148, 878, 1.6, 300, 860)
    thumb_circle(ctx, tx, ty, 190, 190)
