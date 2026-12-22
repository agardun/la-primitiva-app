# primitiva/secciones/footer.py
# Footer de la app: aviso de juego responsable, copyright y contacto.

import streamlit as st
from datetime import datetime

from primitiva.secciones import separador_verde
from primitiva.textos import t, t_format

def render():
    separador_verde()

    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

    year = datetime.now().year

    st.markdown(
        (
            "<div style='text-align:center; font-size:0.85rem; line-height:1.6;'>"
            "<p style='margin:0; color:#666;'>"
            f"{t_format('copyright', year=year)} · "
            f"<a href='mailto:tu-email@ejemplo.com' style='color:#2C5F8A;'>{t('contacto')}</a><br>"
            "🍀 "
            f"<a href='https://eurom-generator.streamlit.app' style='color:#2C5F8A;' target='_blank'>Euromillones</a>"
            "</p>"
            "</div>"
        ),
        unsafe_allow_html=True,
    )