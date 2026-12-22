# primitiva/criterios/frios.py
# Criterio Colds: bottom 30% menos frecuente con filtro σ (independiente por bombo).

import random

from primitiva.frecuencias import calcular_umbral_sigma

def _elegir_bottom_filtrado(frecuencias, cuantos, universo, elementos_por_sorteo,
                             total_sorteos, excluir=None, sigma_inicial=1.5):
    """
    Elige 'cuantos' números del bottom 30% que estén por debajo de media - sigma*σ.
    Si no hay suficientes, relaja sigma progresivamente.
    Fallback: bottom 30% sin filtro σ.
    """
    ordenados = sorted(frecuencias.items(), key=lambda x: x[1])  # ascendente
    tamaño_bottom = max(cuantos, int(len(universo) * 0.3))
    bottom = [num for num, _ in ordenados[:tamaño_bottom]]
    if excluir:
        bottom = [n for n in bottom if n not in excluir]

    for sigma in [sigma_inicial, 1.2, 1.0, 0.8, 0.5]:
        _, umbral_bajo = calcular_umbral_sigma(
            frecuencias, total_sorteos, elementos_por_sorteo, universo, sigma
        )
        candidatos = [n for n in bottom if frecuencias.get(n, 0) < umbral_bajo]
        if len(candidatos) >= cuantos:
            return random.sample(candidatos, cuantos)

    if len(bottom) >= cuantos:
        return random.sample(bottom, cuantos)

    return random.sample(list(universo), cuantos)

def generar(freq_numeros, freq_complementario, freq_reintegro,
            percentiles_numeros, percentiles_complementario, percentiles_reintegro,
            pares=None, ternas=None):
    # --- Números (6, bottom 30% con filtro σ) ---
    total_sorteos = sum(freq_numeros.values()) // 6
    numeros = sorted(_elegir_bottom_filtrado(
        freq_numeros, 6, range(1, 50),
        elementos_por_sorteo=6, total_sorteos=total_sorteos,
    ))

    # --- Complementario (1, bottom 30% con filtro σ) ---
    total_comp = sum(freq_complementario.values())
    complementario = _elegir_bottom_filtrado(
        freq_complementario, 1, range(1, 50),
        elementos_por_sorteo=1, total_sorteos=total_comp,
    )[0]

    # --- Reintegro (1, bottom 30% con filtro σ) ---
    total_reint = sum(freq_reintegro.values())
    reintegro = _elegir_bottom_filtrado(
        freq_reintegro, 1, range(0, 10),
        elementos_por_sorteo=1, total_sorteos=total_reint,
    )[0]

    # --- Justificación ---
    justificacion = []
    for n in numeros:
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
            "motivo": "motivo_colds",
        })
    justificacion.append({
        "tipo": "complementario",
        "valor": complementario,
        "frecuencia": freq_complementario.get(complementario, 0),
        "percentil": percentiles_complementario.get(complementario, 0),
        "motivo": "motivo_colds",
    })
    justificacion.append({
        "tipo": "reintegro",
        "valor": reintegro,
        "frecuencia": freq_reintegro.get(reintegro, 0),
        "percentil": percentiles_reintegro.get(reintegro, 0),
        "motivo": "motivo_colds",
    })

    return numeros, complementario, reintegro, justificacion