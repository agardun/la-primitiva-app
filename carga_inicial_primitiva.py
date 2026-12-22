# carga_inicial_primitiva.py
# Carga inicial del histórico de La Primitiva en Supabase.

import csv
from datetime import datetime

from db import get_supabase_secret

ARCHIVOS = [
    "Lotoideas.com - Histórico de Resultados - Primitiva - 1985 a 2012.csv",
    "Lotoideas.com - Histórico de Resultados - Primitiva - 2013 a 202X.csv",
]

TABLA = "sorteos_primitiva"
BLOQUE = 500

def leer_sorteos():
    sorteos = []
    for archivo in ARCHIVOS:
        with open(archivo, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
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
                    print(f"Error en {archivo}, fila {i}: {e}")
    return sorteos

def cargar(supabase, sorteos):
    total = len(sorteos)
    insertados = 0
    for i in range(0, total, BLOQUE):
        lote = sorteos[i:i + BLOQUE]
        supabase.table(TABLA).insert(lote).execute()
        insertados += len(lote)
        print(f"Insertados {insertados}/{total}")
    return insertados

def main():
    print("Leyendo CSVs...")
    sorteos = leer_sorteos()
    print(f"Sorteos leídos: {len(sorteos)}")

    print("Conectando a Supabase...")
    supabase = get_supabase_secret()

    print("Cargando en Supabase...")
    insertados = cargar(supabase, sorteos)
    print(f"Total insertados: {insertados}")

if __name__ == "__main__":
    main()