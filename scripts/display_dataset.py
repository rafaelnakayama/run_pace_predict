# Displays the dataset

from pathlib import Path

import pandas as pd

here = Path(__file__).resolve().parent.parent
processed_path = here / "processed"

dataframe = processed_path / "dataset.csv"
print(pd.read_csv(dataframe))
