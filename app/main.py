from fastapi import FastAPI, Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from app.core import metrics
from app.api.routes import router
from app.db import create_db_and_tables
from app.scheduler import scheduler


app = FastAPI(
    title="ShopTrack",
    version="1.0",
)
app.include_router(router)
@app.on_event("startup")
async def startup_event():
    create_db_and_tables()
    scheduler.start()
    print("Database initialized")
    print("Scheduler started")


@app.on_event("shutdown")
async def shutdown_event():
    scheduler.shutdown()
    print("Scheduler stopped")

@app.get("/")
async def root():
    return {"message": "ShopTrack API is running"}

@app.get("/health")
async def health():
    return {"status": "Healthy"}


@app.get("/metrics")
async def metrics_endpoint():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )