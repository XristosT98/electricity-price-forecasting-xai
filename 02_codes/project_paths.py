"""Central definition of all project folders and key files.

Every notebook imports its paths from this module, so no notebook
contains hardcoded absolute paths (e.g. Google Drive or C:/Users/...).
All paths are built relative to the project root, which makes the
project portable: it runs the same way on any computer.

Usage inside a notebook located in 02_codes/:
    from project_paths import HU_SCOPE_FILE, TABLES_DIR
"""

from pathlib import Path

# Project root = the folder that contains 02_codes/
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Data
DATA_DIR = PROJECT_DIR / "01_data"
RAW_DIR = DATA_DIR / "raw"          # original files, never modified
INTERIM_DIR = DATA_DIR / "interim"  # files derived from the raw data

# Outputs
OUTPUTS_DIR = PROJECT_DIR / "03_outputs"
TABLES_DIR = OUTPUTS_DIR / "tables"
FIGURES_DIR = OUTPUTS_DIR / "figures"
PREDICTIONS_DIR = OUTPUTS_DIR / "predictions"
REPORTS_DIR = OUTPUTS_DIR / "reports"

# Trained models
MODELS_DIR = PROJECT_DIR / "04_models"

# Key files
RAW_DATA_FILE = RAW_DIR / "power_data.xlsx"
HU_SCOPE_FILE = INTERIM_DIR / "hu_scope_v01.parquet"

# Create output folders if they do not exist yet.
# RAW_DIR is deliberately NOT created: it must already contain the source data.
for _folder in [INTERIM_DIR, TABLES_DIR, FIGURES_DIR,
                PREDICTIONS_DIR, REPORTS_DIR, MODELS_DIR]:
    _folder.mkdir(parents=True, exist_ok=True)

if not RAW_DATA_FILE.exists():
    print(f"WARNING: raw data file not found at {RAW_DATA_FILE}")
