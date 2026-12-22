# app_primitiva.py
# App Streamlit de LA PRIMITIVA: orquestador que llama a las secciones.

import time
import streamlit as st

from db import get_supabase, leer_todos_los_sorteos
from primitiva.frecuencias import calcular_frecuencias, calcular_percentiles
from primitiva.secciones import separador_verde
from primitiva.secciones import cabecera, generador, consulta, footer
from primitiva.textos import t
from neonui import set_page_background

# --- Configuración de la página (primera llamada a Streamlit) ---
st.set_page_config(
    page_title="La Primitiva | Generador de Combinaciones",
    page_icon="🍀",
)

# --- CSS global ---
st.html(
    """
    <style>

    [data-testid="stAppViewContainer"] {
        background-color: #FFFDE7 !important;
        background-image: radial-gradient(#F3F0E7 0.9px, transparent 0.5px) !important;
        background-size: 20px 20px !important;
    }

    /* Selectboxes más pequeños */
    div[data-testid="stSelectbox"] div[data-baseweb="select"] {
        font-size: 0.85rem !important;
    }
    /* Botones verdes (secundarios) */
    button[kind="secondary"] {
        background-color: #E8F5E9 !important;
        border-color: #81C784 !important;
        color: #1A3A5C !important;
        font-weight: 600;
    }
    button[kind="secondary"]:hover {
        background-color: #81C784 !important;
        border-color: #66BB6A !important;
    }

    header[data-testid="stHeader"] {
        display: none !important;
    }
    div[data-testid="manage-app-button"] {
        display: none !important;
    }    
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Aviso de juego responsable (al final, con overlay) ---
# (lo ponemos al final, después de renderizar toda la app)

# --- Conexión y datos ---
supabase = get_supabase()
sorteos = leer_todos_los_sorteos(supabase)

freq_nums, freq_comp, freq_reint = calcular_frecuencias(sorteos)
perc_nums = calcular_percentiles(freq_nums)
perc_comp = calcular_percentiles(freq_comp)
perc_reint = calcular_percentiles(freq_reint)

# --- Secciones ---
cabecera.render(sorteos)
separador_verde()
generador.render(sorteos, freq_nums, freq_comp, freq_reint,
                 perc_nums, perc_comp, perc_reint)
separador_verde()
consulta.render(supabase)
footer.render()

# --- Aviso de juego responsable (overlay al cargar) ---
if not st.session_state.get("aviso_mostrado", False):
    st.markdown(
        f"""
        <div style='position:fixed; top:0; left:0; width:100%; height:100%;
        background:rgba(0,0,0,0.6); z-index:9999; display:flex;
        align-items:center; justify-content:center;'>
            <div style='background:#FFE0B2; padding:32px 48px; border-radius:12px;
            border:3px solid #C62828; font-size:1.1rem; font-weight:bold;
            color:#E65100; text-align:center; max-width:600px; line-height:1.6;
            box-shadow:0 4px 20px rgba(0,0,0,0.3);'>
                {t('aviso_responsable')}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    time.sleep(5)
    st.session_state["aviso_mostrado"] = True
    st.rerun()