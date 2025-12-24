from fastapi import FastAPI

app = FastAPI(title="Intelligent Hiring Platform")

@app.get("/health")
def health_check():
    return {"status": "OK"}
