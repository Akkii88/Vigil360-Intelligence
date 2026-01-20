# 🛡️ Vigil360: Financial Crime Intelligence

Welcome to **Vigil360**—a research-grade, end-to-end prototype designed to tackle modern financial crime with sub-second precision and agentic reasoning. 

In an era of high-velocity digital transactions, traditional batch-based systems are no longer enough. Vigil360 is built for the **streaming future**, fusing real-time risk scores with automated AI investigations to provide a 360-degree view of compliance.

![Main Dashboard](assets/dashboard_main.png)

---

## 🚀 The Vision
Vigil360 isn't just a dashboard; it's a **Compliance Operating System**. It solves the "Alert Fatigue" problem by delegating the first round of deep-dive investigation to specialized AI agents, allowing human investigators to focus on truly complex threats.

### Key Highlights:
- **Streaming Multi-Modal Fusion**: Merges behavioral anomalies, KYC flags, and transfer patterns in real-time.
- **Agentic AI Layer**: Automatically queries mock GDELT (Adverse Media) and OFAC (Sanctions) data for every high-risk alert.
- **Regulatory-First Design**: Built with auditability and transparency at its core, moving away from "Black Box" detection to "Explained Reasoning."

---

## 🧩 System Architecture

Vigil360 is composed of four primary synchronized pillars:

```mermaid
graph TD
    A[Simulator: Transaction Streamer] -->|JSONL Stream| B(Risk Fusion Engine)
    B -->|Enriched Data| C{Dashboard: Real-Time UI}
    B -->|High-Risk Alerts| D[Investigative Agents]
    D -->|Entity Context| C
    
    subgraph "The Intelligence Loop"
    B
    D
    end
```

### 1. The Backbone (Simulator)
Generates high-fidelity synthetic transactions, simulating both normal banking behavior and subtle fraud patterns (e.g., rapid transfers, large unusual amounts).

### 2. The Brain (Risk Fusion Engine)
Processes incoming traffic using a **Bayesian Fusion** approach. It combines:
- **Supervised Scores**: Trained on historical fraud patterns.
- **Unsupervised Scores**: Detecting anomalies in transaction velocity and amount.
- **Temporal Decay**: Accounting for the freshness of an entity's risk history.

### 3. The Eyes (Dashboard)
A premium, light-themed Streamlit interface. It provides:
- **Live Transaction Backbone**: A real-time feed of every event and its associated risk.
- **Temporal Risk Variance**: An interactive **Altair area chart** showing the network's risk pulse.
- **Investigation Roots**: Expandable agent reports for flagged entities.

### 4. The Investigators (Reasoning Agents)
When a transaction crosses the **Compliance Threshold**, these agents spring into action, simulating deep-web lookups and sanctions checks to provide immediate context.

---

## 📈 Real-Time Risk Monitoring
The system monitors risk variance with sub-second precision, highlighting peaks and threshold breaches.

![Risk Graph](assets/risk_graph.png)

---

## 🛠️ Quick Start

### Prerequisites
- Python 3.9+
- `pip install streamlit pandas altair`

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Vigil360-Intelligence.git
   cd Vigil360-Intelligence
   ```

2. Launch the Orchestrator:
   ```bash
   chmod +x run_vigil360.sh
   ./run_vigil360.sh
   ```

3. View the Intelligence:
   Navigate to `http://localhost:8501`.

---

## 📜 Regulatory Defense & Ethics
Vigil360 is designed for **Regulator Defensibility**:
- **Transparency**: Every risk score is a fusion of observable features, not a hidden weight.
- **No PII**: The system is designed to work with synthetic IDs or Zero-Knowledge Proofs, ensuring privacy by design.
- **Auditability**: Every decision and agent reasoning step is logged in structured JSONL for post-mortem review.

---

## 🏗️ Technologies Used
- **Logic**: Python, Pandas
- **Visualization**: Streamlit, Altair (Vega-Lite)
- **Data Architecture**: Streaming JSONL (Ready for Kafka/Pathway integration)
- **Styling**: Premium Vanilla CSS

---
*Developed with ❤️ as a research-grade prototype for the future of Financial Intelligence.*
