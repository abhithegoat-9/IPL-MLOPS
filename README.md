# IPL MLOps Project

An end-to-end IPL Match Prediction MLOps project built using Machine Learning, FastAPI, Streamlit, Docker, and MLflow.

## Features

- IPL score/winner prediction
- FastAPI backend API
- Streamlit dashboard frontend
- ML model integration
- Docker support
- MLflow experiment tracking
- End-to-end MLOps pipeline

---

## Tech Stack

- Python
- Scikit-learn
- FastAPI
- Streamlit
- MLflow
- Docker
- Pandas
- NumPy

---

## Project Structure

```bash
ipl-mlops/
│
├── api/                # FastAPI backend
├── dashboard/          # Streamlit frontend
├── data/               # Dataset
├── src/                # Training scripts
├── mlruns/             # MLflow logs
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How to Run

### 1. Clone Repository

```bash
git clone https://github.com/abhithegoat-9/IPL-MLOPS.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start FastAPI Backend

```bash
uvicorn api.main:app --reload
```

### 4. Start Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

---

## API Endpoint

### Prediction Endpoint

```http
POST /predict
```

---

## Future Improvements

- CI/CD pipeline
- Kubernetes deployment
- Cloud deployment
- Model monitoring
- Real-time IPL analytics

---

## Author

Abhishek
