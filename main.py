# main.py

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent

pipeline_path = here / "pipeline"

subprocess.run([sys.executable, pipeline_path / "fetch_data.py"], check=True)

subprocess.run([sys.executable, pipeline_path / "process_data.py"], check=True)

subprocess.run([sys.executable, pipeline_path / "cleanup.py"], check=True)
