
from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.endpoints.health import router as health_router


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered Human Resource Management System",
    version="1.0.0"
)


@app.get("/")
def root():

    return {
        "message": "Welcome to AI-HRMS",
        "version": "1.0.0"
    }


app.include_router(
    health_router,
    prefix=settings.API_V1_PREFIX,
    tags=["Health"]
)
