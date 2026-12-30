from fastapi import FastAPI

app = FastAPI(
    title="Career Portal V2",
    description="Multi-company job vacancy platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "Career Portal V2",
        "message": "Career Portal backend is running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "career-portal-backend"
    }