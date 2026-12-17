# Control de entrega · Reox Lab v1.0.0

Se verificó en Magi el HEAD de producción `ccafc1be56190946ae8b26eb0d4ee3f6596e8e98` de dev. El commit siguiente incorpora únicamente este informe. Se obtiene el HEAD de entrega con `git rev-parse HEAD`.

## Archivo y pruebas

Se obtuvo `6 passed` con `python3 -m pytest -q`. Se verificaron el cruce analítico, la coincidencia de temperaturas, el consumo al reducir el paso, los bloques tarifarios, el formato audiovisual, el movimiento en ambos cuartos, el intervalo de la tarjeta y la extensión del texto de X. Se ejecutó Graphify localmente.

```text
aire-18-vs-24-9x16-v100.mp4
MD5 fe33f5307d7520b4b7d03e43aef5fa0b
ffprobe
stream|codec_name=h264|width=1080|height=1920|r_frame_rate=30/1|duration=45.000000|nb_frames=1350
stream|codec_name=aac|sample_rate=48000|channels=2|r_frame_rate=0/0|duration=45.000000|nb_frames=2111
volumedetect
mean_volume -15.8 dB
max_volume -1.0 dB
```

Se utilizó música propia CC0 1.0, índice 1, variante ambiente, sin voz. Se extrajeron y revisaron los PNG del vídeo a los 0, 6, 22, 30, 39 y 43,5 s. Se observaron la cabecera y las ondas, la referencia, las seis líneas del modelo, la separación de las curvas, la marcha adicional y la tarjeta vino, respectivamente. Se rotuló el minuto 45 en el veredicto para distinguir el estado instantáneo del tiempo acumulado.

## Cifras y alcance

Se pasó de 32 °C a 24 °C en 21 min 14 s con ambos ajustes. En la primera media hora se registraron 30,00 y 21,23 min de marcha para 18 y 24 °C. En ocho horas se obtuvieron 197,87 y 120,97 min, respectivamente. La diferencia mostrada es de 76,9 min por noche.

En treinta noches se obtuvieron 98,93 y 60,48 kWh, con cargos de 296,17 y 139,29 MXN. En pantalla se muestra la diferencia de 156,88 MXN. Se supusieron 100 kWh mensuales previos e impuestos excluidos. Se consultó el formulario de CFE para diciembre de 2026 sin validar el certificado TLS por falta de cadena local. Se conservó el extracto de cuotas. No se presupone su vigencia en febrero de 2027.

## Adaptaciones

Se renderizó con Pillow y FFmpeg en Magi para aprovechar Montserrat variable y enviar cuadros directamente al codificador. Se utilizó la ficha técnica del fabricante en lugar de una fotografía de placa. Con el modelo de 230 V se empleó 1,0 kW eléctrico en lugar del valor preliminar. La validación es numérica y queda pendiente la experimental. Los cuartos representan temperaturas medias y las ondas indican marcha. Se aplica control de encendido y apagado. Un inverter modula la potencia.

Se dejaron los entregables en la raíz. Por instrucción expresa se omitieron el envío remoto y la programación. La fecha prevista se conserva en los textos de las seis redes. El enlace de código corresponde al espejo previsto y queda pendiente de verificación cuando se publique la rama. Los textos quedan sujetos a revisión de Francisco.
