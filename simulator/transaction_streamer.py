import time
import json
import random
import uuid
import os
from datetime import datetime

class TransactionStreamer:
    """Simulates a real-time transaction stream for Vigil360."""
    
    TYPES = ["PAYMENT", "TRANSFER", "CASH_OUT", "CASH_IN", "DEBIT"]
    BUS_PATH = "data/transaction_bus.jsonl"
    
    def __init__(self, interval=1.0):
        self.interval = interval
        if os.path.exists(self.BUS_PATH):
            os.remove(self.BUS_PATH)
            
    def generate_transaction(self):
        txn_id = str(uuid.uuid4())
        amount = round(random.uniform(10.0, 5000.0), 2)
        txn_type = random.choice(self.TYPES)
        
        # Inject occasional high-risk transactions
        is_fraud_candidate = random.random() < 0.05
        if is_fraud_candidate:
            amount = round(random.uniform(50000.0, 100000.0), 2)
            txn_type = "TRANSFER"
            
        return {
            "step": int(time.time()),
            "type": txn_type,
            "amount": amount,
            "nameOrig": f"C{random.randint(1000, 9999)}",
            "oldbalanceOrg": round(random.uniform(0, 100000), 2),
            "newbalanceOrig": 0,
            "nameDest": f"M{random.randint(1000, 9999)}",
            "oldbalanceDest": round(random.uniform(0, 100000), 2),
            "newbalanceDest": 0,
            "isFraud": 0, # To be predicted
            "timestamp": datetime.now().isoformat()
        }

    def stream(self):
        print(f"Starting transaction stream to {self.BUS_PATH}...")
        while True:
            txn = self.generate_transaction()
            with open(self.BUS_PATH, "a") as f:
                f.write(json.dumps(txn) + "\n")
            
            print(f"Logged Transaction: {txn['nameOrig']} -> {txn['nameDest']} | Amount: {txn['amount']}")
            time.sleep(self.interval)

if __name__ == "__main__":
    streamer = TransactionStreamer(interval=0.5)
    streamer.stream()
