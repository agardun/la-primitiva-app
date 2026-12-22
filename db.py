# db.py (Proyecto Primitiva)
# Conexión a Supabase y lectura de sorteos de La Primitiva.

import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

def _get_secreto(nombre: str) -> str:
    """Lee un secreto de os.getenv (.env local) o de st.secrets (Streamlit Cloud)."""
    valor = os.getenv(nombre, "")
    if valor:
        return valor
    try:
        import streamlit as st
        return st.secrets[nombre]
    except Exception:
        return ""

def get_supabase():
    """Crea y devuelve un cliente de Supabase (solo lectura, respeta RLS)."""
    url = _get_secreto("SUPABASE_URL")
    key = _get_secreto("SUPABASE_PUBLISHABLE_KEY")
    if not url or not key:
        raise RuntimeError(
            "Faltan SUPABASE_URL o SUPABASE_PUBLISHABLE_KEY "
            "(en .env local o en st.secrets de Streamlit Cloud)"
        )
    return create_client(url, key)

def get_supabase_secret():
    """Crea y devuelve un cliente de Supabase con la clave secret (escritura, solo local)."""
    url = _get_secreto("SUPABASE_URL")
    key = _get_secreto("SUPABASE_SECRET_KEY")
    if not url or not key:
        raise RuntimeError(
            "Faltan SUPABASE_URL o SUPABASE_SECRET_KEY en el .env"
        )
    return create_client(url, key)

def leer_todos_los_sorteos(supabase, tamaño_bloque=1000):
    """Lee todos los sorteos de La Primitiva con paginación robusta."""
    todos = []
    inicio = 0
    while True:
        respuesta = (
            supabase.table("sorteos_primitiva")
            .select("*")
            .order("fecha")
            .range(inicio, inicio + tamaño_bloque - 1)
            .execute()
        )
        if not respuesta.data:
            break
        todos.extend(respuesta.data)
        inicio += len(respuesta.data)
    return todos

def leer_ultimos_sorteos(supabase, n):
    """Lee los últimos N sorteos (orden descendente por fecha)."""
    respuesta = (
        supabase.table("sorteos_primitiva")
        .select("*")
        .order("fecha", desc=True)
        .limit(n)
        .execute()
    )
    return respuesta.data

def leer_sorteos_entre_fechas(supabase, fecha_desde, fecha_hasta):
    """Lee los sorteos entre dos fechas (ambas inclusive)."""
    respuesta = (
        supabase.table("sorteos_primitiva")
        .select("fecha, combinacion, complementario, reintegro")
        .gte("fecha", fecha_desde.isoformat())
        .lte("fecha", fecha_hasta.isoformat())
        .order("fecha", desc=True)
        .execute()
    )
    return respuesta.data