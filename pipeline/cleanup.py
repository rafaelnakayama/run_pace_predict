# remove raw dataset after processed is successfully generated.

import os
import shutil
from pathlib import Path

here = Path(__file__).resolve().parent.parent  # project root
directory_raw = here / "raw"

list_directories = os.listdir(
    directory_raw
)  # os.listdir lists both directories and existing files

if len(list_directories) != 0:
    # Delete the raw csv direcotory
    shutil.rmtree(directory_raw)
