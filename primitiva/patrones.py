# primitiva/patrones.py
# Cálculo de pares y ternas con mayor afinidad estadística para La Primitiva.
#
# MÉTODO: frecuencia relativa (observado / esperado bajo independencia).
#
# Para pares (n1<n2):
#   esperado(n1, n2) = (freq(n1) * freq(n2)) / total_sorteos
#   desviacion = observado / esperado
#
# Para ternas (n1<n2<n3):
#   esperado(n1, n2, n3) = (freq(n1) * freq(n2) * freq(n3)) / total_sorteos^2
#   desviacion = observado / esperado
#
# Nota: con 6 números por sorteo, hay más combinaciones posibles (C(6,2)=15 pares,
# C(6,3)=20 ternas por sorteo). El filtro MIN_OBSERVADO evita ruido estadístico.

import random
from collections import Counter
from itertools import combinations

MIN_OBSERVADO = 5
TOP_N = 20

def calcular_pares_frecuentes(sorteos, top_n=TOP_N, min_observado=MIN_OBSERVADO):
    """Top 'top_n' pares (n1<n2) por desviación observado/esperado.
    Retorna: [( (n1,n2), observado, desviacion ), ...]"""
    if not sorteos:
        return []
    total = len(sorteos)
    freq = Counter()
    for s in sorteos:
        freq.update(s["combinacion"])

    contador = Counter()
    for s in sorteos:
        for par in combinations(sorted(s["combinacion"]), 2):
            contador[par] += 1

    candidatos = []
    for (n1, n2), obs in contador.items():
        if obs < min_observado:
            continue
        esperado = (freq[n1] * freq[n2]) / total
        if esperado == 0:
            continue
        candidatos.append(((n1, n2), obs, obs / esperado))

    candidatos.sort(key=lambda x: x[2], reverse=True)
    return candidatos[:top_n]

def calcular_ternas_frecuentes(sorteos, top_n=TOP_N, min_observado=MIN_OBSERVADO):
    """Top 'top_n' ternas (n1<n2<n3) por desviación observado/esperado.
    Retorna: [( (n1,n2,n3), observado, desviacion ), ...]"""
    if not sorteos:
        return []
    total = len(sorteos)
    freq = Counter()
    for s in sorteos:
        freq.update(s["combinacion"])

    contador = Counter()
    for s in sorteos:
        for terna in combinations(sorted(s["combinacion"]), 3):
            contador[terna] += 1

    candidatos = []
    for (n1, n2, n3), obs in contador.items():
        if obs < min_observado:
            continue
        esperado = (freq[n1] * freq[n2] * freq[n3]) / (total ** 2)
        if esperado == 0:
            continue
        candidatos.append(((n1, n2, n3), obs, obs / esperado))

    candidatos.sort(key=lambda x: x[2], reverse=True)
    return candidatos[:top_n]

def elegir_patron_aleatorio(pares, ternas):
    """Elige 50/50 entre un par y una terna de las listas dadas.
    Retorna: (tipo, tupla) o (None, None) si no hay patrones."""
    if not pares and not ternas:
        return None, None
    if not pares:
        return "terna", random.choice(ternas)[0]
    if not ternas:
        return "par", random.choice(pares)[0]
    if random.random() < 0.5:
        return "par", random.choice(pares)[0]
    return "terna", random.choice(ternas)[0]