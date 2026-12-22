# primitiva/criterios/__init__.py
# Registro de criterios de generación disponibles.

from primitiva.criterios import aleatorio, calientes, frios, equilibrado

# Claves internas simples (sin emojis, sin FE0F)
CRITERIOS = {
    "aleatorio": aleatorio.generar,
    "hots": calientes.generar,
    "colds": frios.generar,
    "equilibrado": equilibrado.generar,
}

# Mapeo de clave interna → clave de traducción de la descripción
DESCRIPCIONES = {
    "aleatorio": "desc_aleatorio",
    "hots": "desc_hots",
    "colds": "desc_colds",
    "equilibrado": "desc_equilibrado",
}