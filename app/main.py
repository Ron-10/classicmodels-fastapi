from fastapi import FastAPI
from .routers import customer_router, stats_router
from .logger import logger

app = FastAPI(
    title="ClassicModels API",
    description="FastAPI for managing classicmodels database (SQLAlchemy 1.4 compatibility mode)",
    version="1.0.0"
)

# Include Routers
app.include_router(customer_router.router)
app.include_router(stats_router.router)

@app.get("/")
def read_root():
    logger.info("API: Root endpoint accessed")
    return {"message": "Welcome to the ClassicModels API. Visit /docs for documentation."}