from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import engine, Base
from app.routes import questions, answers
from app.logging_config import configure_logging
import logging

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Error creating database tables: {e}")
    yield
    logger.info("Application shutdown")

app = FastAPI(
    title="Q&A API", 
    version="1.0.0",
    lifespan=lifespan
)

configure_logging()

app.include_router(questions.router, prefix="/api/v1/questions", tags=["questions"])
app.include_router(answers.router, prefix="/api/v1/answers", tags=["answers"])

@app.get("/")
async def root():
    return {"message": "Q&A API Service"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}