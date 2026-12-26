"""
Despierta (si está dormida) una app de Streamlit Community Cloud.

- Detecta la pantalla de suspensión ("Yes, get this app back up!").
- Si está dormida, hace clic y espera a que arranque.
- Reintenta hasta MAX_RETRIES veces con backoff.
- Sale con código 0 si la app queda operativa, 1 si no.

Uso:
    APP_URL=https://mi-app.streamlit.app python scripts/keep_awake.py
"""

import os
import sys
import time
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout

# --- Configuración ---
APP_URL = os.environ.get("APP_URL")
if not APP_URL:
    print("ERROR: falta la variable de entorno APP_URL", file=sys.stderr)
    sys.exit(2)

MAX_RETRIES = 3
RETRY_BACKOFF_S = 60          # espera entre reintentos (crece linealmente)
NAV_TIMEOUT_MS = 60_000       # timeout de navegación inicial
BOOT_TIMEOUT_MS = 90_000      # timeout esperando que arranque tras el clic
POST_CLICK_SETTLE_S = 5       # margen tras el clic antes de verificar

SLEEP_BUTTON_TEXTS = [
    "Yes, get this app back up",
    "Yes, get this app back up!",
]
ERROR_MARKERS = [
    "Streamlit error",
    "There was an error running the app",
    "ModuleNotFoundError",
]


def is_streamlit_running(page) -> bool:
    """Espera a que la app de Streamlit monte contenido real (no solo el shell)."""
    fallback_texts = ["LA PRIMITIVA", "Primitiva", "Combinaciones", "Reintegro"]

    # Espera hasta 30s a que aparezca algún texto de la app
    for text in fallback_texts:
        try:
            page.get_by_text(text, exact=False).first.wait_for(timeout=30_000)
            return True
        except PWTimeout:
            continue

    # Si no aparece texto, al menos espera a que exista algún widget de Streamlit
    try:
        page.wait_for_selector("[data-testid]", timeout=10_000)
        return True
    except PWTimeout:
        return False

def detect_sleep_screen(page) -> bool:
    """Devuelve True si aparece la pantalla de suspensión de Streamlit."""
    for text in SLEEP_BUTTON_TEXTS:
        try:
            page.get_by_text(text, exact=False).first.wait_for(timeout=2_000)
            return True
        except PWTimeout:
            continue
    return False

def click_wake_button(page):
    """Hace clic en el botón de despertar."""
    for text in SLEEP_BUTTON_TEXTS:
        try:
            btn = page.get_by_text(text, exact=False).first
            btn.click()
            print(f"  → Clic en '{text}'")
            return True
        except PWTimeout:
            continue
    return False

def has_error_page(page) -> bool:
    """Detecta páginas de error de Streamlit."""
    try:
        content = page.content()
    except Exception:
        return False
    return any(marker in content for marker in ERROR_MARKERS)

def attempt_wake(page) -> None:
    """Un intento completo: navegar, detectar, despertar, verificar."""
    print(f"→ Navegando a {APP_URL}")
    page.goto(APP_URL, wait_until="domcontentloaded", timeout=NAV_TIMEOUT_MS)
    time.sleep(5)  # margen para que Streamlit monte el DOM

    if detect_sleep_screen(page):
        print("  → App DORMIDA. Despertando...")
        if not click_wake_button(page):
            raise RuntimeError("No se encontró el botón de despertar")
        time.sleep(POST_CLICK_SETTLE_S)
        time.sleep(10)  # margen para que Streamlit arranque tras el clic
    else:
        print("  → App ya ACTIVA.")

    if has_error_page(page):
        raise RuntimeError("La app muestra una página de error")

    if not is_streamlit_running(page):
        raise RuntimeError("La app no parece haber montado el contenedor de Streamlit")

    print("  → Verificación OK: app operativa.")

def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 900},
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
            ),
        )
        page = context.new_page()

        last_err = None
        for attempt in range(1, MAX_RETRIES + 1):
            print(f"\n=== Intento {attempt}/{MAX_RETRIES} ===")
            try:
                attempt_wake(page)
                browser.close()
                print("\nRESULTADO: OK")
                return 0
            except Exception as e:
                last_err = e
                print(f"  ✗ Fallo: {e}", file=sys.stderr)
                if attempt < MAX_RETRIES:
                    wait = RETRY_BACKOFF_S * attempt
                    print(f"  → Reintentando en {wait}s...")
                    time.sleep(wait)

        browser.close()
        print(f"\nRESULTADO: FALLO tras {MAX_RETRIES} intentos. Último error: {last_err}",
              file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())