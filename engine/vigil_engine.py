import time
import json
import os
import math
from datetime import datetime

class VigilEngine:
    """Core risk engine for Vigil360. Processes streams and fuses risk."""
    
    BUS_PATH = "data/transaction_bus.jsonl"
    ALERTS_PATH = "data/alerts.jsonl"
    ENRICHED_PATH = "data/enriched_transactions.jsonl"
    
    COMPLIANCE_THRESHOLD = 0.6
    
    def __init__(self):
        self.processed_offsets = 0
        self.entity_states = {} # Simple in-memory entity risk cache
        
        if os.path.exists(self.ALERTS_PATH): os.remove(self.ALERTS_PATH)
        if os.path.exists(self.ENRICHED_PATH): os.remove(self.ENRICHED_PATH)

    def extract_features(self, txn):
        # Mock feature extraction: Logic for "Velocity"
        # In a real system, Pathway would handle this statefully
        return {
            "is_high_amount": txn["amount"] > 10000,
            "is_transfer": txn["type"] == "TRANSFER"
        }

    def predict_risk(self, features):
        # Mock ML Model scores (CatBoost + Isolation Forest)
        supervised_score = 0.8 if features["is_high_amount"] else 0.1
        anomaly_score = 0.7 if features["is_transfer"] else 0.05
        return supervised_score, anomaly_score

    def fuse_risk(self, s, a, entity_id):
        # Bayesian Fusion Logic as per Design Doc
        alpha = 0.7
        # Get prior risk from entity state
        prior = self.entity_states.get(entity_id, {"score": 0.1, "last_update": time.time()})
        
        # Temporal Decay
        decay_constant = 0.01
        dt = time.time() - prior["last_update"]
        decayed_prior = prior["score"] * math.exp(-decay_constant * dt)
        
        # New Evidence
        new_evidence = (alpha * s) + ((1 - alpha) * a)
        
        # Final Risk
        final_risk = (new_evidence * (1 + decayed_prior)) / 2.0
        confidence = 1.0 - abs(s - a)
        
        # Update Entity State
        self.entity_states[entity_id] = {
            "score": final_risk,
            "last_update": time.time()
        }
        
        return final_risk, confidence

    def process_transaction(self, txn):
        features = self.extract_features(txn)
        s, a = self.predict_risk(features)
        risk, conf = self.fuse_risk(s, a, txn["nameOrig"])
        
        enriched_txn = {
            **txn,
            "risk_score": round(risk, 4),
            "confidence": round(conf, 4),
            "is_alert": risk > self.COMPLIANCE_THRESHOLD
        }
        
        # Write to Enriched Stream
        with open(self.ENRICHED_PATH, "a") as f:
            f.write(json.dumps(enriched_txn) + "\n")
            
        if enriched_txn["is_alert"]:
            print(f"🚨 ALERT: High Risk Detected ({risk}) for {txn['nameOrig']}")
            with open(self.ALERTS_PATH, "a") as f:
                f.write(json.dumps(enriched_txn) + "\n")
                
        return enriched_txn

    def run(self):
        print("Vigil Engine listening for transactions...")
        while True:
            if not os.path.exists(self.BUS_PATH):
                time.sleep(1)
                continue
                
            # Optimized line-by-line reading to prevent memory bloat
            with open(self.BUS_PATH, "r") as f:
                # Fast-forward to processed offset
                for _ in range(self.processed_offsets):
                    next(f, None)
                
                # Process only new lines
                for line in f:
                    try:
                        txn = json.loads(line)
                        self.process_transaction(txn)
                        self.processed_offsets += 1
                    except json.JSONDecodeError:
                        continue
            
            time.sleep(0.2) # Faster polling for better real-time feel

if __name__ == "__main__":
    engine = VigilEngine()
    engine.run()
