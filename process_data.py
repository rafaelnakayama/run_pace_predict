import duckdb

tabela_original = duckdb.read_csv("raw/4923e547-c25e-4738-9e9d-4b311526ccaa.csv")

duckdb.sql("""

    WITH cte_01 AS (

        SELECT
            event_id,
            event_name, 
            event_date, 
            distance_km,
            modality_id,
            athlete_name,
            gender,
            category,
            pace,
            year,     
            SUBSTRING(category, 2, 2) AS min,
            SUBSTRING(category, 4, 2) AS max
        FROM 
            tabela_original
        WHERE 
            is_pcd = FALSE 
            AND regexp_matches(category, '^[FM]{1}[0-9]{4}$')
            AND NOT regexp_matches(athlete_name, 'Ã[^A-Z ]')
            AND pace NOT NULL

    ),

    cte_02 AS (

        SELECT
            event_id,
            event_name, 
            event_date, 
            distance_km,
            modality_id,
            strip_accents(athlete_name) AS athlete_name,
            gender,
            category,
            pace,
            year,     
            CAST ( min AS INTEGER ) AS idade_min,
            CAST ( max AS INTEGER ) AS idade_max,
            (year - (idade_min)) AS estimated_birth_upper,
            (year - 1 - (idade_max)) AS estimated_birth_lower
        FROM cte_01

    )

    SELECT * FROM cte_02 LIMIT 20


""").show(max_rows=50)
