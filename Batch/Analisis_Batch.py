from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, sum, round as spark_round

spark = SparkSession.builder.appName("BatchEcommerce").getOrCreate()

# 1. Cargar datos
df = spark.read.csv("ecommerce_historico.csv", header=True, inferSchema=True)

# 2. Limpieza: Filtrar solo las compras ('purchase') para análisis de ingresos
compras_df = df.filter(col("accion") == "purchase")

# 3. Análisis: Ingresos totales por categoría
ingresos = compras_df.groupBy("categoria").agg(
    spark_round(sum("valor"), 2).alias("total_ventas"),
    count("accion").alias("num_compras")
).orderBy(col("total_ventas").desc())

# 4. Visualización en Consola
print("\n" + "="*50)
print("      REPORTE DE VENTAS POR CATEGORÍA (BATCH)")
print("="*50)
ingresos.show()

# Gráfico ASCII para el video
print("RANKING DE INGRESOS (Visualización):")
rows = ingresos.collect()
max_val = max([row['total_ventas'] for row in rows])
for row in rows:
    bar = "█" * int((row['total_ventas'] / max_val) * 30)
    print(f"{row['categoria']:12} | {bar} ${row['total_ventas']}")

spark.stop()
