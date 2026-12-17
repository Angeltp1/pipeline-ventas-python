# Pipeline de ventas en Python: de CSV a KPI y Parquet

Pipeline ETL en Python y pandas que lee un registro de ventas en CSV, valida su estructura, calcula el importe de cada venta y los KPI principales, resume las ventas por categoría y guarda el resultado en formato Parquet para análisis posteriores.

Proyecto del **Máster en Data Science, Big Data & Business Analytics** (calificación: 9,5).

## Qué hace

1. **Extracción:** lee `ventas.csv` con gestión de errores si el archivo no existe.
2. **Validación:** comprueba que están las columnas obligatorias (`fecha`, `producto`, `categoria`, `unidades`, `precio_unitario`).
3. **Transformación:**
   - Calcula `importe = unidades × precio_unitario` como nueva columna.
   - Obtiene la facturación total, el ticket medio por venta y las unidades vendidas.
   - Agrupa unidades e importe por categoría.
   - Permite consultar una categoría de forma interactiva.
4. **Carga:** exporta los datos procesados a `ventas_procesadas.parquet` y los vuelve a leer para comprobarlos.

## Resultados con los datos de ejemplo

Los datos de `ventas.csv` son simulados: 20 ventas de octubre de 2026 en dos categorías.

| Indicador | Valor |
|---|---|
| Facturación total | 3.527 € |
| Ticket medio por venta | 176,35 € |
| Unidades vendidas | 54 |
| Informática | 2.661 € (25 uds.) |
| Oficina | 866 € (29 uds.) |

## Estructura

```
├── main.py        # Orquesta el flujo completo
├── lectura.py     # Lectura de CSV/Parquet, conversión y validación de columnas
├── calculo.py     # Importes, KPI, agregación y consultas
├── ventas.csv     # Datos de ejemplo
└── requirements.txt
```

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
python main.py
```

El programa pregunta qué categoría consultar (`informatica` u `oficina`).

## Tecnologías

Python 3 · pandas · pyarrow (Apache Parquet) · pathlib

## Decisiones de diseño

- **Código modular:** lectura, cálculo y orquestación en archivos separados.
- **Funciones reutilizables:** `calcular_total` sirve tanto para importes como para unidades.
- **Filtrado vectorial con pandas** en lugar de condicionales para las consultas.
- **Datos normalizados:** categorías sin tildes y entrada en minúsculas para evitar errores del usuario.
- **Desarrollo asistido por IA:** se usó Gemini para depurar y refactorizar, y su uso está documentado.
