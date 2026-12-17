import math
import numpy as np
from scripts.modelo import C,H,Q,simular,cargo

def test_cruce():
    """Sin parámetros, verifica igualdad hasta el cruce y solución analítica en segundos. No devuelve valores."""
    a,b = [simular(x) for x in (18,24)]
    i = a[2]['hasta24_s']
    eq = 33+(80-Q)/H
    assert abs(i-C/H*math.log((32-eq)/(24-eq))) < 1
    assert np.array_equal(a[0][:i+1],b[0][:i+1])
    assert a[1][i] and not b[1][i]

def test_consumo():
    """Sin parámetros, comprueba energía y convergencia al reducir el paso. No devuelve valores."""
    for a in (18,24):
        t,on,m = simular(a)
        assert np.isclose(m['kWh8h'],on.sum()/3600)
        assert abs(m['kWh8h']-simular(a,.5)[2]['kWh8h']) < .01
        assert t.min() >= a-Q/C

def test_tarifa():
    """Sin parámetros, verifica el cruce de bloque en MXN. No devuelve valores."""
    assert np.isclose(cargo(150)-cargo(100),40*1.393+10*4.08)
