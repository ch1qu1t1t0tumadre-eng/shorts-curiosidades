"""Estilo «EGGHEAD» (28/11/2026, a petición del dueño tras ver los Shorts de Timeless Momentz con 200 K+ likes):
fondos 3D estilizados generados con IA (Seedream 4.5, 9:16, sin personas ni texto) + personajes 2D planos encima:
cabeza de huevo blanca enorme con contorno grueso, ojos pequeños, cejas expresivas, bigote opcional, gorra/casco,
cuerpo de chaqueta de color y piernas/brazos de palo. Personajes PROPIOS (no copiar los de otros canales).

Uso en escenas.py:
    from kit import *
    from estilo_v3 import *
    from egghead import *
    bg(ctx, "work/vNN/bg/b1_hd.jpg", zoom=1.1, cx=540, cy=960, blur=0)
    egg(ctx, x, y_pies, s, T, coat=(0.25,0.5,0.85), hat="helmet", mood="happy")
"""
import os
import math
import cairo
from PIL import Image, ImageFilter
from kit import *  # noqa
from estilo_v3 import mix  # noqa

_CACHE = {}
SKIN = (0.98, 0.96, 0.92)
LINE = (0.10, 0.08, 0.10)


def _surface(path, blur=0):
    key = (path, blur)
    if key not in _CACHE:
        im = Image.open(path).convert("RGB")
        if blur:
            im = im.resize((im.width // 4, im.height // 4)).filter(ImageFilter.GaussianBlur(blur)).resize(im.size)
        im = im.convert("RGBA")
        r, g, b, a = im.split()
        data = Image.merge("RGBA", (b, g, r, a)).tobytes()
        surf = cairo.ImageSurface.create_for_data(bytearray(data), cairo.FORMAT_ARGB32, im.width, im.height)
        _CACHE[key] = surf
    return _CACHE[key]


def bg(ctx, path, zoom=1.0, cx=540, cy=960, blur=0, dark=0.0, shake=0.0, T=0.0):
    """Pinta un fondo (imagen 9:16) llenando el lienzo 1080×1920, con zoom hacia el punto (cx, cy) del lienzo."""
    s = _surface(path, blur)
    k = W / s.get_width()
    ctx.save()
    dx = shake * math.sin(T * 47) * 6
    dy = shake * math.cos(T * 39) * 6
    ctx.translate(cx + dx, cy + dy); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)
    ctx.scale(k, k)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint()
    ctx.restore()
    if dark > 0:
        ctx.set_source_rgba(0.02, 0.02, 0.08, dark); ctx.paint()


def _hat(ctx, kind, col, hw):
    if kind == "helmet":      # casco de obra
        ctx.move_to(-hw * 1.02, -hw * 0.55)
        ctx.curve_to(-hw * 0.95, -hw * 1.55, hw * 0.95, -hw * 1.55, hw * 1.02, -hw * 0.55)
        ctx.close_path(); fill_keep(ctx, col); stroke(ctx, LINE, 6)
        rrect(ctx, -hw * 1.2, -hw * 0.62, hw * 2.4, hw * 0.18, 8); fill_keep(ctx, col); stroke(ctx, LINE, 6)
    elif kind == "cap":       # gorra de capitán / jefe con visera
        rrect(ctx, -hw * 0.95, -hw * 1.25, hw * 1.9, hw * 0.62, 16); fill_keep(ctx, col); stroke(ctx, LINE, 6)
        ctx.rectangle(-hw * 0.95, -hw * 0.78, hw * 1.9, hw * 0.12); fill(ctx, (0.95, 0.80, 0.25))
        ctx.move_to(-hw * 0.2, -hw * 0.66); ctx.curve_to(hw * 0.4, -hw * 0.62, hw * 1.15, -hw * 0.58, hw * 1.2, -hw * 0.5)
        ctx.line_to(-hw * 0.2, -hw * 0.5); ctx.close_path(); fill_keep(ctx, (0.12, 0.12, 0.14)); stroke(ctx, LINE, 5)
    elif kind == "shako":     # chacó militar (s. XIX): cilindro alto con visera y penacho
        ctx.move_to(-hw * 0.78, -hw * 0.55); ctx.line_to(-hw * 0.9, -hw * 1.75); ctx.line_to(hw * 0.9, -hw * 1.75)
        ctx.line_to(hw * 0.78, -hw * 0.55); ctx.close_path(); fill_keep(ctx, col); stroke(ctx, LINE, 6)
        ctx.rectangle(-hw * 0.86, -hw * 1.62, hw * 1.72, hw * 0.14); fill(ctx, (0.95, 0.80, 0.25))
        circle(ctx, 0, -hw * 1.05, hw * 0.16); fill_keep(ctx, (0.95, 0.80, 0.25)); stroke(ctx, LINE, 4)
        ctx.move_to(0, -hw * 1.75); ctx.line_to(0, -hw * 2.15); stroke(ctx, (0.95, 0.95, 0.95), hw * 0.16)
        ctx.move_to(-hw * 0.2, -hw * 0.66); ctx.curve_to(hw * 0.4, -hw * 0.62, hw * 1.05, -hw * 0.58, hw * 1.1, -hw * 0.48)
        ctx.line_to(-hw * 0.2, -hw * 0.5); ctx.close_path(); fill_keep(ctx, (0.12, 0.12, 0.14)); stroke(ctx, LINE, 5)
    elif kind == "bicorne":   # sombrero de general
        ctx.move_to(-hw * 1.35, -hw * 0.6); ctx.curve_to(-hw * 0.8, -hw * 1.9, hw * 0.8, -hw * 1.9, hw * 1.35, -hw * 0.6)
        ctx.curve_to(hw * 0.5, -hw * 0.85, -hw * 0.5, -hw * 0.85, -hw * 1.35, -hw * 0.6)
        ctx.close_path(); fill_keep(ctx, col); stroke(ctx, LINE, 6)
        ctx.move_to(-hw * 1.2, -hw * 0.75); ctx.curve_to(-hw * 0.5, -hw * 0.98, hw * 0.5, -hw * 0.98, hw * 1.2, -hw * 0.75)
        stroke(ctx, (0.95, 0.80, 0.25), 8)
        circle(ctx, hw * 0.35, -hw * 1.2, hw * 0.17); fill_keep(ctx, (0.85, 0.15, 0.15)); stroke(ctx, LINE, 4)
    elif kind == "beanie":    # gorro de marinero
        ctx.move_to(-hw * 0.95, -hw * 0.6); ctx.curve_to(-hw * 0.9, -hw * 1.5, hw * 0.9, -hw * 1.5, hw * 0.95, -hw * 0.6)
        ctx.close_path(); fill_keep(ctx, col); stroke(ctx, LINE, 6)
        rrect(ctx, -hw, -hw * 0.72, hw * 2, hw * 0.24, 10); fill_keep(ctx, mix(col, (0, 0, 0), 0.2)); stroke(ctx, LINE, 5)


def egg(ctx, x, y, s, T, coat=(0.25, 0.50, 0.85), hat="helmet", hatcol=(1.0, 0.80, 0.20), mood="normal",
        mustache=False, look=0.0, arm=0.0, arm2=0.0, k=0, tie=None, talk=False, scale_head=1.0, step=None,
        rifle=False, rot=0.0):
    """Personaje egghead. (x, y) = punto entre los pies. Altura total ≈ 560*s.
    mood: normal | happy | angry | shock | sad | smug. arm/arm2: 0 = colgando, 1 = arriba. look: -1..1 (mirada)."""
    bob = math.sin(T * 3 + k) * 4
    ctx.save(); ctx.translate(x, y + bob * 0.2); ctx.scale(s, s)
    if rot:
        ctx.translate(0, -280); ctx.rotate(rot); ctx.translate(0, 280)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.save(); ctx.scale(1, 0.22); circle(ctx, 0, 0, 95); fill(ctx, (0, 0, 0), 0.25); ctx.restore()   # sombra
    # piernas (step = fase de la zancada en radianes: piernas que andan; None = quietas)
    for sx in (-1, 1):
        if step is None:
            fx, fy = sx * 34, -10
        else:
            ph = step + (0 if sx < 0 else math.pi)
            fx, fy = sx * 26 + 46 * math.sin(ph), -10 - 34 * max(0.0, math.cos(ph))
        ctx.move_to(sx * 28, -150); ctx.line_to(fx, fy); stroke(ctx, LINE, 9)
        ctx.save(); ctx.translate(fx + sx * 6, fy + 6); ctx.scale(1.0, 0.55); circle(ctx, sx * 6, 0, 22); fill(ctx, LINE); ctx.restore()
    if rifle:
        ctx.move_to(-96, -150); ctx.line_to(-60, -470); stroke(ctx, (0.40, 0.25, 0.12), 13)
        ctx.move_to(-62, -455); ctx.line_to(-55, -520); stroke(ctx, (0.55, 0.57, 0.62), 6)
    # cuerpo (chaqueta)
    ctx.move_to(-70, -300 + bob); ctx.curve_to(-92, -230, -88, -170, -78, -140)
    ctx.line_to(78, -140); ctx.curve_to(88, -170, 92, -230, 70, -300 + bob); ctx.close_path()
    g = cairo.LinearGradient(-90, 0, 90, 0)
    g.add_color_stop_rgb(0, *[min(1, c * 1.12) for c in coat]); g.add_color_stop_rgb(1, *[c * 0.72 for c in coat])
    ctx.set_source(g); ctx.fill_preserve(); stroke(ctx, LINE, 7)
    ctx.move_to(0, -296 + bob); ctx.line_to(0, -146); stroke(ctx, mix(coat, (0, 0, 0), 0.35), 4)
    for by in (-260, -215, -170):
        circle(ctx, 14, by + bob * 0.5, 5); fill(ctx, (0.95, 0.85, 0.4))
    if tie:
        ctx.move_to(-10, -296 + bob); ctx.line_to(10, -296 + bob); ctx.line_to(14, -215); ctx.line_to(0, -195); ctx.line_to(-14, -215)
        ctx.close_path(); fill_keep(ctx, tie); stroke(ctx, LINE, 4)
    # brazos (arm/arm2: 0 = colgando, 0.5 = horizontal, 1 = arriba)
    for sx, a in ((-1, arm), (1, arm2)):
        th = math.radians(-65 + 150 * a)
        x0, y0 = sx * 72, -275 + bob
        L = 125
        xh, yh = x0 + sx * math.cos(th) * L, y0 - math.sin(th) * L
        xm, ym = x0 + sx * math.cos(th) * L * 0.5 + sx * 10, y0 - math.sin(th) * L * 0.5 + 12
        ctx.move_to(x0, y0); ctx.curve_to(xm, ym, xm, ym, xh, yh); stroke(ctx, LINE, 9)
        circle(ctx, xh, yh, 14); fill_keep(ctx, SKIN); stroke(ctx, LINE, 5)
    # cabeza de huevo
    ctx.save(); ctx.translate(look * 6, -300 + bob); ctx.scale(scale_head, scale_head)
    hw = 135
    ctx.save(); ctx.translate(0, -hw * 0.82); ctx.scale(1.0, 0.86)
    ctx.move_to(0, -hw * 1.15)
    ctx.curve_to(hw * 1.12, -hw * 1.15, hw * 1.15, hw * 0.95, 0, hw * 0.95)
    ctx.curve_to(-hw * 1.15, hw * 0.95, -hw * 1.12, -hw * 1.15, 0, -hw * 1.15)
    ctx.restore()
    ctx.close_path(); fill_keep(ctx, SKIN); stroke(ctx, LINE, 8)
    # sombra suave de un lado (volumen)
    ctx.save(); ctx.translate(0, -hw * 0.82); ctx.scale(1.0, 0.86)
    ctx.move_to(hw * 0.35, -hw * 1.05)
    ctx.curve_to(hw * 1.12, -hw * 0.9, hw * 1.1, hw * 0.8, hw * 0.1, hw * 0.93)
    ctx.curve_to(hw * 0.85, hw * 0.5, hw * 0.9, -hw * 0.6, hw * 0.35, -hw * 1.05); ctx.close_path()
    fill(ctx, (0.75, 0.74, 0.78), 0.45); ctx.restore()
    cy = -hw * 0.80
    blink = 0.12 if (T * 0.9 + k * 0.37) % 3.2 < 0.12 else 1.0
    ex = look * 14
    # cejas
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 40 + ex, cy - 42)
        tilt = {"angry": -0.45 * sx, "sad": 0.40 * sx, "shock": -0.1 * sx, "smug": 0.2 * sx}.get(mood, 0.0)
        if mood == "smug" and sx < 0:
            tilt = -0.25
        ctx.rotate(tilt); ctx.move_to(-22, 0); ctx.line_to(22, 0); stroke(ctx, LINE, 9)
        ctx.restore()
    # ojos
    for sx in (-1, 1):
        r = 13 if mood != "shock" else 17
        ctx.save(); ctx.translate(sx * 38 + ex, cy - 8); ctx.scale(1, blink)
        if mood == "shock":
            circle(ctx, 0, 0, r + 9); fill_keep(ctx, WHITE); stroke(ctx, LINE, 4)
        circle(ctx, 0, 0, r); fill(ctx, LINE)
        circle(ctx, -4, -4, 4); fill(ctx, WHITE)
        ctx.restore()
    # nariz
    ctx.move_to(ex - 4, cy + 4); ctx.curve_to(ex + 14, cy + 22, ex + 10, cy + 34, ex - 6, cy + 32); stroke(ctx, LINE, 5)
    # bigote
    if mustache:
        for sx in (-1, 1):
            ctx.save(); ctx.translate(ex + sx * 26, cy + 48); ctx.scale(sx, 1)
            ctx.move_to(-26, 0); ctx.curve_to(-20, -18, 10, -16, 28, 6); ctx.curve_to(8, 2, -10, 10, -26, 0)
            ctx.close_path(); fill_keep(ctx, (0.25, 0.16, 0.10)); stroke(ctx, LINE, 3)
            ctx.restore()
    # boca
    my = cy + (74 if mustache else 60)
    o = 0.5 + 0.5 * math.sin(T * 18) if talk else 0.0
    if mood in ("happy", "smug"):
        ctx.move_to(ex - 26, my - 6); ctx.curve_to(ex - 10, my + 14, ex + 14, my + 14, ex + 28, my - 8); stroke(ctx, LINE, 6)
    elif mood == "shock":
        ctx.save(); ctx.translate(ex, my + 4); ctx.scale(1, 1.3); circle(ctx, 0, 0, 16); fill(ctx, LINE); ctx.restore()
    elif mood == "sad":
        ctx.move_to(ex - 22, my + 6); ctx.curve_to(ex - 8, my - 10, ex + 8, my - 10, ex + 22, my + 6); stroke(ctx, LINE, 6)
    elif mood == "angry":
        rrect(ctx, ex - 26, my - 6, 52, 14 + 18 * o, 6); fill(ctx, LINE)
    else:
        ctx.move_to(ex - 16, my); ctx.line_to(ex + 16, my + 2 * o); stroke(ctx, LINE, 6)
    if hat:
        ctx.save(); ctx.translate(0, -hw * 1.06); _hat(ctx, hat, hatcol, hw * 0.92); ctx.restore()
    ctx.restore()
    ctx.restore()


def gauge(ctx, x, y, s, level, label="FUEL", a=1.0):
    """Indicador de combustible (level 0..1)."""
    if a <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * a, s * a)
    circle(ctx, 0, 0, 150); fill_keep(ctx, (0.12, 0.12, 0.16)); stroke(ctx, WHITE, 8)
    for i in range(5):
        an = math.pi * (1.1 - 0.2 * i * 1.0)
        ctx.move_to(118 * math.cos(an), -118 * math.sin(an)); ctx.line_to(96 * math.cos(an), -96 * math.sin(an))
        stroke(ctx, WHITE, 6)
    text(ctx, "E", -95, 30, 40, RED, shadow=False)
    text(ctx, "F", 95, 30, 40, (0.30, 0.85, 0.40), shadow=False)
    an = math.pi * (1.1 - 0.8 * clamp(level) * 1.0) - 0.0
    an = math.pi - (math.pi * 0.9) * clamp(level) - math.pi * 0.05
    ctx.move_to(0, 0); ctx.line_to(105 * math.cos(an), -105 * math.sin(an)); stroke(ctx, RED if level < 0.25 else (1.0, 0.85, 0.2), 10)
    circle(ctx, 0, 0, 14); fill(ctx, WHITE)
    text(ctx, label, 0, 80, 34, WHITE, shadow=False)
    ctx.restore()
