# Displays the dataset

import pandas as pd
from pathlib import Path

here = Path(__file__).resolve().parent.parent
processed_path = here / "processed"

dataframe = processed_path / "dataset.csv"
print(pd.read_csv(dataframe))
