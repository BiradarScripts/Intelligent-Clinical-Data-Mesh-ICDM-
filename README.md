# Intelligent Clinical Data Mesh (ICDM) 🏥

> **An Insight-Driven Architecture for Real-Time Clinical Trial Intelligence**

## 📋 Overview
The **Intelligent Clinical Data Mesh (ICDM)** is a next-generation real-time data architecture designed to unify fragmented clinical trial data (EDC, Safety, Lab, CTMS) into a harmonized "Lakehouse." [cite: 1, 10, 11]

 Traditional clinical workflows are document-centric and reactive, leading to operational blind spots[cite: 5, 6].  This project implements the **ICDM** concept to transform trial oversight from *"Review reports and react"* to *"Continuously sense, interpret, and act"*[cite: 13, 14].

## 🚀 Key Features

### 1. Unified Data Lakehouse
 Transforms data through a linear pipeline[cite: 26]:
*  **Bronze (Raw):** Immutable audit trail of source ingestion[cite: 28].
*  **Silver (Harmonized):** Standardized schema and data cleaning[cite: 28].
*  **Gold (Insight):** Business-ready tables with DQI scoring and AI analytics[cite: 28].

### 2. Data Quality Index (DQI) Engine
 Implements a weighted **0-100 Risk Score** for every site[cite: 35].
**The Formula:**
$$DQI = 0.35S + 0.25I + 0.20C + 0.10T + 0.10K$$
Where:
*  **S (Safety):** 35% Weight (SAEs, AEs) [cite: 37]
*  **I (Integrity):** 25% Weight (Protocol deviations) [cite: 37]
*  **C (Completeness):** 20% Weight (Missing pages/visits) [cite: 37]
*  **T (Timeliness):** 10% Weight (Query delays) [cite: 38]
*  **K (Consistency):** 10% Weight (Lab/Reconciliation issues) [cite: 38]

### 3. Clean Patient Logic
Automated binary classification to track database lock readiness.  A patient is "Clean" (1) only if **ALL** conditions are met[cite: 47, 56]:
* No missing visits.
* No open queries.
* All CRFs verified/signed.
* No safety discrepancies.
* No unresolved reconciliation.

### 4. Agentic AI Layer
 Simulates an AI orchestration layer (conceptually based on LangGraph) with specialized agents[cite: 61]:
*  **Supervisor:** Delegates tasks[cite: 63].
*  **Data Detective:** Answers complex analytical questions[cite: 63].
*  **CRA Co-Pilot:** Drafts site emails and reminders[cite: 64].
*  **Reconciliation Bot:** Resolves lab discrepancies[cite: 63].

---

## 🛠️ Installation

### Prerequisites
* Python 3.8+
* pip

### Setup
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/icdm-clinical-mesh.git](https://github.com/yourusername/icdm-clinical-mesh.git)
    cd icdm-clinical-mesh
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Command Center:**
    ```bash
    streamlit run app.py
    ```

---

## 🖥️ Usage Guide

 The application provides three primary views[cite: 70]:

### 1. Executive Control Tower
*  **Target:** Leadership / Program Managers[cite: 72].
*  **View:** Global DQI Heatmap, Clean Patient Funnel, and High-level Risk metrics[cite: 73].

### 2. Site Risk Monitor
*  **Target:** Clinical Research Associates (CRAs)[cite: 76].
* **View:** **Risk Matrix Graph**.
    *  *X-Axis:* Operational Risk (Timeliness/Completeness)[cite: 78].
    *  *Y-Axis:* Safety Risk (SAEs)[cite: 80].
    *  *Critical:* Top-right quadrant requires immediate intervention[cite: 81].

### 3. Patient Drill-Down
*  **Target:** Data Managers[cite: 83].
* **View:** Detailed patient lists, query status, and specific "Clean" status flags.

---

## 📂 Project Structure

```text
icdm-clinical-mesh/
├── app.py                 # Main Streamlit Dashboard Application
├── logic.py               # Core Algorithms (DQI Formula, Clean Logic)
├── agents.py              # AI Agent Simulation Classes
├── data_gen.py            # Synthetic Clinical Data Generator
├── requirements.txt       # Project Dependencies
└── README.md              # Project Documentation
