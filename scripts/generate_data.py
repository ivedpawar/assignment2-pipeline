import pandas as pd
import random
from datetime import datetime

data = []

for i in range(100):
    data.append({
        "id": i,
        "name": f"user_{i}",
        "age": random.randint(18, 60),
        "salary": random.randint(30000, 100000),
        "timestamp": datetime.now()
    })

df = pd.DataFrame(data)

df.to_csv("/scripts/data.csv", index=False)

print("Data generated successfully")