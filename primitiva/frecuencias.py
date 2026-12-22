# primitiva/frecuencias.py
# Cálculo de frecuencias y percentiles para La Primitiva.
# Se calculan 3 diccionarios independientes:
#   - numeros (6 por sorteo, 1-49)
#   - complementario (1 por sorteo, 1-49)
#   - reintegro (1 por sorteo, 0-9; se ignora el -1)

import math
from collections import Counter

def calcular_frecuencias(sorteos):
    """
    Devuelve 3 diccionarios: frecuencia de números, complementario y reintegro.
    Ignora el reintegro -1 (sin dato).
    """
    contador_numeros = Counter()
    contador_complementario = Counter()
    contador_reintegro = Counter()

    for s in sorteos:
        contador_numeros.update(s["combinacion"])
        contador_complementario.update([s["complementario"]])
        if s["reintegro"] != -1:
            contador_reintegro.update([s["reintegro"]])

    return dict(contador_numeros), dict(contador_complementario), dict(contador_reintegro)

def calcular_percentiles(frecuencias):
    """
    Dado un diccionario {numero: frecuencia}, devuelve otro
    {numero: percentil} en escala 0-1.
    """
    if not frecuencias:
        return {}

    valores = sorted(frecuencias.values())
    total = len(valores)
    percentiles = {}

    for numero, freq in frecuencias.items():
        menores_o_iguales = sum(1 for v in valores if v <= freq)
        percentiles[numero] = round(menores_o_iguales / total, 4)

    return percentiles

def calcular_umbral_sigma(frecuencias, total_sorteos, elementos_por_sorteo, universo, sigma=1.5):
    """
    Calcula el umbral de frecuencia (media ± sigma*σ) para filtrar números.
    Devuelve (umbral_alto, umbral_bajo).
    """
    if total_sorteos == 0:
        return 0, 0

    p = elementos_por_sorteo / len(universo)
    media = total_sorteos * p
    sigma_teorica = math.sqrt(total_sorteos * p * (1 - p))

    umbral_alto = media + sigma * sigma_teorica
    umbral_bajo = media - sigma * sigma_teorica
    return umbral_alto, umbral_bajo