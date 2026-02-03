
-- Simulate impressions with random clicks (demo only)

INSERT INTO impressions_log (
    headline_id,
    is_clicked,
    context,
    timestamp
)
SELECT
    h.headline_id,
    IF(RAND() < 0.3, 1, 0) AS is_clicked,
    'global',
    NOW()
FROM headlines h
ORDER BY RAND()
LIMIT 10;