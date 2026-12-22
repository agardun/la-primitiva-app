# update_primitiva.py
# Actualización del histórico de La Primitiva desde un CSV local.
# El usuario selecciona el CSV con un diálogo de Windows, y se insertan
# solo los sorteos que no están ya en Supabase.

import csv
from datetime import datetime
from tkinter import Tk, filedialog

from db import get_supabase_secret

def seleccionar_csv():
    """Abre un diálogo de Windows para seleccionar el CSV."""
    root = Tk()
    root.withdraw()  # oculta la ventana principal
    root.attributes('-topmost', True)  # pone el diálogo encima
    archivo = filedialog.askopenfilename(
        title="Selecciona el CSV de La Primitiva",
        filetypes=[("CSV", "*.csv"), ("Todos", "*.*")],
    )
    root.destroy()
    return archivo

def leer_sorteos(archivo):
    """Lee el CSV y devuelve una lista de dicts."""
    sorteos = []
    with open(archivo, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # ← salta la cabecera
        for i, fila in enumerate(reader, start=1):
            try:
                fecha = datetime.strptime(fila[0].strip(), "%d/%m/%Y").date()
                numeros = [int(x) for x in fila[1:7]]
                complementario = int(fila[7])
                reintegro_str = fila[8].strip()
                reintegro = int(reintegro_str) if reintegro_str else -1
                sorteos.append({
                    "fecha": fecha.isoformat(),
                    "combinacion": numeros,
                    "complementario": complementario,
                    "reintegro": reintegro,
                })
            except Exception as e:
                print(f"Error en fila {i}: {e}")
    return sorteos

def obtener_fechas_existentes(supabase):
    """Devuelve un set con las fechas ya presentes en Supabase."""
    fechas = set()
    inicio = 0
    bloque = 1000
    while True:
        respuesta = (
            supabase.table("sorteos_primitiva")
            .select("fecha")
            .range(inicio, inicio + bloque - 1)
            .execute()
        )
        if not respuesta.data:
            break
        fechas.update(s["fecha"] for s in respuesta.data)
        inicio += len(respuesta.data)
    return fechas

def main():
    print("Selecciona el CSV de La Primitiva...")
    archivo = seleccionar_csv()
    if not archivo:
        print("No se ha seleccionado ningún archivo.")
        return

    print(f"Leyendo {archivo}...")
    sorteos = leer_sorteos(archivo)
    print(f"Sorteos leídos: {len(sorteos)}")

    print("Conectando a Supabase...")
    supabase = get_supabase_secret()

    print("Obteniendo fechas existentes...")
    fechas_existentes = obtener_fechas_existentes(supabase)
    print(f"Fechas en Supabase: {len(fechas_existentes)}")

    # Filtrar los sorteos nuevos
    nuevos = [s for s in sorteos if s["fecha"] not in fechas_existentes]
    print(f"Sorteos nuevos: {len(nuevos)}")

    if not nuevos:
        print("No hay sorteos nuevos para insertar.")
        return

    # Insertar en bloques
    bloque = 500
    insertados = 0
    for i in range(0, len(nuevos), bloque):
        lote = nuevos[i:i + bloque]
        supabase.table("sorteos_primitiva").insert(lote).execute()
        insertados += len(lote)
        print(f"Insertados {insertados}/{len(nuevos)}")

    print(f"Total insertados: {insertados}")

if __name__ == "__main__":
    main()
    input("Pulsa Enter para cerrar...")    