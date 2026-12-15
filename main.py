from fastapi import FastAPI

app = FastAPI(
    title="InvestAI API",
    description="Investment research platform",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Welcome to InvestAI"}