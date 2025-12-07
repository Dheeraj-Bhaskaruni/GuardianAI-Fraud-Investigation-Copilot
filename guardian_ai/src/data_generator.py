import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import uuid

def generate_synthetic_data(num_samples=1000):
    print(f"Generating {num_samples} synthetic transactions...")
    
    categories = ['Electronics', 'Grocery', 'Travel', 'Dining', 'Fashion']
    devices = ['Mobile', 'Desktop', 'Tablet']
    locations = ['NY', 'CA', 'TX', 'FL', 'IL', 'WA']
    
    data = []
    start_date = datetime.now() - timedelta(days=30)
    
    for _ in range(num_samples):
        is_fraud = np.random.choice([0, 1], p=[0.95, 0.05])
        
        # Fraud patterns: Higher amount, specific locations/devices
        if is_fraud:
            amount = np.random.uniform(500, 5000)
            cat = np.random.choice(categories, p=[0.5, 0.1, 0.2, 0.1, 0.1]) # High risk categories
        else:
            amount = np.random.uniform(10, 500)
            cat = np.random.choice(categories)
            
        timestamp = start_date + timedelta(minutes=random.randint(0, 30*24*60))
        
        record = {
            "transaction_id": str(uuid.uuid4()),
            "user_id": f"user_{random.randint(1, 100)}",
            "age": random.randint(18, 80),
            "amount": round(amount, 2),
            "merchant_category": cat,
            "device_type": np.random.choice(devices),
            "location": np.random.choice(locations),
            "timestamp": timestamp.isoformat(),
            "is_fraud": is_fraud
        }
        data.append(record)
        
    df = pd.DataFrame(data)
    output_path = "guardian_ai/data/raw/transactions.csv"
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
    return df

if __name__ == "__main__":
    generate_synthetic_data()
