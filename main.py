from fastapi import FastAPI

app = FastAPI(
    title="Azure FastAPI Deployment Lab",
    version="1.0.0",
)


@app.get("/")
def home() -> dict[str, str]:
    return {
#         "message": "FastAPI application is running on Azure - w/o docker and actions but manual deployment process"
          "message": "FastAPI deployed automatically using GitHub Actions"
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy"
    }
