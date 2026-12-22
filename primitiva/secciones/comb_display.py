# primitiva/secciones/comb_display.py
# Visualización de la justificación (popover "Criterio").

import streamlit as st

from primitiva.textos import t

def _etiqueta_percentil(p: float) -> str:
    if p >= 0.90:
        return t("etiqueta_muy_frecuente")
    if p >= 0.70:
        return t("etiqueta_frecuente")
    if p >= 0.30:
        return t("etiqueta_normal")
    if p >= 0.10:
        return t("etiqueta_poco_frecuente")
    return t("etiqueta_muy_poco_frecuente")

def _tabla_markdown(items: list, total_sorteos: int) -> str:
    """Genera una tabla Markdown compacta a partir de la lista de dicts."""
    hay_motivos = any(d.get("motivo") for d in items)

    if hay_motivos:
        lineas = [
            f"| {t('tabla_n')} | {t('tabla_frecuencia')} | {t('tabla_pct')} | {t('tabla_motivo')} |",
            "|---|---|---|---|",
        ]
    else:
        lineas = [
            f"| {t('tabla_n')} | {t('tabla_frecuencia')} | {t('tabla_pct')} |",
            "|---|---|---|",
        ]

    for d in items:
        valor = d["valor"]
        freq = d.get("frecuencia", 0)
        etq = _etiqueta_percentil(d.get("percentil", 0.5))
        pct = (freq / total_sorteos * 100) if total_sorteos else 0

        if hay_motivos:
            motivo = d.get("motivo", "")
            if "afinidad" in motivo:
                motivo_corto = t("motivo_afinidad")
            elif "top 30%" in motivo or "top30" in motivo:
                motivo_corto = t("motivo_top30")
            else:
                motivo_corto = t(motivo)
            lineas.append(
                f"| **{valor}** | {etq} ({freq}) | {pct:.1f}% | {motivo_corto} |"
            )
        else:
            lineas.append(f"| **{valor}** | {etq} ({freq}) | {pct:.1f}% |")

    return "\n".join(lineas)

def render_justificacion(justificacion: list, crit: str, total_sorteos: int):
    """Popover con la justificación. Tabla Markdown compacta."""
    with st.popover(t("popover_criterio")):
        st.markdown(t("criterio_label").format(crit=f"{t(f'crit_{crit}')}"))

        nums = [d for d in justificacion if d.get("tipo") == "numero"]
        comp = [d for d in justificacion if d.get("tipo") == "complementario"]
        reint = [d for d in justificacion if d.get("tipo") == "reintegro"]

        if nums:
            st.markdown(f"**{t('numeros')}**")
            st.markdown(_tabla_markdown(nums, total_sorteos))

        if comp:
            st.markdown(f"**{t('complementario')}**")
            st.markdown(_tabla_markdown(comp, total_sorteos))

        if reint:
            st.markdown(f"**{t('reintegro')}**")
            st.markdown(_tabla_markdown(reint, total_sorteos))

        st.caption(t("caption_pct"))

        hay_motivos = any(d.get("motivo") for d in justificacion)
        if hay_motivos:
            st.caption(t("leyenda_afinidad"))
            st.caption(t("leyenda_top30"))