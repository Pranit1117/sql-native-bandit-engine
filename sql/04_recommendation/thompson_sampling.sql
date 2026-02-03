SELECT
    h.headline_id,
    h.text,
    (b.alpha / (b.alpha + b.beta)) AS mean_ctr
FROM headlines h
JOIN bandit_params b
    ON h.headline_id = b.headline_id
WHERE b.context = 'global'
ORDER BY
    (
        (b.alpha / (b.alpha + b.beta)) +
        RAND() * SQRT(
            (b.alpha * b.beta) /
            (POW(b.alpha + b.beta, 2) * (b.alpha + b.beta + 1))
        )
    ) DESC
LIMIT 1;
