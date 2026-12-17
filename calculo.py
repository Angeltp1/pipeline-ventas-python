def calcular_total(importe):
    return sum(importe)

def calcular_media(importe):
    if len(importe) == 0:
        return 0
    return calcular_total(importe)/len(importe)

def calcular_importes(datos):
    datos["importe"] = datos["unidades"] * datos["precio_unitario"]
    return datos

def agrupar(base):
    agrupado = base.groupby("categoria")[["unidades", "importe"]].sum()
    return agrupado

def consulta(dat, consultar):
    resultado = dat[dat["categoria"].str.lower() == consultar]
    if resultado.empty:
        print(f"No se encontraron ventas para la categoría {consultar}")
    return resultado
