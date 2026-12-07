"""v63 (EN) formato «historia»: por qué el gancho del metro (cinta métrica) está flojo
(el gancho tiene grosor; al tirar desde un borde se desliza hacia fuera y al empujar contra una pared se desliza hacia dentro,
justo su propio grosor, así que la medida siempre empieza en el cero de verdad)."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(24.05, 34.17)   # "You see" -> "fixes itself."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
TAPE = (1.0, 0.82, 0.15)
CASE = (0.98, 0.72, 0.10)
METAL = (0.72, 0.74, 0.80)
WOODL = (0.85, 0.66, 0.42)
WALL = (0.92, 0.88, 0.80)
FLOORC = (0.66, 0.50, 0.34)


def tape(ctx, x0, x1, y, h, ticks=True, num_from=0):
    """Cinta amarilla horizontal de x0 a x1 (x0 = extremo del gancho)."""
    rrect(ctx, min(x0, x1), y - h / 2, abs(x1 - x0), h, 6); fill_ink(ctx, TAPE, 4)
    if ticks:
        step = h * 0.55
        n = int(abs(x1 - x0) / step)
        for i in range(n):
            xx = x0 + i * step * (1 if x1 > x0 else -1)
            L = h * (0.45 if i % 4 == 0 else 0.22)
            ctx.move_to(xx, y - h / 2); ctx.line_to(xx, y - h / 2 + L); stroke(ctx, INKC, max(2, h * 0.05))


def hook(ctx, x, y, h, s=1.0, side=-1):
    """Gancho metálico en el extremo de la cinta; (x, y) = extremo de la cinta; side=-1 baja hacia la izquierda."""
    th = h * 0.32 * s
    ctx.rectangle(x - (th if side < 0 else 0), y - h * 0.65, th, h * 2.6); fill_ink(ctx, METAL, 4)
    for k in range(2):     # remaches en ranuras alargadas (se ve que se puede mover)
        cx = x + (h * 0.55 + k * h * 0.6) * (-side)
        rrect(ctx, cx - h * 0.2, y - h * 0.14, h * 0.4, h * 0.28, h * 0.14); fill(ctx, (0.25, 0.25, 0.3))
        circle(ctx, cx, y, h * 0.11); fill_ink(ctx, METAL, 2)


def case(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -150, 300, 300, 60); fill_ink(ctx, CASE, 7)
    circle(ctx, 0, 0, 90); fill_ink(ctx, (0.15, 0.15, 0.18), 6)
    circle(ctx, 0, 0, 30); fill(ctx, METAL)
    rrect(ctx, -170, 110, 120, 60, 20); fill_ink(ctx, (0.15, 0.15, 0.18), 5)
    ctx.restore()


def screwdriver(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-8, -200, 16, 200); fill_ink(ctx, METAL, 3)
    rrect(ctx, -30, -400, 60, 200, 24); fill_ink(ctx, (0.85, 0.25, 0.25), 5)
    ctx.restore()


def bench_room(ctx, T, P, y=1250):
    sky(ctx, T, P)
    ctx.rectangle(-200, 300, W + 400, y - 300); fill(ctx, WALL)
    ctx.rectangle(-200, y, W + 400, 900); fill_ink(ctx, FLOORC, 5)
    ctx.rectangle(-200, y, W + 400, 24); fill(ctx, mix(FLOORC, WHITE, 0.25))


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico afloja con un destornillador gigante el gancho del metro, que baila (acción desde el fotograma 0)."""
    P = pal(T)
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 950)
    bench_room(ctx, T, P)
    case(ctx, 720, 1010, 1.35)
    wig = 20 * math.sin(T * 16)
    tape(ctx, 200 + wig, 560, 880, 170)
    hook(ctx, 200 + wig, 880, 170, 1.0, side=-1)
    ph = 1 - abs((T * 2.0) % 2 - 1)
    screwdriver(ctx, 300, 870, 1.15, rot=0.55 + 0.25 * ph)
    for j in range(3):
        ctx.arc(150, 900, 200 + 30 * j, 3.2 + 0.2 * ph, 3.9 + 0.2 * ph); stroke(ctx, YELLOW, 7)
    worker(ctx, 935, 600, 1.1, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.6, hat_kind="none")
    ctx.move_to(865, 760); ctx.line_to(300 + 330 * math.sin(0.55 + 0.25 * ph) + 40, 880 - 330 * math.cos(0.55 + 0.25 * ph)); stroke(ctx, INKC, 14)
    ctx.restore()


def board(ctx, x, y, w, h=70):
    rrect(ctx, x, y, w, h, 8); fill_ink(ctx, WOODL, 5)
    for k in range(3):
        ctx.move_to(x + 20, y + 18 + k * 18); ctx.curve_to(x + w * 0.3, y + 10 + k * 18, x + w * 0.6, y + 26 + k * 18, x + w - 20, y + 16 + k * 18)
        stroke(ctx, mix(WOODL, INKC, 0.3), 2)


# 0.03 "This guy made the metal hook on his tape measures loose on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.70:
        hero(ctx, lt, T, dur, 1.12, 1.04)
    else:   # corte: el estante encaja ✓ / se queda corto ✗
        P = pal(T)
        ctx.save(); camera(ctx, keyframes(lt - 1.7, [(0, 1.08), (dur - 1.7, 1.0)]), W / 2, 900)
        bench_room(ctx, T, P); ctx.restore()
        for cx, ok in ((280, True), (800, False)):
            ctx.rectangle(cx - 220, 760, 40, 480); fill_ink(ctx, (0.6, 0.6, 0.65), 4)
            ctx.rectangle(cx + 180, 760, 40, 480); fill_ink(ctx, (0.6, 0.6, 0.65), 4)
            board(ctx, cx - 180 if ok else cx - 180, 960, 360 if ok else 320)
            if not ok:
                ctx.rectangle(cx + 140, 955, 40, 80); fill(ctx, RED, 0.55)
        check(ctx, 280, 600, 2.0, pop(lt, 1.85), ok=True)
        check(ctx, 800, 600, 2.0, pop(lt, 2.05), ok=False)
    gancho(ctx, ["WHY IS THE TAPE", ("HOOK LOOSE?", WHITE)], T, t_fin=2.7, size=96)


def shop(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -420, 440, 420); fill_ink(ctx, (0.95, 0.90, 0.82), 5)
    for k in range(6):
        ctx.move_to(-240 + k * 80, -420); ctx.line_to(-200 + k * 80, -330); ctx.line_to(-160 + k * 80, -420); ctx.close_path()
        fill_ink(ctx, col if k % 2 == 0 else WHITE, 3)
    rrect(ctx, -180, -300, 230, 190, 12); fill_ink(ctx, (0.75, 0.88, 1.0), 4)
    case(ctx, -65, -205, 0.4)
    rrect(ctx, 70, -260, 110, 260, 10); fill_ink(ctx, WOOD, 4)
    ctx.restore()


# 3.40 "See, two companies are racing to sell the best tape measure."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1200, P, col=(0.62, 0.60, 0.62))
    shop(ctx, 280, 1200, 0.95, KID, "")
    shop(ctx, 800, 1200, 0.95, RIV, "")
    ctx.restore()
    label(ctx, "KID'S COMPANY", 280, 640, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=40)
    label(ctx, "RIVAL COMPANY", 800, 640, pop(lt, 0.35), rgb=RED, size=40)
    label(ctx, "BEST TAPE MEASURE", W / 2, 320, pop(lt, 5.50 - 3.40), rgb=YELLOW, size=54)


# 6.28 "His boss sees it wiggle. Kid, it's broken."
def e3(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    bench_room(ctx, T, P)
    case(ctx, 860, 1000, 0.8)
    wig = 14 * math.sin(T * 16) if T > 6.9 else 0
    tape(ctx, 470 + wig, 760, 930, 90)
    hook(ctx, 470 + wig, 930, 90, 1.0, side=-1)
    worker(ctx, 170, 780, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 7.12 else "normal", look=1)
    ctx.restore()
    label(ctx, "BOSS", 170, 580, pop(lt, 0.3), rgb=GOLD, size=42)
    if T > 7.12:
        thumb_circle(ctx, 470, 980, 120, 150)
        text(ctx, "WIGGLE", 470, 1180, 54, RED)
    bubble(ctx, "KID, IT'S BROKEN!", W / 2, 330, pop(lt, 7.56 - 6.28), size=52)


# 8.69 "But the kid keeps loosening."
def e4(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    bench_room(ctx, T, P)
    for k in range(3):
        case(ctx, 170 + k * 260, 1120, 0.45)
        w = 10 * math.sin(T * 16 + k)
        tape(ctx, 90 + k * 260 + w, 170 + k * 260, 1040, 44, ticks=False)
        hook(ctx, 90 + k * 260 + w, 1040, 44, 1.0, side=-1)
    ph = 1 - abs((T * 2.6) % 2 - 1)
    screwdriver(ctx, 610, 1030, 0.7, rot=0.4 + 0.3 * ph)
    worker(ctx, 900, 700, 0.95, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0, hat_kind="none")
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 10.24 "The other company makes a tight, perfect hook. Everybody loves it."
def e5(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bench_room(ctx, T, P)
    case(ctx, 780, 980, 0.9)
    tape(ctx, 230, 680, 900, 110)
    ctx.rectangle(230 - 35, 900 - 70, 35, 280); fill_ink(ctx, METAL, 4)      # gancho fijo
    for k in range(2):
        circle(ctx, 230 + 60 + k * 66, 900, 14); fill_ink(ctx, METAL, 3)
    worker(ctx, 960, 680, 0.55, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="feliz", hat_kind="none")
    if T > 12.35:
        for k in range(3):
            icon(ctx, "❤️", 280 + k * 260, 1300, 100, pop(lt, 12.4 - 10.24 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL COMPANY", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "TIGHT HOOK", W / 2, 440, pop(lt, 11.41 - 10.24), rgb=YELLOW, size=54)


def house(ctx, x, y, s, broken=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-300, -300); ctx.line_to(0, -560 + 30 * broken); ctx.line_to(300, -300 + 40 * broken); ctx.close_path(); fill_ink(ctx, (0.75, 0.30, 0.25), 6)
    rrect(ctx, -260, -300, 520, 400, 6); fill_ink(ctx, (0.95, 0.88, 0.70), 6)
    ctx.save(); ctx.translate(-120, 100); ctx.rotate(0.22 * broken)
    rrect(ctx, -60, -220, 120, 220, 6); fill_ink(ctx, WOOD, 5)
    ctx.restore()
    if broken > 0:
        ctx.rectangle(-60, -230, 18, 230); fill(ctx, RED, 0.5)
    ctx.save(); ctx.translate(120, -120); ctx.rotate(-0.12 * broken)
    rrect(ctx, -60, -60, 120, 120, 6); fill_ink(ctx, (0.75, 0.88, 1.0), 5)
    ctx.restore()
    ctx.restore()


# 13.47 "Then the builders start measuring. Board one, a tiny gap. Board ten, a door that won't close.
#        By Friday, a whole house where nothing fits."
def e6(ctx, lt, dur, T):
    P = pal(T)
    stage = 0 if T < 14.94 else (1 if T < 16.40 else (2 if T < 18.27 else 3))
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.62, 0.40))
    if stage <= 1:
        ctx.rectangle(200, 800, 40, 450); fill_ink(ctx, (0.6, 0.6, 0.65), 4)
        ctx.rectangle(840, 800, 40, 450); fill_ink(ctx, (0.6, 0.6, 0.65), 4)
        board(ctx, 240, 1000, 600 if stage == 0 else 560)
        if stage == 1:
            ctx.rectangle(800, 995, 40, 80); fill(ctx, RED, 0.6)
            label(ctx, "GAP", 820, 1120, pop(lt, 15.77 - 13.47), rgb=RED, size=46)
        worker(ctx, 120, 820, 0.7, T, col=RIV, k=2, hat=(0.95, 0.95, 0.95), mood="normal" if stage == 0 else "shock", hat_kind="none")
    elif stage == 2:
        house(ctx, W / 2, 1150, 1.2, broken=0.5)
        label(ctx, "WON'T CLOSE", W / 2 - 140, 1280, pop(lt, 17.91 - 13.47), rgb=RED, size=46)
    else:
        house(ctx, W / 2, 1150, 1.2, broken=1.0)
        if T > 20.06:
            label(ctx, "NOTHING FITS", W / 2, 1280, pop(lt, 20.06 - 13.47), rgb=RED, size=52)
    ctx.restore()
    step = ("START", "BOARD 1", "BOARD 10", "FRIDAY")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S TAPE", step, col=RED)


# 20.85 "His boss checks the kid's house. Every board fits perfectly."
def e7(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.55, 0.62, 0.40))
    house(ctx, 620, 1150, 1.1, broken=0.0)
    worker(ctx, 150, 820, 0.85, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none", mood="shock" if T > 22.7 else "normal", look=1)
    ctx.restore()
    label(ctx, "THE KID'S HOUSE", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    label(ctx, "EVERY BOARD FITS", 620, 1290, pop(lt, 23.21 - 20.85), rgb=OKG, size=52)
    check(ctx, 900, 520, 1.6, pop(lt, 23.57 - 20.85), ok=True)


def closeup(ctx, T, mode, lt0=0.0):
    """Primer plano: mode 'pull' (gancho por fuera del canto de una tabla) o 'push' (gancho contra una pared).
    En los dos casos el cero de verdad queda en x = 300 (línea verde)."""
    th = 60
    y = 860
    if mode == "pull":
        board(ctx, 300, y + 40, 700, 150)
        x_end = 300 - th          # el gancho queda por fuera: la cinta acaba th antes del canto
        hx = 300 - th
    else:
        ctx.rectangle(-200, 500, 500, 900); fill_ink(ctx, (0.80, 0.76, 0.70), 6)   # pared
        x_end = 300
        hx = 300
    tape(ctx, x_end + th, 1060, y, 70)
    ctx.rectangle(hx, y - 45, th, 210); fill_ink(ctx, METAL, 5)
    rrect(ctx, x_end + th, y - 35, th + 10, 70, 6); fill_ink(ctx, METAL, 4)
    for k in range(2):
        rrect(ctx, x_end + th + 70 + k * 80 - 26, y - 14, 52, 28, 14); fill(ctx, (0.25, 0.25, 0.3))
        circle(ctx, x_end + th + 70 + k * 80 + (14 if mode == "pull" else -14), y, 10); fill_ink(ctx, METAL, 2)


# 24.05 "You see, the hook has thickness. Pull it, and it slides out. Push it against a wall, and it slides in."  (azul)
def e8(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    if T < 25.84:
        ctx.rectangle(470, 700, 80, 380); fill_ink(ctx, METAL, 6)
        tape(ctx, 550, 1060, 760, 90)
        if T > 25.0:
            a = clamp((T - 25.0) / 0.3)
            arrow(ctx, 380, 1150, 470, 1150, a, rgb=YELLOW, w=10); arrow(ctx, 640, 1150, 550, 1150, a, rgb=YELLOW, w=10)
            label(ctx, "THICKNESS", 510, 1260, a, rgb=YELLOW, size=54)
        label(ctx, "THE HOOK", W / 2, 330, pop(lt, 0.2), rgb=YELLOW, size=58)
    elif T < 26.98:
        closeup(ctx, T, "pull")
        arrow(ctx, 700, 700, 1000, 700, clamp((T - 25.9) / 0.3), rgb=YELLOW, w=14)
        label(ctx, "PULL → SLIDES OUT", W / 2, 330, pop(lt, 25.84 - 24.05), rgb=YELLOW, size=52)
    else:
        closeup(ctx, T, "push")
        arrow(ctx, 1000, 700, 700, 700, clamp((T - 27.0) / 0.3), rgb=YELLOW, w=14)
        label(ctx, "PUSH → SLIDES IN", W / 2, 330, pop(lt, 26.98 - 24.05), rgb=YELLOW, size=52)


# 28.78 "It moves exactly its own thickness, so every measurement starts at zero."  (azul)
def e9(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.04), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    ctx.save(); ctx.translate(0, -260); ctx.scale(1.0, 1.0)
    ctx.save(); ctx.rectangle(0, 400, W, 560); ctx.clip(); closeup(ctx, T, "pull"); ctx.restore()
    ctx.restore()
    ctx.save(); ctx.translate(0, 300)
    ctx.save(); ctx.rectangle(0, 400, W, 560); ctx.clip(); closeup(ctx, T, "push"); ctx.restore()
    ctx.restore()
    if T > 31.0:
        a = clamp((T - 31.0) / 0.3)
        ctx.move_to(300, 420); ctx.line_to(300, 1380); ctx.set_dash([24, 14]); stroke(ctx, OKG, 10 * a + 0.01); ctx.set_dash([])
        label(ctx, "ZERO", 300, 1300 - 40, pop(lt, 32.07 - 28.78), rgb=OKG, size=60)
    label(ctx, "OUT = IN = ITS THICKNESS", W / 2, 330, pop(lt, 29.84 - 28.78), rgb=YELLOW, size=46)


# 32.55 "Like a ruler that fixes itself."  (azul)
def e10(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P, sun=False)
    ctx.restore()
    off = 50 * (1 - ease(clamp((T - 33.0) / 0.6)))
    ctx.save(); ctx.translate(W / 2 + off, 950); ctx.rotate(-0.12)
    rrect(ctx, -420, -70, 840, 140, 12); fill_ink(ctx, (0.95, 0.85, 0.55), 6)
    for i in range(21):
        L = 60 if i % 5 == 0 else 32
        ctx.move_to(-400 + i * 40, -70); ctx.line_to(-400 + i * 40, -70 + L); stroke(ctx, INKC, 4)
    ctx.restore()
    for k in range(5):
        a = T * 3 + k * 1.3
        icon(ctx, "✨", W / 2 + 380 * math.cos(a), 950 + 220 * math.sin(a), 80, 1.0)
    label(ctx, "SELF-FIXING RULER", W / 2, 330, pop(lt, 0.25), rgb=YELLOW, size=54)


# 34.17 "In other words, the hook wasn't broken. It was smart."
def e11(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    bench_room(ctx, T, P)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.18); ctx.paint()
    case(ctx, 820, 1000, 1.0)
    wig = 14 * math.sin(T * 16)
    tape(ctx, 260 + wig, 700, 900, 120)
    hook(ctx, 260 + wig, 900, 120, 1.0, side=-1)
    ctx.restore()
    if T < 36.2:
        stamp(ctx, "BROKEN?", W / 2, 330, (T - 35.34) / 0.25, col=RED, size=120)
    else:
        stamp(ctx, "SMART", W / 2, 330, (T - 36.69) / 0.25, col=OKG, size=140)


# 36.82 "That's why the hook on your tape measure wiggles."
def e12(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 950)
    bench_room(ctx, T, P)
    case(ctx, 760, 1000, 1.0)
    wig = 14 * math.sin(T * 16) if T > 38.2 else 0
    tape(ctx, 260 + wig, 640, 900, 110)
    hook(ctx, 260 + wig, 900, 110, 1.0, side=-1)
    ctx.restore()
    label(ctx, "YOUR TAPE MEASURE", W / 2, 300, pop(lt, 37.73 - 36.82), rgb=YELLOW, size=54)
    if T > 38.06:
        arrow(ctx, 560, 600, 300, 820, clamp((T - 38.06) / 0.25), rgb=YELLOW, w=14)


# 39.27 "Because, just like" -> bucle
def e13(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.04, 1.12, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.40, e2), (6.28, e3), (8.69, e4), (10.24, e5), (13.47, e6), (20.85, e7), (24.05, e8),
           (28.78, e9), (32.55, e10), (34.17, e11), (36.82, e12), (39.27, e13)]

SFX = [(0.3, "tick"), (0.85, "tick"), (1.7, "whoosh"), (1.85, "ding"), (2.05, "crack"), (3.35, "whoosh"), (5.50, "pop"),
       (7.12, "tick"), (7.56, "drum"), (8.9, "tick"), (9.4, "tick"), (10.2, "whoosh"), (11.41, "pop"), (12.4, "pop"),
       (13.45, "whoosh"), (14.94, "pop"), (16.40, "crack"), (18.27, "thud"), (20.06, "crack"), (20.8, "whoosh"),
       (23.21, "ding"), (24.0, "whoosh"), (25.0, "pop"), (25.84, "whoosh"), (26.98, "whoosh"), (28.75, "whoosh"),
       (31.0, "rise"), (32.07, "ding"), (32.5, "whoosh"), (33.0, "pop"), (34.15, "thud"), (36.69, "thud"),
       (36.8, "whoosh"), (38.06, "pop"), (39.25, "whoosh")]


def MINIATURA(ctx):
    T = 0.4
    P = pal(0.0)
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    bench_room(ctx, T, P, y=1450)
    case(ctx, 820, 1150, 1.2)
    tape(ctx, 200, 640, 1050, 150)
    hook(ctx, 200, 1050, 150, 1.0, side=-1)
    ctx.restore()
    thumb_vignette(ctx, 0.45)
    thumb_text(ctx, ["IS IT", ("BROKEN?", WHITE)], y=260, size=175)
    thumb_circle(ctx, 200, 1080, 150, 220)
