import os
import shutil
import pandas as pd
from fastapi import UploadFile

UPLOAD_FOLDER = "uploads"


# -----------------------------
# Upload Dataset
# -----------------------------
def save_dataset(file: UploadFile):

    # Check if uploads exists but is not a folder
    if os.path.exists(UPLOAD_FOLDER) and not os.path.isdir(UPLOAD_FOLDER):
        raise Exception("'uploads' exists but is not a folder. Delete it and create a folder.")

    # Create uploads folder if it doesn't exist
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Save uploaded file
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "Dataset uploaded successfully",
        "filename": file.filename,
        "location": file_path
    }


# -----------------------------
# Preview Dataset
# -----------------------------
def preview_dataset():

    # Dataset path
    file_path = os.path.join(UPLOAD_FOLDER, "student_dropout_dataset_100.csv")

    # Check whether file exists
    if not os.path.exists(file_path):
        return {
            "message": "Dataset not found. Please upload the dataset first."
        }

    # Read CSV
    df = pd.read_csv(file_path)

    # Return dataset information
    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "preview": df.head(5).to_dict(orient="records")
    }