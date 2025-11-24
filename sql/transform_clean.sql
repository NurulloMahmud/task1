CREATE TABLE clean_data AS
SELECT
    CAST(id AS TEXT) AS id,
    title,
    author,
    genre,
    publisher,
    year,
    CASE
        WHEN price LIKE '%€%' THEN
            CAST(REPLACE(REPLACE(price, '€', ''), ',', '') AS NUMERIC)*1.2
        ELSE
            CAST(REPLACE(REPLACE(price, '$', ''), ',', '') AS NUMERIC)
    END AS price_usd
FROM raw_data;
