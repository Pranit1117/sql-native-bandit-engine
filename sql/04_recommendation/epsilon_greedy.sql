SELECT
    h.headline_id,
    h.text
FROM headlines h
JOIN bandit_params b
    ON h.headline_id = b.headline_id
WHERE b.context = 'global'
ORDER BY
    CASE
        WHEN RAND() < 0.1 THEN RAND()
        ELSE (b.alpha / (b.alpha + b.beta))
    END DESC
LIMIT 1;

