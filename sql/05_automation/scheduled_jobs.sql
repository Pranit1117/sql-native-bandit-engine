-- Automatic learning every 5 minutes

CREATE EVENT IF NOT EXISTS update_bandit_params_event
ON SCHEDULE EVERY 5 MINUTE
DO
    UPDATE bandit_params b
    JOIN (
        SELECT
            headline_id,
            context,
            SUM(is_clicked) AS clicks,
            COUNT(*) AS impressions
        FROM impressions_log
        GROUP BY headline_id, context
    ) s
    ON b.headline_id = s.headline_id
    AND b.context = s.context
    SET
        b.alpha = 1 + s.clicks,
        b.beta  = 1 + (s.impressions - s.clicks),
        b.last_updated = CURRENT_TIMESTAMP;
