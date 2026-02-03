INSERT INTO bandit_params (headline_id, alpha, beta, context)
SELECT headline_id, 1, 1, 'global'
FROM headlines;
