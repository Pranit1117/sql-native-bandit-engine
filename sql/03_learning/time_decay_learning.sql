-- Time-decayed learning (exponential decay)

UPDATE bandit_params b
JOIN (
    SELECT
        headline_id,
        context,
        SUM(
            is_clicked *
            EXP(-0.01 * TIMESTAMPDIFF(MINUTE, timestamp, NOW()))
        ) AS decayed_clicks,
        SUM(
            EXP(-0.01 * TIMESTAMPDIFF(MINUTE, timestamp, NOW()))
        ) AS decayed_impressions
    FROM impressions_log
    GROUP BY headline_id, context
) s
ON b.headline_id = s.headline_id
AND b.context = s.context
SET
    b.alpha = 1 + s.decayed_clicks,
    b.beta  = 1 + (s.decayed_impressions - s.decayed_clicks),
    b.last_updated = CURRENT_TIMESTAMP;
