# placeholder

import duckdb

tabela_original = duckdb.read_csv("raw/4923e547-c25e-4738-9e9d-4b311526ccaa.csv")

duckdb.sql("DESCRIBE tabela_original").show(max_rows=50)
