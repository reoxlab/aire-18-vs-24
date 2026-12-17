# Aire a 18 °C o a 24 °C · Reox Lab v1.0.0

Al partir de 32 °C se alcanzan 24 °C en 21 min 14 s con cualquiera de los dos ajustes. Mientras el compresor permanece encendido se extrae calor a potencia constante. Al llegar a 24 °C se interrumpe la marcha en uno de los cuartos, mientras que en el otro se sigue extrayendo calor.

## Balance de energía

Se considera un cuarto de 12 m² y 2,5 m de altura. Se asigna al aire y a la fracción de paredes que participa en el intercambio una capacidad térmica efectiva de 480 kJ/K. Se supone una temperatura exterior constante de 33 °C y una ganancia sensible de 80 W debida a una persona. Estos parámetros se proponen para la comparación y quedan pendientes de validación experimental.

Se integra por el método de Euler explícito con paso de un segundo,

$$T_{n+1}=T_n+\frac{\Delta t}{C}\left[H(T_e-T_n)+P_s-Q u_n\right],$$

donde $T_n$ es la temperatura media en el paso $n$, $\Delta t$ es el paso temporal, $C$ es la capacidad térmica, $H$ es la conductancia total, $T_e$ es la temperatura exterior, $P_s$ es la potencia sensible de la persona, $Q$ es la potencia de enfriamiento y $u_n$ vale uno durante la marcha y cero durante la pausa.

Se asignan 62 W/K a las paredes y 12 W/K a la ventana. Para la infiltración se consideran 0,8 renovaciones por hora en 30 m³, una densidad de 1,2 kg/m³ y un calor específico de 1 005 J/(kg K). Se obtienen 8,04 W/K por infiltración y 82,04 W/K en total.

Se toman de la [ficha del Mirage Flex convencional FBE121K-CBE121K de 230 V](https://images.mirage.mx/pdf/specs/Minisplit_Flex_Convencional.pdf#page=2) 12 000 unidades térmicas británicas por hora (3 517 W redondeados) y 1 000 W eléctricos. El coeficiente de desempeño nominal resulta de dividir ambas potencias y vale 3,517. Se apaga el equipo al alcanzar el ajuste y se enciende nuevamente al subir un grado.

## Validación y consumo

Se compara el primer cruce con la solución exponencial del balance a potencia constante. La discrepancia es menor de un segundo. Al reducir el paso a medio segundo cambia menos de 0,01 kWh el consumo nocturno de cada caso. En la Tabla 1 se comparan las integrales de marcha y energía de [los dos casos](resultados/medidas.json).

**Tabla 1. Resultados del modelo para treinta noches idénticas de ocho horas.**

| Magnitud | 18 °C | 24 °C |
|---|---:|---:|
| Tiempo hasta 24 °C | 21 min 14 s | 21 min 14 s |
| Marcha en 30 min | 30,00 min | 21,23 min |
| Energía en 30 min | 0,500 kWh | 0,354 kWh |
| Marcha en 8 h | 197,87 min | 120,97 min |
| Energía en 8 h | 3,298 kWh | 2,016 kWh |
| Energía mensual | 98,93 kWh | 60,48 kWh |
| Cargo adicional mensual | 296,17 MXN | 139,29 MXN |

De la Tabla 1 se obtiene una diferencia de 76,9 min de marcha por noche y 156,88 pesos mexicanos (MXN) al mes. Cada noche se parte de 32 °C. Se resta el cargo correspondiente a un consumo doméstico supuesto de 100 kWh mensuales del cargo total con aire acondicionado. Se excluyen impuestos y otros conceptos.

Se emplea la [tarifa 1 de la Comisión Federal de Electricidad (CFE)](https://app.cfe.mx/Aplicaciones/CCFE/Tarifas/TarifasCRECasa/Tarifas/Tarifa1.aspx) de [diciembre de 2026](resultados/cfe-diciembre-2026.txt). Se cobran 1,148 MXN/kWh por los primeros 75 kWh, 1,393 por los siguientes 65 y 4,08 por el excedente. Por lo tanto, en ambos casos se agregan 40 kWh al bloque intermedio y el resto al excedente. Si cambia el consumo previo puede cambiar la diferencia en pesos.

El color representa una sola temperatura por cuarto. Las ondas ilustran la marcha del equipo. Se omiten distribución espacial, humedad, radiación solar, transitorios de arranque y consumo en pausa. Un equipo inverter modula su potencia. La comparación se limita al control de encendido y apagado.

## Reproducción en Magi

Se requiere Python 3 con NumPy, Pillow y pytest, FFmpeg con libx264 y AAC, ffprobe, Montserrat variable en ~/.fonts o DejaVu Sans y DejaVu Sans Mono. Se utiliza el archivo local ~/musica-reoxlab/reoxlab-tema-ambiente-45s-norm.wav. La pista se selecciona con el residuo módulo tres del MD5 del nombre del proyecto.

```sh
python3 scripts/modelo.py
python3 scripts/render.py
python3 -m pytest -q
```

El reloj de la gráfica avanza a velocidad variable hasta el minuto 45. Se conserva ese instante durante el veredicto y se muestran por separado las diferencias acumuladas. La portada emplea el cuadro del segundo 30 con el título de apertura. Los textos quedan para revisión de Francisco antes de publicarse.
