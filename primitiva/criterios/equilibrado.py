# primitiva/criterios/equilibrado.py
# Criterio Equilibrado: mezcla de Hots y Colds.
# - Números: 3 Hots + 3 Colds.
# - Complementario: aleatoriamente Hot o Cold (50/50).
# - Reintegro: aleatoriamente Hot o Cold (50/50).

import random

from primitiva.frecuencias import calcular_umbral_sigma

def _elegir_top(frecuencias, cuantos, universo, elementos_por_sorteo,
                total_sorteos, excluir=None, sigma_inicial=1.5):
    """Elige 'cuantos' del top 30% con filtro σ (relajación progresiva)."""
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

def _elegir_bottom(frecuencias, cuantos, universo, elementos_por_sorteo,
                   total_sorteos, excluir=None, sigma_inicial=1.5):
    """Elige 'cuantos' del bottom 30% con filtro σ (relajación progresiva)."""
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
    # --- Números: 3 Hots + 3 Colds ---
    total_sorteos = sum(freq_numeros.values()) // 6
    hots = _elegir_top(
        freq_numeros, 3, range(1, 50),
        elementos_por_sorteo=6, total_sorteos=total_sorteos,
    )
    colds = _elegir_bottom(
        freq_numeros, 3, range(1, 50),
        elementos_por_sorteo=6, total_sorteos=total_sorteos,
        excluir=set(hots),
    )
    numeros = sorted(hots + colds)

    # --- Complementario: Hot o Cold (50/50) ---
    total_comp = sum(freq_complementario.values())
    if random.random() < 0.5:
        complementario = _elegir_top(
            freq_complementario, 1, range(1, 50),
            elementos_por_sorteo=1, total_sorteos=total_comp,
        )[0]
        motivo_comp = "motivo_top30_comp"
    else:
        complementario = _elegir_bottom(
            freq_complementario, 1, range(1, 50),
            elementos_por_sorteo=1, total_sorteos=total_comp,
        )[0]
        motivo_comp = "motivo_colds"

    # --- Reintegro: Hot o Cold (50/50) ---
    total_reint = sum(freq_reintegro.values())
    if random.random() < 0.5:
        reintegro = _elegir_top(
            freq_reintegro, 1, range(0, 10),
            elementos_por_sorteo=1, total_sorteos=total_reint,
        )[0]
        motivo_reint = "motivo_top30_reint"
    else:
        reintegro = _elegir_bottom(
            freq_reintegro, 1, range(0, 10),
            elementos_por_sorteo=1, total_sorteos=total_reint,
        )[0]
        motivo_reint = "motivo_colds"

    # --- Justificación ---
    justificacion = []
    for n in numeros:
        motivo = "motivo_top30_num" if n in hots else "motivo_colds"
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
        "motivo": motivo_comp,
    })
    justificacion.append({
        "tipo": "reintegro",
        "valor": reintegro,
        "frecuencia": freq_reintegro.get(reintegro, 0),
        "percentil": percentiles_reintegro.get(reintegro, 0),
        "motivo": motivo_reint,
    })

    return numeros, complementario, reintegro, justificacion