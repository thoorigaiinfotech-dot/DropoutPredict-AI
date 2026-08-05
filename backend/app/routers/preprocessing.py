from fastapi import APIRouter
from app.services.preprocessing_service import preprocess_dataset

router = APIRouter(
    prefix="/preprocessing",
    tags=["Preprocessing"]
)


@router.get("/")
def preprocess():
    return preprocess_dataset()