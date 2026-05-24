import os
import pandas as pd
import joblib
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Car Evaluation API")

# Dynamically resolve root directory so it works both locally and in Docker
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREPROCESSOR_PATH = os.path.join(BASE_DIR, 'preprocessor.pkl')
MODEL_PATH = os.path.join(BASE_DIR, 'model.pkl')

preprocessor = joblib.load(PREPROCESSOR_PATH)
model = joblib.load(MODEL_PATH)

class CarInput(BaseModel):
    buying: str
    maint: str
    doors: str
    persons: str
    lug_boot: str
    safety: str

@app.post("/predict")
def predict(car: CarInput):
    data = car.model_dump()
    
    # Apply identical cleaning logic
    doors_val = 5 if data['doors'] == '5more' else int(data['doors'])
    persons_val = 5 if data['persons'] == 'more' else int(data['persons'])
    
    df = pd.DataFrame([{
        'buying': data['buying'],
        'maint': data['maint'],
        'doors': doors_val,
        'persons': persons_val,
        'lug_boot': data['lug_boot'],
        'safety': data['safety']
    }])
    
    X_processed = preprocessor.transform(df)
    prediction = model.predict(X_processed)
    
    return {"prediction": str(prediction[0])}