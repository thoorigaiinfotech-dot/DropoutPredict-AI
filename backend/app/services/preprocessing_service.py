import os
import pandas as pd

UPLOAD_FOLDER = "uploads"


def preprocess_dataset():

    # Dataset path
    file_path = os.path.join(UPLOAD_FOLDER, "student_dropout_dataset_100.csv")

    # Check if dataset exists
    if not os.path.exists(file_path):
        return {
            "message": "Dataset not found. Please upload the dataset first."
        }

    # Read CSV
    df = pd.read_csv(file_path)

    # Convert Trainer Feedback to numbers
    feedback_map = {
        "Poor": 1,
        "Average": 2,
        "Good": 3,
        "Excellent": 4
    }

    df["Trainer_Feedback"] = df["Trainer_Feedback"].map(feedback_map)

    # Convert Dropout Risk to numbers
    risk_map = {
        "Low": 0,
        "Medium": 1,
        "High": 2
    }

    df["Dropout_Risk"] = df["Dropout_Risk"].map(risk_map)

    # Select Features (X)
    X = df[
        [
            "Attendance_Percentage",
            "LeetCode_Progress",
            "Mock_Test_Score",
            "Trainer_Feedback",
            "Course_Progress"
        ]
    ]

    # Select Target (y)
    y = df["Dropout_Risk"]

    return {
        "message": "Dataset Preprocessed Successfully",
        "features": X.head().to_dict(orient="records"),
        "target": y.head().tolist()
    }