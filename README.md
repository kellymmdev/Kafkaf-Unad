# Analisis de Actividad E-commerce en Entornos Big Data

Este proyecto implementa una arquitectura de procesamiento de datos distribuida para el analisis del comportamiento de usuarios en una plataforma de comercio electronico. La solucion utiliza un enfoque de Arquitectura Lambda para integrar el analisis de datos historicos con el procesamiento de eventos en tiempo real.

## Definicion del Problema
El sistema aborda la necesidad de procesar grandes volumenes de logs generados por usuarios (vistas de productos, adiciones al carrito y transacciones) para optimizar la toma de decisiones en tiempo real. El objetivo es identificar que categorias de productos presentan mayor actividad para ajustar estrategias de marketing e inventario de manera dinamica. La falta de este analisis inmediato conlleva a la perdida de oportunidades de venta y una gestion ineficiente del stock.

## Enfoque Tecnico (Arquitectura Lambda)
Se han desarrollado dos componentes principales para la gestion de datos:

1. **Capa de Batch (Historica):** Procesamiento de datasets masivos almacenados en formato CSV para determinar la rentabilidad y el volumen de ventas por categoria a largo plazo mediante Spark SQL.
2. **Capa de Velocidad (Streaming):** Ingestion de eventos mediante Apache Kafka y procesamiento mediante Spark Structured Streaming para monitorear el flujo de actividad en ventanas de tiempo de un minuto, permitiendo una reaccion inmediata ante tendencias.



## Tecnologias Utilizadas
* **Apache Spark:** PySpark SQL & Structured Streaming.
* **Apache Kafka:** Gestion de mensajeria y flujo de eventos.
* **Python 3.x:** Logica de generacion y simulacion de datos.
* **SQL:** Agregaciones distribuidas.

## Estructura del Proyecto
* `Batch/`: Scripts para la generacion y analisis de datasets historicos.
* `Streaming/`: Scripts para el flujo de datos en vivo (Productor y Consumidor).

## Instrucciones de Configuracion y Ejecucion

### 1. Ingestion de Datos (Infraestructura Kafka)
Es requisito indispensable contar con los servicios de Kafka y Zookeeper operativos:
```bash
# Iniciar Zookeeper
zookeeper-server-start.sh config/zookeeper.properties

# Iniciar Servidor Kafka
kafka-server-start.sh config/server.properties

# Crear topico de eventos
kafka-topics.sh --create --topic ecommerce_events --bootstrap-server localhost:9092