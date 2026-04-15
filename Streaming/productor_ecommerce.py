import time, json, random
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

print("Simulando tráfico de usuarios en vivo...")
while True:
    datos = {
        "user_id": f"user_{random.randint(1000, 9999)}",
        "categoria": random.choice(['Electronica', 'Ropa', 'Hogar', 'Deportes', 'Libros']),
        "accion": random.choices(['view', 'add_to_cart', 'purchase'], weights=[70, 20, 10])[0],
        "valor": round(random.uniform(10, 1000), 2),
        "timestamp": int(time.time())
    }
    producer.send('ecommerce_events', value=datos)
    print(f"Evento: {datos['user_id']} -> {datos['accion']} en {datos['categoria']}")
    time.sleep(0.5) # Genera 2 eventos por segundo
