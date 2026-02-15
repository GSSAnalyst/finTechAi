from fastapi import FastAPI

app = FastAPI(title="FinTech AI", version="0.1")

@app.get("/")
def root():
    return {"message": "FinTech AI backend is running"}
