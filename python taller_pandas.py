# ================================
# TALLER PANDAS - MOMENTO 2
# Archivo: taller_pandas.py
# ================================

# --------------------------------
# IMPORTAR LIBRERÍAS
# --------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------
# LEER ARCHIVOS CSV
# --------------------------------
# IMPORTANTE:
# Los archivos deben estar en la misma carpeta:
# - ventas.csv
# - cliente.csv

ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("cliente.csv")

print("\n========== DATASET VENTAS ==========")
print(ventas.head())

print("\n========== DATASET CLIENTES ==========")
print(clientes.head())

# --------------------------------
# USAR USECOLS
# --------------------------------
try:
    ventas_cols = pd.read_csv(
        "ventas.csv",
        usecols=["id_cliente", "categoria", "canal", "monto"]
    )

    print("\n========== COLUMNAS ESPECÍFICAS ==========")
    print(ventas_cols.head())

except:
    print("\nNo se pudieron cargar algunas columnas con usecols")

# --------------------------------
# EXPLORAR ESTRUCTURA
# --------------------------------
print("\n========== SHAPE VENTAS ==========")
print(ventas.shape)

print("\n========== INFO VENTAS ==========")
print(ventas.info())

print("\n========== DESCRIBE VENTAS ==========")
print(ventas.describe(include="all"))

# --------------------------------
# ACCESO A COLUMNAS
# --------------------------------
if "categoria" in ventas.columns:
    print("\n========== COLUMNA CATEGORIA ==========")
    print(ventas["categoria"].head())

# --------------------------------
# INDEXACIÓN
# --------------------------------
print("\n========== FILA 0 ==========")
print(ventas.iloc[0])

print("\n========== FILAS 0 A 4 ==========")
print(ventas.iloc[0:5])

# ==========================================
# PARTE 2 - LIMPIEZA DE DATOS
# ==========================================

print("\n========== VALORES NULOS ANTES ==========")
print(ventas.isnull().sum())

# --------------------------------
# LLENAR VALORES NULOS
# --------------------------------
if "monto" in ventas.columns:
    ventas["monto"] = ventas["monto"].fillna(0)

if "categoria" in ventas.columns:
    ventas["categoria"] = ventas["categoria"].fillna("SIN CATEGORIA")

# --------------------------------
# ELIMINAR NULOS
# --------------------------------
ventas = ventas.dropna()

print("\n========== VALORES NULOS DESPUÉS ==========")
print(ventas.isnull().sum())

# --------------------------------
# DUPLICADOS
# --------------------------------
print("\n========== DUPLICADOS ANTES ==========")
print(ventas.duplicated().sum())

ventas = ventas.drop_duplicates()

print("\n========== DUPLICADOS DESPUÉS ==========")
print(ventas.duplicated().sum())

# --------------------------------
# CORRECCIÓN DE TIPOS
# --------------------------------
if "monto" in ventas.columns:
    ventas["monto"] = pd.to_numeric(
        ventas["monto"],
        errors="coerce"
    )

if "salario" in clientes.columns:
    clientes["salario"] = pd.to_numeric(
        clientes["salario"],
        errors="coerce"
    )

if "puntaje" in clientes.columns:
    clientes["puntaje"] = pd.to_numeric(
        clientes["puntaje"],
        errors="coerce"
    )

# --------------------------------
# LIMPIEZA DE TEXTO
# --------------------------------
if "categoria" in ventas.columns:
    ventas["categoria"] = (
        ventas["categoria"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

if "canal" in ventas.columns:
    ventas["canal"] = (
        ventas["canal"]
        .astype(str)
        .str.strip()
        .str.title()
    )

if "metodo_pago" in ventas.columns:
    ventas["metodo_pago"] = (
        ventas["metodo_pago"]
        .astype(str)
        .str.strip()
        .str.title()
    )

# --------------------------------
# FECHAS
# --------------------------------
if "fecha" in ventas.columns:
    ventas["fecha"] = pd.to_datetime(
        ventas["fecha"],
        errors="coerce"
    )

print("\n========== DATOS LIMPIOS ==========")
print(ventas.head())

# ==========================================
# PARTE 3 - TRANSFORMACIÓN Y ANÁLISIS
# ==========================================

# --------------------------------
# LOC E ILOC
# --------------------------------
print("\n========== LOC ==========")

try:
    print(ventas.loc[:, ventas.columns[:3]])
except:
    print("Error usando LOC")

print("\n========== ILOC ==========")

try:
    print(ventas.iloc[0:3, 0:3])
except:
    print("Error usando ILOC")

# --------------------------------
# GROUPBY
# --------------------------------
if "categoria" in ventas.columns and "monto" in ventas.columns:

    print("\n========== INGRESOS POR CATEGORÍA ==========")

    ingresos_categoria = ventas.groupby(
        "categoria"
    )["monto"].sum()

    print(ingresos_categoria)

# --------------------------------
# SPLIT Y COMBINE
# --------------------------------
if "canal" in ventas.columns:

    canales = ventas["canal"].unique()

    if len(canales) >= 2:

        ventas_1 = ventas[ventas["canal"] == canales[0]]
        ventas_2 = ventas[ventas["canal"] == canales[1]]

        ventas_combinadas = pd.concat(
            [ventas_1, ventas_2]
        )

        print("\n========== CONCAT ==========")
        print(ventas_combinadas.head())

# --------------------------------
# MERGE
# --------------------------------
# Verificar columna id_cliente

if (
    "id_cliente" in ventas.columns
    and "id_cliente" in clientes.columns
):

    datos = pd.merge(
        ventas,
        clientes,
        on="id_cliente",
        how="inner"
    )

    print("\n========== MERGE ==========")
    print(datos.head())

else:
    print("\nNo existe la columna id_cliente en ambos archivos")
    datos = ventas.copy()

# ==========================================
# PARTE 4 - VISUALIZACIÓN
# ==========================================

sns.set()

# --------------------------------
# GRÁFICO 1
# Ventas por categoría
# --------------------------------
if "categoria" in ventas.columns and "monto" in ventas.columns:

    plt.figure(figsize=(10, 5))

    ingresos_categoria.plot(kind="bar")

    plt.title("Ventas por Categoría")
    plt.xlabel("Categoría")
    plt.ylabel("Ingresos")

    plt.tight_layout()
    plt.savefig("grafico_categoria.png")

    plt.show()

# --------------------------------
# GRÁFICO 2
# Método de pago
# --------------------------------
if "metodo_pago" in ventas.columns:

    plt.figure(figsize=(8, 5))

    ventas["metodo_pago"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Método de Pago")
    plt.ylabel("")

    plt.tight_layout()
    plt.savefig("grafico_metodo_pago.png")

    plt.show()

# --------------------------------
# GRÁFICO 3
# Relación salario vs puntaje
# --------------------------------
if (
    "salario" in datos.columns
    and "puntaje" in datos.columns
):

    plt.figure(figsize=(8, 5))

    sns.scatterplot(
        data=datos,
        x="salario",
        y="puntaje"
    )

    plt.title("Salario vs Puntaje")

    plt.tight_layout()
    plt.savefig("grafico_salario_puntaje.png")

    plt.show()

# ==========================================
# PARTE 5 - DESAFÍO FINAL
# ==========================================

print("\n========== RESPUESTAS ==========")

# --------------------------------
# 1. Categoría con más ingresos
# --------------------------------
if "categoria" in ventas.columns and "monto" in ventas.columns:

    top_categoria = (
        ventas.groupby("categoria")["monto"]
        .sum()
        .idxmax()
    )

    print(f"\n1. Categoría con más ingresos: {top_categoria}")

# --------------------------------
# 2. Canal que vende más
# --------------------------------
if "canal" in ventas.columns and "monto" in ventas.columns:

    canal_top = (
        ventas.groupby("canal")["monto"]
        .sum()
        .idxmax()
    )

    print(f"\n2. Canal que vende más: {canal_top}")

# --------------------------------
# 3. Clientes con mayor salario compran más
# --------------------------------
if (
    "salario" in datos.columns
    and "monto" in datos.columns
):

    correlacion = datos["salario"].corr(
        datos["monto"]
    )

    print(
        f"\n3. Correlación salario vs compras: {correlacion}"
    )

# --------------------------------
# 4. Método de pago más usado
# --------------------------------
if "metodo_pago" in ventas.columns:

    metodo_top = (
        ventas["metodo_pago"]
        .value_counts()
        .idxmax()
    )

    print(
        f"\n4. Método de pago más usado: {metodo_top}"
    )

# --------------------------------
# 5. Top 5 clientes con más compras
# --------------------------------
if (
    "id_cliente" in ventas.columns
    and "monto" in ventas.columns
):

    top_clientes = (
        ventas.groupby("id_cliente")["monto"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print("\n5. TOP 5 CLIENTES")
    print(top_clientes)

print("\n========== FIN DEL TALLER ==========")