import time
import json
import os
import random

class EnrichmentAgent:
    """Mock enrichment agent for Vigil360. Simulates GDELT and OFAC lookups."""
    
    ALERTS_PATH = "data/alerts.jsonl"
    AGENT_PATH = "data/agent_context.jsonl"
    
    def __init__(self):
        self.processed_offsets = 0
        if os.path.exists(self.AGENT_PATH): os.remove(self.AGENT_PATH)

    def enrich(self, alert):
        entity_id = alert["nameOrig"]
        print(f"🕵️ Agent Task: Enriching context for {entity_id}...")
        
        # Simulate real-world lookup latency
        time.sleep(random.uniform(1.0, 3.0))
        
        # Mock Adverse Media Context
        adverse_media = "GDELT: Recent suspicious activity reports linked to shell companies in " + alert["nameDest"]
        
        # Mock Sanctions Context
        sanctions_hit = random.random() < 0.3
        sanctions_context = "OFAC: Potential fuzzy match found on SDN list" if sanctions_hit else "OFAC: No clear match"
        
        context = {
            "entity_id": entity_id,
            "timestamp": time.time(),
            "adverse_media": adverse_media,
            "sanctions": sanctions_context,
            "agent_confidence": round(random.uniform(0.7, 0.95), 2),
            "original_alert": alert["risk_score"]
        }
        
        with open(self.AGENT_PATH, "a") as f:
            f.write(json.dumps(context) + "\n")
            
        print(f"✅ Context Synced for {entity_id}")

    def run(self):
        print("Enrichment Agents standing by...")
        while True:
            if not os.path.exists(self.ALERTS_PATH):
                time.sleep(1)
                continue
                
            with open(self.ALERTS_PATH, "r") as f:
                lines = f.readlines()
                
            if len(lines) > self.processed_offsets:
                new_lines = lines[self.processed_offsets:]
                for line in new_lines:
                    alert = json.loads(line)
                    self.enrich(alert)
                    self.processed_offsets += 1
            
            time.sleep(1)

if __name__ == "__main__":
    agent = EnrichmentAgent()
    agent.run()
