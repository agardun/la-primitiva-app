# primitiva/secciones/consulta.py
# Sección de consulta de sorteos de La Primitiva.

import streamlit as st
from datetime import date, timedelta

from db import leer_ultimos_sorteos, leer_sorteos_entre_fechas
from primitiva.textos import t, t_format

def _render_fila(sorteo):
    """Pinta una fila HTML con fecha, números, complementario y reintegro."""
    fecha = sorteo["fecha"]
    nums = sorteo["combinacion"]
    comp = sorteo["complementario"]
    reint = sorteo["reintegro"]

    html = "<div style='display:flex;justify-content:center;margin:4px 0;'>"
    html += "<div style='display:flex;gap:6px;align-items:center;'>"
    html += f"<span style='color:#666;font-size:13px;min-width:100px;font-weight:bold;'>{fecha}</span>"
    for n in nums:
        html += (
            f"<div style='width:36px;height:36px;background:#E8F0FE;"
            f"border:1px solid #4285F4;border-radius:6px;display:flex;"
            f"flex-direction:column;align-items:center;justify-content:center;"
            f"font-weight:bold;color:#1A3A5C;font-size:14px;'>"
            f"<span style='font-size:8px;color:#4285F4;'>🔢</span>{n}</div>"
        )
    # Complementario (verde)
    html += (
        f"<div style='width:36px;height:36px;background:#E8F5E9;"
        f"border:1px solid #81C784;border-radius:6px;display:flex;"
        f"flex-direction:column;align-items:center;justify-content:center;"
        f"font-weight:bold;color:#1B5E20;font-size:14px;'>"
        f"<span style='font-size:8px;color:#81C784;'>➕</span>{comp}</div>"
    )
    # Reintegro (naranja)
    if reint == -1:
        reint_str = "—"
    else:
        reint_str = str(reint)
    html += (
        f"<div style='width:36px;height:36px;background:#FFE0B2;"
        f"border:1px solid #FB8C00;border-radius:6px;display:flex;"
        f"flex-direction:column;align-items:center;justify-content:center;"
        f"font-weight:bold;color:#E65100;font-size:14px;'>"
        f"<span style='font-size:8px;color:#FB8C00;'>💰</span>{reint_str}</div>"
    )
    html += "</div></div>"
    st.markdown(html, unsafe_allow_html=True)

def _render_sorteos(sorteos):
    """Agrupa los sorteos por mes y los pinta en expanders."""
    if not sorteos:
        st.info(t("sin_sorteos"))
        return

    por_mes = {}
    for s in sorteos:
        mes = str(s["fecha"])[:7]
        por_mes.setdefault(mes, []).append(s)

    for mes in sorted(por_mes.keys(), reverse=True):
        st.markdown(f"**{t_format('mes_titulo', mes=mes, n=len(por_mes[mes]))}**")
        with st.container():
            for s in por_mes[mes]:
                _render_fila(s)

def render(supabase):
    with st.expander(t("consultar_sorteos"), expanded=False):
        col_indent, col_main = st.columns([0.5, 9.5])
        with col_main:
            # --- Modo de consulta ---
            modo = st.radio(
                t("modo_consulta"),
                [t("por_numero"), t("por_fechas")],
                horizontal=True,
                key="modo_consulta",
            )

            # --- Input según el modo ---
            if modo == t("por_numero"):
                col_input, col_vacio, _ = st.columns([0.7, 1.3, 1])
                with col_input:
                    n_sorteos = st.number_input(
                        t("n_sorteos_label"),
                        min_value=1, max_value=100, value=10,
                        key="n_sorteos_consulta",
                    )

                if st.button(t("consultar_btn"), key="btn_consultar_num"):
                    sorteos = leer_ultimos_sorteos(supabase, n_sorteos)
                    _render_sorteos(sorteos)
            else:
                hoy = date.today()
                hace_3_meses = hoy - timedelta(days=90)

                # Primer sorteo de La Primitiva en tu histórico (1985-10-17)
                fecha_min_historico = date(1985, 1, 1)

                col_desde, col_hasta, _ = st.columns([1, 1, 1])
                with col_desde:
                    fecha_desde = st.date_input(
                        t("desde"), 
                        value=hace_3_meses,
                        min_value=fecha_min_historico,   
                        max_value=hoy,                           
                        key="fecha_desde",
                    )
                with col_hasta:
                    fecha_hasta = st.date_input(
                        t("hasta"), 
                        value=hoy,
                        min_value=fecha_min_historico,   
                        max_value=hoy,   
                        key="fecha_hasta",
                    )

                if st.button(t("consultar_btn"), key="btn_consultar_fechas"):
                    if fecha_desde > fecha_hasta:
                        st.error(t("error_fechas"))
                    else:
                        sorteos = leer_sorteos_entre_fechas(supabase, fecha_desde, fecha_hasta)
                        if not sorteos:
                            st.info(t("sin_sorteos_rango"))
                        else:
                            _render_sorteos(sorteos)