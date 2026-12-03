# display original csv columns

from pathlib import Path

import duckdb

here = Path(__file__).resolve().parent.parent
raw_path = here / "raw"

original_table = duckdb.read_csv(raw_path / "4923e547-c25e-4738-9e9d-4b311526ccaa.csv")

duckdb.sql("DESCRIBE original_table").show(max_rows=50)
