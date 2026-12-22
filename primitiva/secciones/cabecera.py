# primitiva/secciones/cabecera.py

import streamlit as st

from primitiva.secciones import separador_verde
from primitiva.textos import t, t_format

def render(sorteos):
    # --- Degradado a todo el ancho ---
    separador_verde(True)

    # --- Título ---
    st.title(t("titulo"))

    # --- Texto descriptivo (centrado) ---
    st.markdown(
        "<div style='font-size:0.85rem; color:#666;'>"
        "Genera combinaciones de La Primitiva con criterios estadísticos.<br>"
        "Los sorteos son aleatorios: ninguna combinación garantiza premios.<br><br>"
        "</div>",
        unsafe_allow_html=True,
    )

    # --- Desplegable con la info ---
    with st.expander(t("info_desplegable"), expanded=False):
        if sorteos:
            fechas = [s["fecha"] for s in sorteos]
            fecha_min = min(fechas)
            fecha_max = max(fechas)
            total = len(sorteos)

            st.markdown(
                f"**{t('historico_label')}:** "
                + t_format("historico_formato", total=total, fecha_min=fecha_min, fecha_max=fecha_max)
            )

            separador_verde()

            st.markdown(f"**{t('como_se_calculan')}**")
            st.markdown(
                t("criterios_explicacion") + "\n\n"
                f"- {t('hots_desc')}\n"
                f"- {t('colds_desc')}\n"
                f"- {t('equilibrado_desc')}\n"
                f"- {t('aleatorio_desc')}"
            )

            separador_verde()

            st.caption(t("no_afiliado"))
        else:
            st.markdown(t("no_hay_sorteos"))

    separador_verde()

    # --- Inicialización de n_combs ---
    if "n_combs" not in st.session_state:
        st.session_state["n_combs"] = 2

    # --- Fila: "Criterios de generación" + slider ---
    col_titulo, col_stepper = st.columns([2.5, 2], vertical_alignment="center")
    with col_titulo:
        st.subheader(t("criterios_generacion"))
    with col_stepper:
        n_combs = st.slider(
            t("n_combs_label"),
            1, 6,
            st.session_state.get("n_combs", 2),
            help=t("n_combs_help"),
            key="slider_n_combs",
        )

        if n_combs != st.session_state.get("n_combs", 2):
            st.session_state["n_combs"] = n_combs
            st.session_state.pop("combinaciones", None)
            st.session_state.pop("criterios_generados", None)
            st.rerun()