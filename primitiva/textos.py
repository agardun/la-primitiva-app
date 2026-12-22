# primitiva/textos.py
#
# Diccionario de textos en español (centralizados en un solo sitio).
# Uso: from primitiva.textos import t, t_format

T = {
    # --- Cabecera ---
    "titulo": "🍀 La Primitiva",
    "info_desplegable": "Generador de combinaciones basado en el histórico de sorteos ℹ️",
    "historico_label": "📊 Histórico",
    "historico_formato": "{total} sorteos · {fecha_min} → {fecha_max}",
    "como_se_calculan": "🎯 Cómo se calculan las combinaciones",
    "criterios_explicacion": "Los criterios usan la **frecuencia histórica** de cada número.",
    "hots_desc": "🔥 **Hots**: top 30% más frecuente + un par/terna de alta afinidad estadística.",
    "colds_desc": "❄️ **Colds**: bottom 30% menos frecuente.",
    "equilibrado_desc": "⚖️ **Equilibrado**: combina frecuentes y poco frecuentes.",
    "aleatorio_desc": "🎲 **Aleatorio puro**: sin criterio, selección al azar.",
    "no_afiliado": "**No afiliado a Selae ni a La Primitiva.**",
    "no_hay_sorteos": "No hay sorteos cargados.",
    "criterios_generacion": "Criterios de generación",
    "n_combs_label": "**🔢 Nº combinaciones**",
    "n_combs_help": "Número de combinaciones a generar (1-6)",

    # --- Generador ---
    "criterio_n": "Criterio {n}",
    "generar_1": "🎯 Generar combinación",
    "generar_n": "🎯 Generar combinaciones",

    # --- Comb display ---
    "popover_criterio": "📊 Criterio",
    "criterio_label": "**Criterio:** {crit}",
    "numeros": "Números",
    "complementario": "Complementario",
    "reintegro": "Reintegro",
    "tabla_n": "Nº",
    "tabla_frecuencia": "Frecuencia",
    "tabla_pct": "% sorteos",
    "tabla_motivo": "Motivo",
    "motivo_afinidad": "afinidad",
    "motivo_top30": "top 30%",
    "caption_pct": "El % indica en cuántos sorteos ha aparecido el número.",
    "leyenda_afinidad": "**afinidad**: número incluido en un par o terna de alta afinidad estadística.",
    "leyenda_top30": "**top 30%**: número elegido entre el 30% más frecuente del histórico.",
    "etiqueta_muy_frecuente": "muy frecuente",
    "etiqueta_frecuente": "frecuente",
    "etiqueta_normal": "normal",
    "etiqueta_poco_frecuente": "poco frecuente",
    "etiqueta_muy_poco_frecuente": "muy poco frecuente",

    # --- Motivos ---
    "motivo_colds": "elegido por estar entre los menos frecuentes",
    "motivo_alta_afinidad": "elegido por alta afinidad",
    "motivo_top30_num": "elegido del top 30% más frecuente",
    "motivo_top30_comp": "elegido del top 30% de complementarios",
    "motivo_top30_reint": "elegido del top 30% de reintegros",
    "motivo_azar": "elegido al azar, sin criterio de frecuencia",

    # --- Consulta ---
    "consultar_sorteos": "📋 Consultar sorteos",
    "modo_consulta": "**Modo de consulta**",
    "por_numero": "🔢 Por número de sorteos",
    "por_fechas": "📅 Por rango de fechas",
    "n_sorteos_label": "Nº de sorteos a mostrar",
    "desde": "Desde",
    "hasta": "Hasta",
    "consultar_btn": "Consultar",
    "error_fechas": "La fecha 'Desde' no puede ser posterior a 'Hasta'.",
    "sin_sorteos_rango": "No hay sorteos en ese rango de fechas.",
    "sin_sorteos": "No hay sorteos para mostrar.",
    "mes_titulo": "📅 {mes} ({n} sorteos)",

    # --- Footer ---
    "aviso_responsable": (
        "🍀 Ninguna combinación generada garantiza premios: el resultado del sorteo es aleatorio.<br><br>"
        "Juega con responsabilidad.<br>"
        "Solo adultos (18+)"
    ),
    "copyright": "🍀 © {year} La Primitiva · v1.0",
    "contacto": "Contacto",

    # --- Criterios ---
    "crit_aleatorio": "Aleatorio puro",
    "crit_hots": "Hots",
    "crit_colds": "Colds",
    "crit_equilibrado": "Equilibrado",

    # --- Descripciones de los criterios ---
    "desc_aleatorio": "6 números, complementario y reintegro al azar, sin ningún criterio estadístico.",
    "desc_hots": "Se priorizan los números, complementario y reintegro que más han salido en el histórico.",
    "desc_colds": "Se priorizan los que menos han salido.",
    "desc_equilibrado": "Mezcla de Hots y Colds: 3 Hots + 3 Colds en números, y aleatorio en complementario/reintegro.",
}

def t(clave: str) -> str:
    """Devuelve el texto de la clave."""
    return T.get(clave, clave)

def t_format(clave: str, **kwargs) -> str:
    """Devuelve el texto de la clave formateado con los kwargs."""
    return T.get(clave, clave).format(**kwargs)