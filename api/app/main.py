# api/app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from app.model_loader import load_model, predict


app = FastAPI()
model = load_model("model/model.pt")  # implement load_model

class Input(BaseModel):
    data: list

@app.get("/health/ready")
def readiness():
    # check model loaded, memory available, etc
    return {"status": "ready"}

@app.get("/health/live")
def liveness():
    return {"status": "alive"}

@app.post("/predict")
def predict_route(inp: Input):
    # implement predict to run inference and return results
    out = predict(model, inp.data)
    return {"result": out}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080)
