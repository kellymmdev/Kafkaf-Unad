import pandas as pd
import random
from datetime import datetime, timedelta

data = []
categorias = ['Electronica', 'Ropa', 'Hogar', 'Deportes', 'Libros']
acciones = ['view', 'add_to_cart', 'purchase']

for i in range(1500):
    data.append({
        "user_id": f"user_{random.randint(100, 999)}",
        "categoria": random.choice(categorias),
        "accion": random.choice(acciones),
        "valor": round(random.uniform(10, 500), 2),
        "fecha": (datetime(2024, 1, 1) + timedelta(days=random.randint(0, 30))).strftime('%Y-%m-%d')
    })

df = pd.DataFrame(data)
df.to_csv('ecommerce_historico.csv', index=False)
print("Archivo 'ecommerce_historico.csv' generado con 1500 registros.")
