"""Escenas «egghead» declarativas (29/11/2026). En vez de escribir una función por escena, cada vídeo describe sus
escenas como diccionarios y `construir(SPEC, B)` devuelve la lista ESCENAS para anim.py.

Escena (todas las claves opcionales salvo t y bg):
  t        segundo de inicio (tiempo de words.json acelerado)
  bg       nº de fondo (B[n]) ;  z=(z0, z1) zoom al principio/fin ;  c=(cx, cy) punto fijo del zoom (coordenadas lógicas)
  blur, dark, shake
  chars    [dict(who="kid"|"boss"|"rival", x, y, s, kw={...}, at=[(t, {...cambios})])]
  labels   [(t, "TEXTO", x, y, color, size)]        (pill)
  stamps   [(t, "TEXTO", x, y, color, size)]        (sello que golpea)
  bubble   (t, "TEXTO", size)                        bocadillo arriba
  icons    [(t, "emoji", x, y, size)]
  rings    [(t, x, y, r)]  círculo rojo en coordenadas del FONDO (sigue al zoom)
  check    (t, x, y, ok)
  gancho   (["LINEA 1", ("LINEA 2", WHITE)], t_fin, size)
  extra    función(ctx, lt, dur, T) que se dibuja al final
"""
import math
from kit import *  # noqa
from estilo_v3 import *  # noqa
from egghead import *  # noqa

KID = (0.22, 0.48, 0.88)
RIVC = (0.85, 0.22, 0.22)
BOSSC = (0.45, 0.32, 0.22)
NAVY = (0.15, 0.20, 0.35)
GREEN = (0.30, 0.88, 0.45)
CYAN = (0.35, 0.85, 1.0)
OKG = (0.30, 0.78, 0.40)


def kid(ctx, x, y, s, T, hat="helmet", **kw):
    kw.setdefault("mood", "happy")
    egg(ctx, x, y, s, T, coat=KID, hat=hat, hatcol=(1.0, 0.80, 0.20), k=1, **kw)


def boss(ctx, x, y, s, T, **kw):
    egg(ctx, x, y, s, T, coat=BOSSC, hat="cap", hatcol=NAVY, mustache=True, tie=(0.80, 0.10, 0.10), k=3, **kw)


def rival(ctx, x, y, s, T, **kw):
    kw.setdefault("mood", "smug")
    egg(ctx, x, y, s, T, coat=RIVC, hat="beanie", hatcol=(0.95, 0.95, 0.97), k=5, **kw)


WHO = {"kid": kid, "boss": boss, "rival": rival}


def mp(x, y, zoom, cx, cy):
    return cx + zoom * (x - cx), cy + zoom * (y - cy)


def ring(ctx, x, y, r, a, w=12, col=(1, 0.2, 0.2)):
    if a <= 0.01:
        return
    ctx.new_path(); ctx.set_line_width(w); ctx.set_source_rgba(*col, a)
    ctx.arc(x, y, max(1, r * (0.6 + 0.4 * a)), 0, math.tau); ctx.stroke()


def arrow(ctx, x0, y0, x1, y1, col, w=16, a=1.0):
    if a <= 0.01:
        return
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1); stroke(ctx, col, w, a)
    ang = math.atan2(y1 - y0, x1 - x0); L = w * 2.6
    ctx.new_path(); ctx.move_to(x1 + math.cos(ang) * L * 0.6, y1 + math.sin(ang) * L * 0.6)
    ctx.line_to(x1 + math.cos(ang + 2.4) * L, y1 + math.sin(ang + 2.4) * L)
    ctx.line_to(x1 + math.cos(ang - 2.4) * L, y1 + math.sin(ang - 2.4) * L); ctx.close_path(); fill(ctx, col, a)


def _scene(sp):
    t0 = sp["t"]

    def fn(ctx, lt, dur, T):
        z0, z1 = sp.get("z", (1.05, 1.0))
        z = keyframes(lt, [(0, z0), (max(dur, 0.1), z1)])
        cx, cy = sp.get("c", (540, 960))
        bg(ctx, sp["B"], zoom=z, cx=cx, cy=cy, blur=sp.get("blur", 0), dark=sp.get("dark", 0.0),
           shake=sp.get("shake", 0.0), T=T)
        for (tt, x, y, r) in sp.get("rings", []):
            if T >= tt:
                px, py = mp(x, y, z, cx, cy)
                ring(ctx, px, py, r * z, pop(lt, tt - t0))
        for ch in sp.get("chars", []):
            kw = dict(ch.get("kw", {}))
            for (tt, ov) in ch.get("at", []):
                if T >= tt:
                    kw.update(ov)
            WHO[ch["who"]](ctx, ch["x"], ch["y"], ch.get("s", 1.0), T, **kw)
        for (tt, em, x, y, size) in sp.get("icons", []):
            if T >= tt:
                icon(ctx, em, x, y, max(1, size), pop(lt, tt - t0))
        if "check" in sp:
            tt, x, y, ok = sp["check"]
            if T >= tt:
                check(ctx, x, y, 1.2, pop(lt, tt - t0), ok=ok)
        if "extra" in sp:
            sp["extra"](ctx, lt, dur, T)
        for (tt, s, x, y, col, size) in sp.get("labels", []):
            if T >= tt:
                label(ctx, s, x, y, pop(lt, tt - t0), rgb=col, size=size)
        for (tt, s, x, y, col, size) in sp.get("stamps", []):
            if T >= tt:
                stamp(ctx, s, x, y, (T - tt) / 0.25, col=col, size=size)
        if "bubble" in sp:
            tt, s, size = sp["bubble"]
            if T >= tt:
                bubble(ctx, s, W / 2, 300, pop(lt, tt - t0), size=size)
        if "gancho" in sp:
            lines, t_fin, size = sp["gancho"]
            gancho(ctx, lines, T, t_fin=t_fin, size=size)

    fn.__name__ = "e_%s" % str(t0).replace(".", "_")
    return fn


def construir(SPEC, B):
    out = []
    for sp in SPEC:
        sp = dict(sp); sp["B"] = B[sp["bg"]]
        out.append((sp["t"], _scene(sp)))
    return out
