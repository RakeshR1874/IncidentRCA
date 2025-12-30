# IncidentRCA

**Incident Root Cause Analysis System for Microservices**

IncidentRCA is an end-to-end incident root cause analysis (RCA) system designed for distributed microservice environments. The system analyzes historical incident metrics, models service dependencies, and produces ranked, confidence-based root cause insights through an explainable pipeline.

This project focuses on **engineering practicality** rather than academic reproduction, combining backend analytics, a REST API, and an interactive dashboard into a cohesive system.

---

## Key Features

* Root cause ranking for microservice incidents
* Confidence-based scoring for prioritization
* Human-readable explanations for RCA results
* REST API for programmatic access
* Interactive Streamlit dashboard for visualization
* Offline incident replay for reproducible evaluation
* Exportable RCA reports (JSON)

---

## System Architecture

```
Historical Metrics & Incident Data
            ↓
Dependency Graph Construction
            ↓
Correlation & Noise Filtering
            ↓
Root Cause Ranking Engine
            ↓
Confidence Normalization
            ↓
REST API
            ↓
Interactive Dashboard
```

---

## Tech Stack

**Backend**

* Python
* FastAPI
* Scikit-learn
* NumPy, Pandas
* NetworkX
* Loguru

**Frontend**

* Streamlit
* Requests
* Pandas

**Infrastructure**

* Docker
* Apache License 2.0

---

## Project Structure

```
IncidentRCA/
├── api/                  # FastAPI endpoints
├── app/                  # Incident analyzer logic
├── graph/                # Dependency graph construction
├── ranker/               # Root cause ranking algorithms
├── data/                 # Historical incident datasets
├── streamlit_app.py      # Interactive dashboard
├── main.py               # Core pipeline entry point
├── requirements.txt
├── Dockerfile
├── LICENSE
├── NOTICE
└── README.md
```

---

## How It Works

1. **Incident Selection**
   Each case ID corresponds to a recorded historical incident.

2. **Graph Construction**
   Inter-service and infrastructure dependencies are modeled as a graph.

3. **Metric Filtering**
   Correlation-based filters reduce noise and weak signals.

4. **Root Cause Ranking**
   A regression-based ranker estimates the influence of each component.

5. **Confidence Scoring**
   Raw influence scores are normalized into relative confidence percentages.

6. **Result Presentation**
   Ranked root causes are exposed via API and visualized through a dashboard.

---

## Running the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/IncidentRCA.git
cd IncidentRCA
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Backend API

```bash
uvicorn api:app --reload
```

### 5. Launch the Dashboard

```bash
python -m streamlit run streamlit_app.py
```

---

## Dataset Information

The system currently operates on **historical microservice incident datasets** stored locally under the `data/` directory.
Each incident case contains:

* Time-series metrics
* Dependency information
* Incident labels

This approach enables reproducible evaluation and controlled experimentation. In a production environment, the same pipeline can ingest **live metrics** from monitoring platforms such as Prometheus.

---

## Output

For each incident, the system produces:

* Ranked root causes
* Confidence percentages
* Human-readable explanations
* Exportable RCA reports (JSON)

These outputs help engineers prioritize investigation efforts during incidents.

---

## License

This project is licensed under the **Apache License 2.0**.
See the `LICENSE` file for details.

---

## Attribution

This project builds upon general concepts from open-source and academic research in incident root cause analysis and AIOps. The current repository represents an independent engineering implementation and extension released in compliance with the Apache License 2.0.

---

## Disclaimer

IncidentRCA is intended for educational, research, and experimental use. It does not replace production monitoring, alerting, or on-call incident response processes.
