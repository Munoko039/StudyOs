from fastapi import FastAPI

from app.routes.api.v1.health import router as health_router
from app.routes.api.v1.study import router as study_router

app = FastAPI()

app.include_router(health_router, prefix="/api/v1")
app.include_router(study_router, prefix="/api/v1")