import pandas as pd
from pathlib import Path

def ruta_archivo(archivo):
    return Path(__file__).resolve().parent / archivo

def lectura_csv(ruta):
    try:
        return pd.read_csv(ruta)
    except FileNotFoundError:
        print(f"Error: no se encuentra el archivo {ruta}")
        return None

def lectura_parquet(ruta):
    return pd.read_parquet(ruta)

def csv_to_parquet(archivo,ruta):
    cambio = archivo.to_parquet(ruta, index=False)
    return cambio

def validar_columnas(datos):
    obligatorias = ["fecha","unidades","precio_unitario","producto","categoria"]
    faltan = [columna for columna in obligatorias if columna not in datos.columns]
    if faltan:
        print(f'Faltan las siguientes columnas en el archivo: {faltan}')
        return False
    return True
