import duckdb

tabela_original = duckdb.read_csv("raw/4923e547-c25e-4738-9e9d-4b311526ccaa.csv")

duckdb.sql("DESCRIBE tabela_original").show(max_rows=50)

duckdb.sql("""

    WITH cte_01 AS (

        SELECT
            athlete_name,
            gender,
            category,
            year,
            SUBSTRING(category, 2, 2) AS min,
            SUBSTRING(category, 4, 2) AS max
 
        FROM 
            tabela_original
        WHERE 
            is_pcd = FALSE 
            AND regexp_matches(category, '^[FM]{1}[0-9]{4}$')
        LIMIT 20

    ),

    cte_02 AS (

        SELECT
            athlete_name,
            gender,
            category,
            year,
            CAST ( min AS INTEGER ) AS idade_min,
            CAST ( max AS INTEGER ) AS idade_max,
            (year - (idade_min)) AS estimated_birth_upper,
            (year - 1 - (idade_max)) AS estimated_birth_lower
        FROM cte_01

    )

    SELECT * FROM cte_02    


""").show(max_rows=50)
