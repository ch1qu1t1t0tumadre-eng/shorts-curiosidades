"""v79 (EN) formato «historia»: por qué algunos badenes tienen huecos (speed cushions).
Los huecos están colocados al ancho de las ruedas de los camiones de bomberos y autobuses, que pasan casi sin frenar;
un coche es más estrecho y al menos una rueda pisa el badén. Se usan en rutas de emergencia.
Fuentes: WHYY «Streetsplainer: Why does that speed hump have gaps?», NACTO «Speed Cushion»."""
from kit import *  # noqa
from estilo_v3 import *  # noqa

FLASH = False
WHOOSH = False
MUSICA_GAIN = 0.42
FX_GAIN = 0.30
Y_SUBTITULO = 1430
TAM_SUBTITULO = 135
set_azul(25.03, 36.22)   # "You see" -> "...the right key."

KID = (0.25, 0.50, 0.85)
RIV = (0.88, 0.25, 0.25)
OKG = (0.30, 0.78, 0.40)
BOSS = (0.55, 0.42, 0.30)
ASPH = (0.34, 0.34, 0.38)
BUMPC = (0.98, 0.80, 0.15)
TRUCK = (0.85, 0.15, 0.15)
PAD = 150        # medio ancho del cojín
TRUCK_W = 235    # medio ancho entre ruedas del camión
CAR_W = 120      # medio ancho entre ruedas del coche


def road_top(ctx, T, cx=W / 2, scroll=0.0):
    ctx.rectangle(-300, -300, W + 600, H + 600); fill(ctx, (0.45, 0.70, 0.40))
    ctx.rectangle(cx - 420, -300, 840, H + 600); fill(ctx, (0.80, 0.78, 0.76))
    ctx.rectangle(cx - 380, -300, 760, H + 600); fill(ctx, ASPH)
    off = (scroll * 400) % 240
    for k in range(-2, 12):
        ctx.rectangle(cx - 8, k * 240 + off - 300, 16, 120); fill(ctx, WHITE, 0.0)


def cushion(ctx, x, y, s, gaps=True, cut=1.0):
    """Badén visto desde arriba. gaps=True: cojín central con huecos a los lados (cut 0..1 = huecos abiertos)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    def stripes(x0, w):
        ctx.save(); ctx.rectangle(x0, -70, w, 140); ctx.clip()
        for k in range(-4, int(w / 60) + 6):
            ctx.move_to(x0 + k * 60, -70); ctx.line_to(x0 + k * 60 + 30, -70); ctx.line_to(x0 + k * 60 - 10, 70); ctx.line_to(x0 + k * 60 - 40, 70); ctx.close_path(); fill(ctx, INKC, 0.8)
        ctx.restore()
    soft_shadow(ctx, 0, 85, 380, 14, 0.3)
    if not gaps:
        rrect(ctx, -380, -70, 760, 140, 40); fill_ink(ctx, BUMPC, 5); stripes(-380, 760)
    else:
        gw = 90 * cut
        for (x0, w) in ((-380, 380 - PAD - gw), (-PAD, 2 * PAD), (PAD + gw, 380 - PAD - gw)):
            if w > 4:
                rrect(ctx, x0, -70, w, 140, 30); fill_ink(ctx, BUMPC, 5); stripes(x0, w)
    ctx.restore()


def truck_top(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sx in (-1, 1):
        for sy in (-170, 150):
            rrect(ctx, sx * TRUCK_W - 28, sy - 50, 56, 100, 14); fill(ctx, (0.10, 0.10, 0.12))
    rrect(ctx, -205, -330, 410, 640, 40); fill_ink(ctx, TRUCK, 5)
    rrect(ctx, -170, -300, 340, 150, 26); fill(ctx, (0.75, 0.88, 1.0))
    for k in range(6):
        ctx.rectangle(-40, -120 + k * 70, 80, 14); fill(ctx, (0.85, 0.85, 0.90))
    ctx.move_to(-40, -130); ctx.line_to(-40, 290); ctx.move_to(40, -130); ctx.line_to(40, 290); stroke(ctx, (0.85, 0.85, 0.90), 10)
    ctx.restore()


def car_top(ctx, x, y, s, col=(0.30, 0.55, 0.90), rot=0.0, shake=0.0):
    ctx.save(); ctx.translate(x + shake, y); ctx.rotate(rot); ctx.scale(s, s)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rrect(ctx, sx * CAR_W / s * s - 20, sy * 110 - 35, 40, 70, 10); fill(ctx, (0.10, 0.10, 0.12))
    rrect(ctx, -95, -170, 190, 340, 50); fill_ink(ctx, col, 5)
    rrect(ctx, -72, -110, 144, 90, 20); fill(ctx, (0.75, 0.88, 1.0))
    rrect(ctx, -72, 50, 144, 70, 20); fill(ctx, (0.75, 0.88, 1.0))
    ctx.restore()


def bus_top(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        for sy in (-250, 250):
            rrect(ctx, sx * TRUCK_W - 28, sy - 50, 56, 100, 14); fill(ctx, (0.10, 0.10, 0.12))
    rrect(ctx, -205, -420, 410, 840, 40); fill_ink(ctx, (0.98, 0.75, 0.15), 5)
    for k in range(6):
        rrect(ctx, -170, -360 + k * 125, 340, 80, 14); fill(ctx, (0.75, 0.88, 1.0))
    ctx.restore()


def truck_side(ctx, x, y, s, T, bounce=0.0, siren=True):
    ctx.save(); ctx.translate(x, y - 40 * bounce); ctx.rotate(-0.10 * bounce); ctx.scale(s, s)
    rrect(ctx, -360, -260, 560, 250, 20); fill_ink(ctx, TRUCK, 5)
    rrect(ctx, 200, -230, 170, 220, 26); fill_ink(ctx, TRUCK, 5)
    rrect(ctx, 230, -200, 110, 80, 14); fill(ctx, (0.75, 0.88, 1.0))
    ctx.rectangle(-340, -300, 480, 26); fill_ink(ctx, (0.85, 0.85, 0.90), 3)
    for k in range(8):
        ctx.rectangle(-320 + k * 60, -300, 10, 26); fill(ctx, (0.6, 0.6, 0.65))
    if siren:
        on = int(T * 6) % 2
        rrect(ctx, 250, -270, 70, 34, 10); fill_ink(ctx, (1.0, 0.25, 0.20) if on else (0.25, 0.40, 1.0), 3)
    for wx in (-250, -80, 280):
        circle(ctx, wx, 0, 60); fill_ink(ctx, (0.12, 0.12, 0.15), 4); circle(ctx, wx, 0, 24); fill(ctx, (0.6, 0.6, 0.65))
    ctx.restore()


def bump_side(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-160, 0); ctx.curve_to(-80, -70, 80, -70, 160, 0); ctx.close_path(); fill_ink(ctx, BUMPC, 5)
    ctx.restore()


def pickaxe(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -12, 0, 24, 260, 10); fill_ink(ctx, WOOD, 4)
    ctx.move_to(-130, 10); ctx.curve_to(-60, -30, 60, -30, 130, 10); ctx.line_to(120, 30); ctx.curve_to(60, -5, -60, -5, -120, 30); ctx.close_path()
    fill_ink(ctx, (0.70, 0.72, 0.78), 4)
    ctx.restore()


def building(ctx, x, y, s, col, name):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-220, -560, 440, 560); fill_ink(ctx, (0.90, 0.88, 0.84), 5)
    for c in range(3):
        rrect(ctx, -180 + c * 125, -460, 95, 90, 8); fill_ink(ctx, (0.75, 0.88, 1.0), 3)
    rrect(ctx, -110, -200, 220, 200, 8); fill_ink(ctx, (0.55, 0.55, 0.60), 4)
    rrect(ctx, -205, -660, 410, 80, 16); fill_ink(ctx, col, 4)
    text(ctx, name, 0, -620, 40, WHITE, shadow=False)
    ctx.restore()


def hero(ctx, lt, T, dur, z0, z1, tt=None):
    """El chico abre a picotazos un hueco en un badén gigante (vista desde arriba, acción en el fotograma 0)."""
    T = T if tt is None else tt
    ctx.save(); camera(ctx, keyframes(lt, [(0, z0), (dur, z1)]), W / 2, 1000)
    road_top(ctx, T)
    cushion(ctx, W / 2, 1050, 1.05, gaps=True)
    ph = math.sin(T * 7)
    gx = W / 2 + 1.05 * (PAD + 45)
    pickaxe(ctx, gx + 70, 860 + 40 * ph, 1.2, rot=-0.6 + 0.35 * ph)
    for j in range(5):   # trozos que saltan
        q = (T * 2.4 + j / 5) % 1.0
        rrect(ctx, gx - 30 + 25 * j - 60 * q, 1000 - 220 * q + 300 * q * q, 22, 16, 4); fill(ctx, BUMPC, 1 - q)
    worker(ctx, gx + 210, 640, 0.85, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=0.5 + 0.4 * ph)
    ctx.restore()


# 0.03 "This guy cut gaps into every speed bump on purpose."
def e1(ctx, lt, dur, T):
    if T < 1.65:
        hero(ctx, lt, T, dur, 1.10, 1.03)
    else:   # corte: con huecos el camión pasa ✓ / badén entero, el camión salta ✗
        ctx.save(); camera(ctx, keyframes(lt - 1.65, [(0, 1.05), (dur - 1.65, 1.0)]), W / 2, 950)
        P = pal(T); sky(ctx, T, P)
        ctx.rectangle(-300, 780, W + 600, 80); fill(ctx, ASPH)
        ctx.rectangle(-300, 1280, W + 600, 80); fill(ctx, ASPH)
        x1 = -200 + 900 * clamp((T - 1.7) / 1.2)
        truck_side(ctx, x1, 780, 0.55, T)
        bump_side(ctx, 620, 1280, 0.7)
        hit = clamp((T - 2.0) / 0.4) * (1 - clamp((T - 2.6) / 0.4))
        truck_side(ctx, 420, 1280, 0.55, T, bounce=hit)
        ctx.restore()
        check(ctx, 900, 560, 1.3, pop(lt, 1.80), ok=True)
        check(ctx, 900, 1060, 1.3, pop(lt, 2.00), ok=False)
    gancho(ctx, ["WHY DO SPEED BUMPS", ("HAVE GAPS?", WHITE)], T, t_fin=2.8, size=80)


# 3.12 "See, two crews are racing."
def e2(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.1), (dur, 1.0)]), W / 2, 950)
    sky(ctx, T, P); ground(ctx, 1250, P, col=(0.62, 0.60, 0.62))
    building(ctx, 280, 1250, 0.9, KID, "KID'S CREW")
    building(ctx, 800, 1250, 0.9, RIV, "RIVAL CREW")
    ctx.restore()
    label(ctx, "SAFEST STREET", W / 2, 300, pop(lt, 3.70 - 3.12), rgb=YELLOW, size=56)


# 4.61 "His boss sees the gaps. Kid, now drivers will cheat."
def e3(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.1)]), W / 2, 950)
    road_top(ctx, T)
    cushion(ctx, W / 2, 1050, 1.0, gaps=True)
    worker(ctx, 230, 640, 1.0, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 5.46 else "normal", look=1)
    if T > 5.46:
        thumb_circle(ctx, W / 2 + PAD + 45, 1050, 80, 110)
        thumb_circle(ctx, W / 2 - PAD - 45, 1050, 80, 110)
    ctx.restore()
    label(ctx, "BOSS", 230, 440, pop(lt, 0.3), rgb=GOLD, size=42)
    bubble(ctx, "KID, NOW DRIVERS WILL CHEAT!", W / 2, 330, pop(lt, 5.97 - 4.61), size=44)


# 7.79 "But the kid keeps cutting."
def e4(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.15), (dur, 1.05)]), W / 2, 950)
    road_top(ctx, T)
    for k in range(3):
        cushion(ctx, W / 2, 620 + k * 300, 0.85, gaps=True, cut=clamp((T - 8.06 - 0.35 * k) / 0.3))
    worker(ctx, 960, 760, 0.6, T, col=KID, k=1, mood="feliz", hat=YELLOW, arm=1.0)
    ctx.restore()
    label(ctx, "THE KID", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)


# 9.14 "The other crew builds solid speed bumps. Everybody loves them."
def e5(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    road_top(ctx, T)
    for k in range(3):
        cushion(ctx, W / 2, 620 + k * 300, 0.85, gaps=False)
    worker(ctx, 960, 760, 0.55, T, col=RIV, k=2, mood="feliz", hat=(0.95, 0.95, 0.95))
    if T > 11.19:
        for k in range(3):
            icon(ctx, "❤️", 200 + k * 330, 1300, 100, pop(lt, 11.19 - 9.14 + 0.15 * k))
    ctx.restore()
    label(ctx, "RIVAL CREW", W / 2, 300, pop(lt, 0.2), rgb=RED, size=46)
    label(ctx, "SOLID BUMPS", W / 2, 420, pop(lt, 10.27 - 9.14), rgb=YELLOW, size=52)


# 12.32 "Then the sirens start."
def e6(ctx, lt, dur, T):
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-300, 1150, W + 600, 900); fill(ctx, ASPH)
    truck_side(ctx, 520, 1150, 0.9, T)
    for k in range(3):
        a = pop(lt, 12.90 - 12.32 + 0.15 * k)
        ctx.new_path(); ctx.arc(780, 820, 60 + 50 * k, -0.8, 0.2); stroke(ctx, RED, 10, a)
    ctx.restore()
    label(ctx, "SIRENS", W / 2, 330, pop(lt, 12.90 - 12.32), rgb=RED, size=66)


# 13.67 "Call one, the fire truck slows to a crawl. Call ten, the crew bounces into the ceiling.
#        By call fifty, a family is still waiting for help, five bumps away."
def e7(ctx, lt, dur, T):
    stage = 0 if T < 15.99 else (1 if T < 18.30 else 2)
    P = pal(T)
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    sky(ctx, T, P)
    ctx.rectangle(-300, 1150, W + 600, 900); fill(ctx, ASPH)
    if stage == 0:
        bump_side(ctx, 700, 1150, 0.9)
        truck_side(ctx, 260 + 120 * clamp((T - 13.67) / 2.3), 1150, 0.8, T)
        digital_clock(ctx, "3 MPH", W / 2, 640, 0.9, pop(lt, 15.29 - 13.67))
    elif stage == 1:
        bump_side(ctx, 520, 1150, 0.9)
        b = abs(math.sin((T - 15.99) * 4))
        truck_side(ctx, 480, 1150, 0.8, T, bounce=b)
        if T > 17.5:
            stamp(ctx, "BONK!", 640, 620, (T - 17.5) / 0.2, col=RED, size=90)
    else:
        house2(ctx, 760, 1150, 1.6, col=(0.95, 0.82, 0.50))
        worker(ctx, 600, 860, 0.7, T, col=(0.80, 0.55, 0.85), k=4, mood="triste", hat_kind="none", arm=1.0)
        worker(ctx, 900, 880, 0.55, T, col=(0.45, 0.70, 0.45), k=5, mood="triste", hat_kind="none", arm=1.0)
        for k in range(5):
            bump_side(ctx, -40 + k * 110, 1150, 0.35)
        truck_side(ctx, -40, 1150, 0.4, T)
    ctx.restore()
    step = ("CALL 1", "CALL 10", "CALL 50")[stage]
    cal(ctx, W / 2, 330, 0.7, "RIVAL'S STREET", step, col=RED)
    if stage == 0 and T > 15.55:
        label(ctx, "CRAWL", W / 2, 1290, pop(lt, 15.55 - 13.67), rgb=RED, size=58)
    if stage == 2 and T > 20.48:
        label(ctx, "WAITING FOR HELP", W / 2, 560, pop(lt, 20.48 - 13.67), rgb=RED, size=50)
    if stage == 2 and T > 21.37:
        label(ctx, "5 BUMPS AWAY", W / 2, 1290, pop(lt, 21.37 - 13.67), rgb=RED, size=56)


# 22.01 "His boss checks the kid's street. Fire trucks fly right through."
def e8(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    road_top(ctx, T)
    for k in range(3):
        cushion(ctx, W / 2, 500 + k * 380, 0.85, gaps=True)
    ty = 2100 - 2200 * clamp((T - 23.6) / 1.4)
    truck_top(ctx, W / 2, ty, 0.85)
    for k in range(5):
        ctx.move_to(W / 2 - 150 + k * 75, ty + 330); ctx.line_to(W / 2 - 150 + k * 75, ty + 520); stroke(ctx, WHITE, 6, 0.6)
    worker(ctx, 980, 760, 0.55, T, col=BOSS, k=3, boss=True, tie=RED, hat_kind="none",
           mood="shock" if T > 24.26 else "normal", look=-1)
    ctx.restore()
    label(ctx, "THE KID'S STREET", W / 2, 300, pop(lt, 0.2), rgb=(0.35, 0.60, 1.0), size=46)
    if T > 24.26:
        label(ctx, "FLY RIGHT THROUGH", W / 2, 1300, pop(lt, 24.26 - 22.01), rgb=OKG, size=52)


# 25.03 "You see, those gaps are exactly as wide as a fire truck's wheels."  (azul)
def e9(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.rectangle(W / 2 - 380, -300, 760, H + 600); fill(ctx, ASPH)
    cushion(ctx, W / 2, 1050, 1.0, gaps=True)
    ty = 1050 - 150 - 330 * (1 - ease(clamp((T - 25.5) / 1.2)))
    truck_top(ctx, W / 2, ty - 180, 1.0)
    for sx in (-1, 1):
        ctx.rectangle(W / 2 + sx * TRUCK_W - 30, 990, 60, 120); stroke(ctx, OKG, 8, pop(lt, 26.96 - 25.03))
    ctx.restore()
    label(ctx, "GAP = WHEEL", W / 2, 300, pop(lt, 26.71 - 25.03), rgb=OKG, size=58)
    if T > 27.37:
        label(ctx, "FIRE TRUCK WHEELS", W / 2, 1290, pop(lt, 27.37 - 25.03), rgb=YELLOW, size=50)


# 28.37 "Big trucks and buses roll through, barely slowing."
def e10(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.06)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.rectangle(W / 2 - 380, -300, 760, H + 600); fill(ctx, ASPH)
    cushion(ctx, W / 2, 900, 1.0, gaps=True)
    by = 2200 - 2500 * clamp((T - 28.6) / 2.0)
    bus_top(ctx, W / 2, by, 0.9)
    ctx.restore()
    label(ctx, "BUSES TOO", W / 2, 300, pop(lt, 29.00 - 28.37), rgb=YELLOW, size=58)
    label(ctx, "BARELY SLOWING", W / 2, 1290, pop(lt, 30.09 - 28.37), rgb=OKG, size=54)


# 30.73 "But a car is too narrow, so at least one wheel hits the bump."
def e11(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.08)]), W / 2, 950)
    bg_dark(ctx, T)
    ctx.rectangle(W / 2 - 380, -300, 760, H + 600); fill(ctx, ASPH)
    cushion(ctx, W / 2, 1000, 1.0, gaps=True)
    cy = 1500 - 500 * ease(clamp((T - 30.9) / 2.2))
    sh = 10 * math.sin(T * 50) if T > 33.2 else 0
    car_top(ctx, W / 2 + 40, cy, 1.0, shake=sh)
    ctx.restore()
    label(ctx, "TOO NARROW", W / 2, 300, pop(lt, 31.74 - 30.73), rgb=RED, size=58)
    if T > 33.38:
        stamp(ctx, "BUMP!", W / 2, 1290, (T - 33.38) / 0.2, col=RED, size=100)


# 33.99 "Like a door that only opens for the right key."
def e12(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.08), (dur, 1.0)]), W / 2, 950)
    bg_dark(ctx, T)
    icon(ctx, "🚪", 640, 900, 420, 1.0)
    kx = 200 + 300 * ease(clamp((T - 34.4) / 0.8))
    icon(ctx, "🔑", kx, 940, 200, 1.0)
    ctx.restore()
    label(ctx, "ONLY THE RIGHT KEY", W / 2, 330, pop(lt, 35.42 - 33.99), rgb=YELLOW, size=52)


# 36.22 "In other words, the gaps weren't a mistake. They were a fast lane."
def e13(ctx, lt, dur, T):
    ctx.save(); camera(ctx, punch(lt, big=1.35, end=1.06, dur=dur), W / 2, 950)
    road_top(ctx, T)
    ctx.set_source_rgba(0.55, 0.05, 0.12, 0.12); ctx.paint()
    cushion(ctx, W / 2, 1000, 1.05, gaps=True)
    if T > 38.76:
        for sx in (-1, 1):
            arrow(ctx, W / 2 + sx * (PAD + 45), 1300, W / 2 + sx * (PAD + 45), 760, pop(lt, 38.76 - 36.22), rgb=OKG, w=16)
    ctx.restore()
    if T < 38.32:
        stamp(ctx, "A MISTAKE?", W / 2, 330, (T - 37.48) / 0.25, col=RED, size=105)
    else:
        stamp(ctx, "A FAST LANE", W / 2, 330, (T - 38.76) / 0.25, col=OKG, size=105)


# 39.46 "That's why speed bumps have gaps."
def e14(ctx, lt, dur, T):
    ctx.save(); camera(ctx, keyframes(lt, [(0, 1.0), (dur, 1.12)]), W / 2, 1000)
    road_top(ctx, T)
    house2(ctx, 80, 900, 0.8, col=(0.92, 0.62, 0.48))
    house2(ctx, 1000, 900, 0.8, col=(0.62, 0.72, 0.90))
    cushion(ctx, W / 2, 1000, 1.0, gaps=True)
    if T > 40.63:
        thumb_circle(ctx, W / 2 + PAD + 45, 1000, 80, 110)
        thumb_circle(ctx, W / 2 - PAD - 45, 1000, 80, 110)
    ctx.restore()
    label(ctx, "YOUR STREET", W / 2, 300, pop(lt, 39.97 - 39.46), rgb=YELLOW, size=58)


# 41.51 "Because, just like" -> bucle
def e15(ctx, lt, dur, T):
    hero(ctx, lt, T, dur, 1.03, 1.10, tt=lt - dur)


ESCENAS = [(0.0, e1), (3.12, e2), (4.61, e3), (7.79, e4), (9.14, e5), (12.32, e6), (13.67, e7), (22.01, e8),
           (25.03, e9), (28.37, e10), (30.73, e11), (33.99, e12), (36.22, e13), (39.46, e14), (41.51, e15)]

SFX = [(0.3, "crack"), (1.2, "crack"), (1.65, "whoosh"), (1.80, "ding"), (2.10, "thud"), (3.05, "whoosh"),
       (3.70, "pop"), (4.55, "whoosh"), (5.46, "tick"), (5.97, "drum"), (7.75, "whoosh"), (8.06, "crack"),
       (8.41, "crack"), (8.76, "crack"), (9.1, "whoosh"), (10.27, "pop"), (11.19, "pop"), (12.3, "whoosh"),
       (12.90, "bell"), (13.6, "whoosh"), (15.29, "tick"), (15.99, "thud"), (16.8, "thud"), (17.5, "thud"),
       (18.30, "tick"), (20.48, "drum"), (21.95, "whoosh"), (23.6, "rise"), (24.26, "ding"), (25.0, "whoosh"),
       (26.96, "pop"), (28.3, "whoosh"), (30.09, "ding"), (30.7, "whoosh"), (33.38, "thud"), (33.95, "whoosh"),
       (35.2, "pop"), (37.48, "thud"), (38.76, "thud"), (39.4, "whoosh"), (40.63, "pop"), (41.45, "whoosh")]


def MINIATURA(ctx):
    ctx.save(); camera(ctx, 1.0, W / 2, 1000)
    road_top(ctx, 0.0)
    cushion(ctx, W / 2, 1100, 1.15, gaps=True)
    thumb_circle(ctx, W / 2 + 1.15 * (PAD + 45), 1100, 95, 130)
    thumb_circle(ctx, W / 2 - 1.15 * (PAD + 45), 1100, 95, 130)
    ctx.restore()
    thumb_vignette(ctx, 0.40)
    thumb_text(ctx, ["WHY THE", ("GAPS?", WHITE)], y=260, size=180)
