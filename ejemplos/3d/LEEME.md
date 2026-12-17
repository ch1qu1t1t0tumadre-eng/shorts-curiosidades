# Shorts 3D (kit WinkLore: three.js + Remotion)

Cada carpeta (`puente/`, `barco/`, `hielo/`) es un short completo: `layout.ts` (palabras con frames, mundo en metros, planos de cámara cortando en palabras), `set.ts` (decorados y todo lo que se mueve en función del frame), `cast.ts` (personajes), `acting.ts` (poses por plano), `<Nombre>.tsx` (cámara, bocadillos, etiquetas, subtítulo de una palabra, audio).

**Render en el PC del dueño** (RTX 5050): copiar la carpeta a `C:\Users\Usuario\Documents\WaitWhat-3D\kit\shorts\<x>\`, el audio a `kit\public\<x>\mix.mp3`, y un `render_<x>.bat` a `WaitWhat-3D\`; doble clic en el .bat desde el Explorador (computer use). ~1 min para 1.400 frames. Log: `render_log_<x>.txt`; salida `kit\out\<x>_v1.mp4`.

**Fotogramas de prueba en la nube** (`/home/claude/k3`, `npm ci --ignore-scripts`): `npx remotion still shorts/<x>/index.ts <Comp> out/f.png --frame=N --scale=0.5 --gl=swangle --browser-executable=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` — DE UNO EN UNO (en paralelo se queda sin memoria).

**Sonido** (petición del dueño 17/12): `mix.py cfg.json out.mp3` mezcla voz + ambiente de fondo por tramos (puerto, mar, bajo el agua, invierno, verano, playa…) + un efecto en el frame exacto de cada acción (martillazo, risas, papel, monedas, gotas, chapoteo, puerta, pala, sierra…) + whoosh en cada corte + música muy baja, con ducking bajo la voz y -14 LUFS. Ver `barco.json` y `hielo.json`. Efectos: ElevenLabs sfx (eleven_text_to_sound_v3, 1 generación, ~8 créditos), guardados en `/home/claude/sfx/`.

**Volumen de los efectos (dueño, 17/12): los efectos van DE FONDO, por detrás del narrador.** `mix.py` ya lo hace por defecto: efectos a 0,18 con ducking fuerte (-60 % mientras habla la voz), ambiente a 0,2 con ducking -65 % (el dueño, 17/12: «se solapa el ambiente con el narrador»), whoosh a 0,2. Imprime «voz/ambiente dB» y «voz/efectos dB»: los dos ≥ 14 dB. No subir `fx_gain` en los .json.
