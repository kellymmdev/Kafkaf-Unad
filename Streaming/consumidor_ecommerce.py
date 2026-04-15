from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, window
from pyspark.sql.types import StructType, StructField, StringType, FloatType, TimestampType

schema = StructType([
    StructField("user_id", StringType()),
    StructField("categoria", StringType()),
    StructField("accion", StringType()),
    StructField("valor", FloatType()),
    StructField("timestamp", TimestampType())
])

spark = SparkSession.builder.appName("StreamingEcommerce").getOrCreate()
spark.sparkContext.setLogLevel("WARN")

df = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "ecommerce_events").load()

parsed = df.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")

# Contar acciones por tipo en ventanas de 1 minuto
conteo_acciones = parsed.groupBy(window(col("timestamp"), "1 minute"), "accion").count()

query = conteo_acciones.writeStream.outputMode("complete").format("console").start()
query.awaitTermination()
