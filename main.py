from calculo import calcular_media, calcular_total, calcular_importes, agrupar, consulta
from lectura import ruta_archivo, lectura_csv, lectura_parquet, csv_to_parquet, validar_columnas

def ejecutar():

    ruta = ruta_archivo("ventas.csv")
    datos = lectura_csv(ruta)
    if datos is None:
        return

    if not validar_columnas(datos):
        return

    datos = calcular_importes(datos)

    print(datos)

    media = calcular_media(datos["importe"])
    total = calcular_total(datos["importe"])
    unidades = calcular_total(datos["unidades"])
    print("")
    print(f'El importe total de las ventas es de {total}€.')
    print(f'El importe medio de las ventas es de {media}€.')
    print(f'El número de unidades vendidas es: {unidades}.')
    print("")

    agrupado = agrupar(datos)

    print("Ventas agrupadas por categoría:")
    print(agrupado)
    print("")

    consultar = input("De qué categoría te interesa conocer los datos? \n informatica o oficina?").strip().lower()
    consultado = consulta(datos, consultar)
    print(consultado)
    print("")

    ruta_parquet = ruta_archivo("ventas_procesadas.parquet")
    csv_to_parquet(datos, ruta_parquet)
    print("Las 5 primeras filas del archivo Parquet:")
    lectura_par = lectura_parquet(ruta_parquet)
    print(lectura_par.head())

if __name__ == "__main__":
    ejecutar()
