from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd

app = FastAPI(title="FinTech AI", version="0.2")

@app.get("/")
def root():
    return {"message": "FinTech AI backend is running. Go to /docs"}

@app.post("/upload/preview")
async def upload_preview(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a .csv file")

    try:
        df = pd.read_csv(file.file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Could not read CSV: {str(e)}")

    return {
        "filename": file.filename,
        "rows": int(df.shape[0]),
        "columns": list(df.columns),
        "preview_first_5_rows": df.head(5).to_dict(orient="records"),
    }
