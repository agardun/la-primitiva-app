# primitiva/criterios/aleatorio.py
# Generación aleatoria pura: sin criterio estadístico.

import random

def generar(freq_numeros, freq_complementario, freq_reintegro,
            percentiles_numeros, percentiles_complementario, percentiles_reintegro,
            pares=None, ternas=None):
    """
    Devuelve (numeros, complementario, reintegro, justificacion).
    - numeros: lista de 6 enteros ordenados (1-49).
    - complementario: entero (1-49).
    - reintegro: entero (0-9).
    - justificacion: lista de dicts con el detalle de cada número/comp/reint.
    """
    numeros = sorted(random.sample(range(1, 50), 6))
    complementario = random.randint(1, 49)
    reintegro = random.randint(0, 9)

    justificacion = []
    for n in numeros:
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
            "motivo": "elegido al azar, sin criterio de frecuencia",
        })
    justificacion.append({
        "tipo": "complementario",
        "valor": complementario,
        "frecuencia": freq_complementario.get(complementario, 0),
        "percentil": percentiles_complementario.get(complementario, 0),
        "motivo": "elegido al azar, sin criterio de frecuencia",
    })
    justificacion.append({
        "tipo": "reintegro",
        "valor": reintegro,
        "frecuencia": freq_reintegro.get(reintegro, 0),
        "percentil": percentiles_reintegro.get(reintegro, 0),
        "motivo": "elegido al azar, sin criterio de frecuencia",
    })

    return numeros, complementario, reintegro, justificacion