# SPEC — Aire 18° vs 24° v1.0.0

## Contexto

Vídeo nuevo Reox Lab. Reel fuente: Instagram
`https://www.instagram.com/reel/DgsclO5Tl7v/` de **Oddly Cubes**
(@oddlycubes), publicado 8 dic 2026, verificado por navegador
8 dic 2026 11:44–11:49. Pregunta: ¿poner el aire a 18 °C enfría
el cuarto más rápido que a 24 °C?

El reel es una animación esquemática tipo mapa de calor: dos
cuartos idénticos lado a lado, vista en planta, split arriba,
cama con persona. Frío en azul, calor en rojo/naranja. Sin
narración. Lo que muestra: ambas parten de 41,4 °C; a los 5 min
35,4 °C (18°) vs 35,9 °C (24°); a los 13 min 28,6 vs 29,0; a los
21 min 24,6 vs 24,9; el de 18° llega a 24 °C en 22 min y el de
24° en 23 min («Same speed! 18° just runs longer»); a los 30 min
el de 18° está en 21,4 °C con el aire encendido 30 min y el de
24° en 24,8 °C con el aire encendido 24 min (descansó al llegar
a su objetivo). Costo según el vídeo (rupias indias, 8 h/noche
al mes): 18° ≈ ₹3.900, 24° ≈ ₹2.880. Regla que cita: «cada 1 °C
menos ≈ 6 % más de potencia».

**Agendado sáb 20 feb 2027 19:00 CST en las 5 redes** (único día
libre en febrero; confirmado por Francisco 8 dic 2026 11:51).

Repo: `/home/rixuko/aire-18-vs-24` (rama `dev`, remoto `origin`
Gitea `fpena/aire-18-vs-24`, espejo GitHub `reoxlab/aire-18-vs-24`).
Todo en Skynet (agy en Skynet construye y renderiza directo; el
piloto a Magi se abandonó el 8 dic 2026).

## Física: modelo térmico concentrado (Python, NO CFD)

La física de fondo es correcta: un aire convencional
(encendido/apagado) enfría a la misma potencia sin importar el
ajuste; el ajuste solo decide cuándo se detiene. Por eso ambas
curvas casi se superponen hasta 24 °C. El reel, sin embargo, es
esquemático: no da tamaño de cuarto, ni capacidad del aire, ni
kWh, y sus costos son tarifa india. Nuestra versión mide todo
con un modelo propio, honesto y reproducible.

Modelo: cuarto como masa térmica concentrada (aire + paredes
efectivas), aire acondicionado como potencia fija de enfriamiento
con termostato encendido/apagado, ganancias de calor explícitas
(paredes, ventana, infiltración, una persona). Integración
temporal explícita con paso fijo, a documentar en el repo.

**Parámetros de diseño (a fijar en el repo, NO son resultados):**
cuarto 12 m² × 2,5 m = 30 m³; temperatura inicial a fijar en el
repo (p. ej. 32 °C, tarde calurosa en Morelia — el 41,4 °C del
reel es extremo y no se copia); split de 12.000 BTU/h ≈ 3,5 kW
de enfriamiento, potencia eléctrica ≈ 1,1 kW (COP ≈ 3,2,
verificar contra la placa de un split real); tarifa doméstica
CFE vigente, a verificar en cfe.mx, en MXN.

**Supuesto declarado:** el modelo es de un aire convencional
encendido/apagado. Los inverter modernos modulan la potencia y
enfrían distinto; el vídeo lo dice en pantalla o en la
descripción («modelo encendido/apagado; un inverter modula»).

**PROHIBIDO copiar las cifras del reel.** No se publican sus
22 vs 23 min, ni sus ₹3.900/₹2.880, ni la regla del 6 % por
grado. Todo lo que salga en pantalla se mide en el repo.

## Números a medir (publicar solo los medidos)

- Tiempo hasta 24 °C en ambos ajustes, mismo cuarto, mismo
  arranque.
- Minutos de marcha del compresor en una ventana fija (30 min
  de simulación y 8 h de noche).
- kWh consumidos en ambos casos y costo en MXN (tarifa CFE) para
  8 h/noche al mes.
- Diferencia en pesos entre 18° y 24°.

## Entrega

- Vídeo: `out/aire-18-vs-24-9x16-v100.mp4`, **45,0 s exactos**,
  1080×1920, 30 fps, h264, **con pista de audio real**
  (música CC0, sin voz genérica, sin narración).
- Español en pantalla, unidades SI (°C, kW, kWh, MXN), **una
  cifra por plano**.
- Sin leyenda de crédito al autor original en el vídeo.
- Toda función nueva o tocada lleva comentario/docstring en
  español.
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200); simulación a cuadro completo 9:16,
paneles grandes, sin aire vacío; música CC0; zonas seguras libres.

1. **0–3 s — Gancho:** los dos cuartos YA en movimiento desde el
   fotograma 0 (el azul del frío avanzando en ambos), con la
   pregunta en grande encima (1 línea): «¿18° enfría más rápido
   que 24°?». Cero código. Nada de portada estática.
2. **3–10 s — Referencia:** mismo cuarto, mismo aire, misma
   temperatura inicial; se señala la región de interés (la
   temperatura media del cuarto) y la condición que se va a
   variar (el ajuste del termostato).
3. **10–20 s — Cambio:** se cambia el ajuste con el mismo
   encuadre y la misma escala de color (temperatura en °C); se
   ve cómo ambas curvas bajan juntas.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave, letra grande, del modelo térmico
   real (p. ej. el balance de energía y el termostato
   encendido/apagado). El archivo completo queda en el repo y
   enlazado en la descripción.
5. **24–36 s — Contraste:** las dos curvas de temperatura con la
   misma escala; se señala dónde divergen (el de 24° se detiene
   al llegar a su objetivo, el de 18° sigue bajando).
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS (tiempo a 24 °C en ambos ajustes,
   minutos de marcha y costo en MXN).
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y
   tecnología sin humo» en blanco, `@reoxlab` en dorado. Solo
   al final.

## Render

Modelo térmico concentrado en Python (numpy), render pygame con
el venv del proyecto en Skynet. Dos paneles lado a lado (18° y
24°), misma escala de color. Añadir tests: duración 45,0 s;
1080×1920; 30 fps; pista de audio presente; primer fotograma
con simulación en movimiento (no portada); tarjeta final solo en
los últimos 3 s; las dos curvas de temperatura medidas
coinciden hasta 24 °C dentro de la tolerancia del modelo.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈22 (núcleo
  técnico), t≈39 (veredicto), t≈43,5 (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar): crear los 3 crons (IG/Threads
  20 feb 19:00; FB/YT y X, programar mié 20 ene 19:00/19:15).
