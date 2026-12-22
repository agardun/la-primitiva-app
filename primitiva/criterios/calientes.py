# primitiva/criterios/calientes.py
# Criterio Hots: top 30% más frecuente con filtro σ (independiente por bombo).
# Para los números, incluye pares/ternas de afinidad (como en EUROM).

import random

from primitiva import patrones
from primitiva.frecuencias import calcular_umbral_sigma

def _elegir_top_filtrado(frecuencias, cuantos, universo, elementos_por_sorteo,
                          total_sorteos, excluir=None, sigma_inicial=1.5):
    """
    Elige 'cuantos' números del top 30% que superen el umbral media + sigma*σ.
    Si no hay suficientes, relaja sigma progresivamente.
    Fallback: top 30% sin filtro σ.
    """
    ordenados = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)
    tamaño_top = max(cuantos, int(len(universo) * 0.3))
    top = [num for num, _ in ordenados[:tamaño_top]]
    if excluir:
        top = [n for n in top if n not in excluir]

    for sigma in [sigma_inicial, 1.2, 1.0, 0.8, 0.5]:
        umbral_alto, _ = calcular_umbral_sigma(
            frecuencias, total_sorteos, elementos_por_sorteo, universo, sigma
        )
        candidatos = [n for n in top if frecuencias.get(n, 0) > umbral_alto]
        if len(candidatos) >= cuantos:
            return random.sample(candidatos, cuantos)

    if len(top) >= cuantos:
        return random.sample(top, cuantos)

    return random.sample(list(universo), cuantos)

def generar(freq_numeros, freq_complementario, freq_reintegro,
            percentiles_numeros, percentiles_complementario, percentiles_reintegro,
            pares=None, ternas=None):
    # --- Números: par/terna de afinidad (si hay) + top 30% con filtro σ ---
    total_sorteos = sum(freq_numeros.values()) // 6

    tipo, tupla = patrones.elegir_patron_aleatorio(pares or [], ternas or [])
    fijados = list(tupla) if tupla else []
    cuantos_restantes = 6 - len(fijados)

    if cuantos_restantes > 0:
        resto = _elegir_top_filtrado(
            freq_numeros, cuantos_restantes, range(1, 50),
            elementos_por_sorteo=6, total_sorteos=total_sorteos,
            excluir=set(fijados),
        )
        numeros = sorted(fijados + resto)
    else:
        numeros = sorted(fijados)

    # --- Complementario: top 30% con filtro σ ---
    total_comp = sum(freq_complementario.values())
    complementario = _elegir_top_filtrado(
        freq_complementario, 1, range(1, 50),
        elementos_por_sorteo=1, total_sorteos=total_comp,
    )[0]

    # --- Reintegro: top 30% con filtro σ ---
    total_reint = sum(freq_reintegro.values())
    reintegro = _elegir_top_filtrado(
        freq_reintegro, 1, range(0, 10),
        elementos_por_sorteo=1, total_sorteos=total_reint,
    )[0]

    # --- Justificación ---
    justificacion = []
    for n in numeros:
        motivo = (
            "motivo_alta_afinidad"
            if n in fijados
            else "motivo_top30_num"
        )
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
            "motivo": motivo,
        })
    justificacion.append({
        "tipo": "complementario",
        "valor": complementario,
        "frecuencia": freq_complementario.get(complementario, 0),
        "percentil": percentiles_complementario.get(complementario, 0),
        "motivo": "motivo_top30_comp",
    })
    justificacion.append({
        "tipo": "reintegro",
        "valor": reintegro,
        "frecuencia": freq_reintegro.get(reintegro, 0),
        "percentil": percentiles_reintegro.get(reintegro, 0),
        "motivo": "motivo_top30_reint",
    })

    return numeros, complementario, reintegro, justificacion