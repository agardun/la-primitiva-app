# 🍀 LA PRIMITIVA

Generador de combinaciones de La Primitiva basado en el histórico de sorteos. Aplicación web con criterios estadísticos (Hots, Colds, Equilibrado y Aleatorio), en español.

**Demo:** [https://la-primitiva-generador.streamlit.app](https://la-primitiva-generador.streamlit.app) *(pendiente de desplegar)*

## ✨ Características

- **4 criterios de generación:**
  - 🔥 **Hots:** prioriza los números, complementario y reintegro más frecuentes del histórico (con pares/ternas de afinidad estadística en los números).
  - ❄️ **Colds:** prioriza los menos frecuentes.
  - ⚖️ **Equilibrado:** mezcla de Hots y Colds (3+3 en números, 50/50 en complementario y reintegro).
  - 🎲 **Aleatorio puro:** sin criterio estadístico.
- **Consulta del histórico:** por número de sorteos o por rango de fechas (1985-2026).
- **Filtro σ:** los criterios Hots y Colds usan un umbral de significación estadística (media ± 1.5σ) independiente por bombo.
- **Aviso de juego responsable:** modal al cargar la app.
- **Diseño limpio y coherente:** badges, tarjetas, botones verdes, fondo con patrón.

## 🛠️ Stack

- **Python 3.x**
- **Streamlit** (frontend)
- **Supabase** (PostgreSQL, BBDD remota)
- **python-dotenv** (gestión de secretos en local)

## 🚀 Ejecutar en local

### 1. Clonar el repositorio

```bash
git clone https://github.com/agardun/la-primitiva-app.git
cd la-primitiva-app