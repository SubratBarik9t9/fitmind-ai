from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "project": "FitMind AI",
        "message": "Your Intelligent Fitness Companion"
    }