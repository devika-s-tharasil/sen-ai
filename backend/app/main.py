from fastapi import FastAPI

app = FastAPI(
    title="SentinelAI Backend",
    description="Pre authorization fraud detection system",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "SentinelAI Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }