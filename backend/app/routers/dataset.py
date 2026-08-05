from fastapi import APIRouter, UploadFile, File
from app.services.dataset_service import save_dataset, preview_dataset

router = APIRouter(
    prefix="/dataset",
    tags=["Dataset"]
)

# -----------------------------
# Upload Dataset
# -----------------------------
@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    return save_dataset(file)


# -----------------------------
# Preview Dataset
# -----------------------------
@router.get("/preview")
def get_dataset_preview():
    return preview_dataset()