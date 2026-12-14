from pathlib import Path
#define teh project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

#define data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

#define project output directories
MODEL_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"

#define the pas to raw heart disease dataset
HEART_DATASET = RAW_DATA_DIR / "Heart Disease UCI Dataset.csv"

