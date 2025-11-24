CREATE TABLE summary_stats AS
SELECT
    year AS publication_year,
    COUNT(*) AS book_count,
    ROUND(AVG(price_usd), 2) AS average_price
FROM clean_data
GROUP BY year
ORDER BY year;
