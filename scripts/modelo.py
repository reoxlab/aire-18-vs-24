"""Balance sensible en un cuarto de 30 m³."""
import json
from pathlib import Path
import numpy as np

C, Q, P = 480000, 3517, 1.0
H = 62 + 12 + 1.2 * 1005 * 30 * 0.8 / 3600
BASE = 100

def cargo(e):
    """Devuelve MXN antes de impuestos para e kWh mensuales, tarifa 1 de diciembre de 2026."""
    return 1.148*min(75,max(25,e)) + 1.393*min(65,max(0,e-75)) + 4.08*max(0,e-140)

def simular(ajuste, dt=1):
    """Integra ocho horas para el ajuste en °C y paso dt en segundos divisor de 1800. Devuelve temperaturas, marcha por intervalo y medidas."""
    marcha = True
    T = 32.
    n = int(28800/dt)
    temp, activo = np.empty(n+1), np.empty(n,bool)
    temp[0] = T
    for i in range(n):
        if T <= ajuste:
            marcha = False
        if T >= ajuste + 1:
            marcha = True
        entrada = H*(33-T) + 80
        T += dt*(entrada-Q*marcha)/C
        temp[i+1], activo[i] = T, marcha
    minutos = float(activo.sum()*dt/60)
    mes = minutos/60*P*30
    return temp, activo, dict(hasta24_s=int(np.argmax(temp<=24))*dt,
        marcha30_min=float(activo[:int(1800/dt)].sum()*dt/60), marcha8h_min=minutos,
        kWh30min=float(activo[:int(1800/dt)].sum()*dt*P/3600),
        kWh8h=mes/30,kWh_mes=mes,MXN_mes=cargo(BASE+mes)-cargo(BASE))

if __name__ == '__main__':
    datos = {str(a):simular(a)[2] for a in (18,24)}
    datos['extra_MXN'] = datos['18']['MXN_mes']-datos['24']['MXN_mes']
    Path('resultados/medidas.json').write_text(json.dumps(datos,indent=2)+'\n')
