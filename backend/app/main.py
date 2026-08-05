from fastapi import FastAPI

# Import Database
from app.database.database import Base, engine

# Import Models
from app.models.student import Student

# Import Routers
from app.routers.student import router as student_router
from app.routers.dataset import router as dataset_router
from app.routers.preprocessing import router as preprocessing_router


# Create Database Tables
Base.metadata.create_all(bind=engine)


# Create FastAPI Application
app = FastAPI(
    title="DropoutPredict AI",
    description="Student Risk Prediction & Recommendation System",
    version="1.0.0"
)


# Register Routers
app.include_router(student_router)
app.include_router(dataset_router)
app.include_router(preprocessing_router)


# Debug: Check registered preprocessing router
print("Preprocessing Router Loaded:")
print(preprocessing_router.routes)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to DropoutPredict AI",
        "status": "Backend Running Successfully"
    }