"""

fetch data using Kaggle API

"""

import os
from pathlib import Path

import kagglehub

here = Path(__file__).resolve().parent.parent  # project root
directory_raw = here / "raw"
directory_processed = here / "processed"

if os.path.exists(directory_raw) == False:
    os.mkdir(directory_raw)

if os.path.exists(directory_processed) == False:
    os.mkdir(directory_processed)

list_directories = os.listdir(
    directory_raw
)  # os.listdir lists both directories and existing files

if len(list_directories) == 0:
    # Download latest version
    download_dataset = kagglehub.dataset_download(
        "lucaseloi13/brazilian-road-race-results", output_dir=str(directory_raw)
    )
