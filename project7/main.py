from fastapi import FastAPI, HTTPException
from Predict import predict_heart_disease

app=FastAPI()
@app.get("/")
def read_root():
    return {"message": "API is running!"}
@app.post("/heart")
def heart_predict(feartures:list[float]):
    try:
        risk=predict_heart_disease(feartures)
        return {"risk_score":risk}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))