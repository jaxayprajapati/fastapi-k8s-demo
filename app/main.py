from fastapi import FastAPI
from pydantic import BaseModel
import time
import os

app = FastAPI()

MODEL_NAME = os.getenv("MODEL_NAME", "default-model")

@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME}

class PredictRequest(BaseModel):
    text: str

@app.post("/predict")
def predict(req: PredictRequest):
    time.sleep(5)  # simulate ML latency
    return {"label": "positive", "score": 0.93}
