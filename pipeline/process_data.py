from pathlib import Path

import duckdb

here = Path(__file__).resolve().parent.parent

raw_path = here / "raw"
processed_path = here / "processed"

original_table = duckdb.read_csv(raw_path / "4923e547-c25e-4738-9e9d-4b311526ccaa.csv")

duckdb.sql("""

    WITH cte_01 AS (

        SELECT
            event_id,
            event_name, 
            event_date, 
            distance_km,
            modality_id,
            strip_accents(trim(athlete_name)) AS athlete_name,        -- remove accents
            gender,
            category,
            pace,

            CAST(
                regexp_extract(
                    pace, 
                    '^([0-9]{2}):([0-9]{2})$', 
                    1) AS INTEGER) * 60
            +                               -- convert the pace into seconds 
            CAST(
                regexp_extract(
                    pace, 
                    '^([0-9]{2}):([0-9]{2})$',
                    2) AS INTEGER) 
            AS pace_in_seconds,

            year,     
            SUBSTRING(category, 1, 1) AS gender_check,
            SUBSTRING(category, 2, 2) AS age_min_text,
            SUBSTRING(category, 4, 2) AS age_max_text
        FROM 
            original_table
        WHERE 

            regexp_matches(
                category,           -- Allow categories that start with either F or M,
                '^[FM]{1}[0-9]{4}$' -- and that have the next 4 digits as numbers from 0 to 9
            )

            AND NOT regexp_matches(
                athlete_name,
                '[0-9]'
            )   -- Block any name that has numbers 

            AND regexp_matches(
                strip_accents(
                    trim(athlete_name)), '^[A-Z ]+$'
            )

            AND NOT regexp_matches(
                athlete_name,
                'Ã[^A-Z ]'
            )       -- Block characters that are not letters after any Ã

            AND regexp_matches(
                    pace,
                    '^[0-9]{2}:[0-9]{2}$'
            ) -- Block pace values that do not match the pattern

            AND pace IS NOT NULL
            AND gender = gender_check
            AND is_pcd = FALSE
            AND pace_in_seconds > 155

            -- distance_km filter, drops non-official race distances

            AND (
                distance_km = 3.0 
                OR distance_km = 5.0
                OR distance_km = 10.0
                OR distance_km BETWEEN 21.0 AND 21.3
                OR distance_km BETWEEN 42.0 AND 42.3
            )
    ),

    cte_02 AS (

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
            pace_in_seconds,
            year,     
            CAST ( age_min_text AS INTEGER ) AS age_min,
            CAST ( age_max_text AS INTEGER ) AS age_max,
            (year - (age_min)) AS estimated_birth_upper, -- allowed in duckdb
            (year - 1 - (age_max)) AS estimated_birth_lower -- allowed in duckdb
        FROM cte_01

    ),

    cte_03 AS (

        SELECT
            row_number() OVER (ORDER BY athlete_name, gender) AS id,    -- Set id as sorted number
            athlete_name,
            gender,
            max(estimated_birth_lower) AS estimated_birth
        FROM
            cte_02
        GROUP BY
            athlete_name,
            gender
        HAVING 
            max(estimated_birth_lower) <= min(estimated_birth_upper)

    ),

    cte_04 AS (

        SELECT
            c2.event_id,
            c2.event_name, 
            c2.event_date, 
            c2.distance_km,
            c2.modality_id,
            c3.id,
            c3.athlete_name,        
            c3.gender,
            c2.category,
            c2.pace,
            c2.pace_in_seconds,
            c2.year,     
            c2.age_min,
            c2.age_max,
            c2.estimated_birth_upper,
            c2.estimated_birth_lower,
            estimated_birth
        FROM cte_02 AS c2
        INNER JOIN cte_03 AS c3
            ON c2.athlete_name = c3.athlete_name
            AND c2.gender = c3.gender

    ),

    cte_05 AS (

        SELECT 
            modality_id,
            id
        FROM 
            cte_04 
        GROUP BY
            id,
            modality_id
        HAVING
            COUNT(DISTINCT pace) > 1

    ),

    cte_06 AS (

        SELECT
            c4.event_id,
            c4.event_name, 
            c4.event_date, 
            c4.distance_km,
            c4.modality_id,
            c4.id,
            c4.athlete_name,        
            c4.gender,
            c4.category,
            c4.pace,
            c4.pace_in_seconds,
            c4.year,     
            c4.age_min,
            c4.age_max,
            c4.estimated_birth_upper,
            c4.estimated_birth_lower,
            c4.estimated_birth
        FROM cte_04 AS c4
        LEFT JOIN cte_05 AS c5
            ON c4.id = c5.id
        WHERE
            c5.id IS NULL

        -- c5 carries the bad ids, if there is a match on c4's side (c4 carries all ids)
        -- that is compatible with c5 (not null) it means the id that
        -- lives inside of c4 is also bad, so we may remove it. 
    ),
    
    cte_07 AS (

        SELECT DISTINCT
            event_id,
            event_date, 
            distance_km,
            modality_id,
            id,
            pace_in_seconds,
            gender,
            estimated_birth
        FROM 
            cte_06
        WHERE
            event_date NOT BETWEEN '2020-01-01' AND '2022-01-01' -- remove covid19 pandemic period time
            AND event_date BETWEEN '2016-01-01' AND '2026-03-08' 

    ),

    cte_08 AS ( -- Counts how many athletes have 10 or more races

        SELECT
            id,
            COUNT(id) AS id_count
        FROM
            cte_07
        GROUP BY
            id
        HAVING
            id_count >= 10
    ),

    cte_09 AS (

        SELECT
            c8.id,
            c7.modality_id,
            c7.event_id,
            c7.event_date,
            c7.distance_km,

            CASE -- categorizes each race by its distance_km
                WHEN distance_km BETWEEN 3.0 AND 5.05
                    THEN 'Curta Distancia' 
                WHEN distance_km = 10.0 OR distance_km BETWEEN 21.0 AND 21.3
                    THEN 'Media Distancia'
                WHEN distance_km >= 42.0
                    THEN 'Longa Distancia'
            END AS tag,

            c7.pace_in_seconds,

            CASE -- sets gender as either 1 or 0
                WHEN c7.gender = 'F'
                    THEN 0
                WHEN c7.gender = 'M'
                    THEN 1
            END as is_male,

            c7.estimated_birth
        FROM 
            cte_07 AS c7
        INNER JOIN cte_08 AS c8
            ON c7.id = c8.id
    )

    SELECT 
        *
    FROM 
        cte_09

""").write_csv(processed_path / "dataset.csv")
