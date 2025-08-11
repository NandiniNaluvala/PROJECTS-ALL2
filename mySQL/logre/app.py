from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Load trained model
model = joblib.load("model.pkl")

# Create FastAPI app
app = FastAPI(title="Student Result Prediction API")
templates = Jinja2Templates(directory="templates")

# Input schema
class StudentInput(BaseModel):
    Math: float
    Science: float
    English: float

@app.get("/",response_class=HTMLResponse)
async def index(request:Request):
    return templates.TemplateResponse("index.html",{"request":request})

@app.post("/predict")
def predict_result(student: StudentInput):
    data = pd.DataFrame([{
        "Math": student.Math,
        "Science": student.Science,
        "English": student.English
    }])
    prediction = model.predict(data)[0]
    result = "Pass" if prediction == 1 else "Fail"
    return {
        "prediction": result,
        "code": int(prediction)
    }
