CREATE DATABASE IF NOT EXISTS sql_bandit_engine;
USE sql_bandit_engine;
DROP TABLE IF EXISTS bandit_params;

CREATE TABLE bandit_params (
    headline_id INT NOT NULL,
    alpha DOUBLE NOT NULL DEFAULT 1,
    beta DOUBLE NOT NULL DEFAULT 1,
    context VARCHAR(50) DEFAULT 'global',
    last_updated TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (headline_id, context),
    FOREIGN KEY (headline_id) REFERENCES headlines(headline_id)
);
DROP TABLE IF EXISTS impressions_log;

CREATE TABLE impressions_log (
    impression_id INT AUTO_INCREMENT PRIMARY KEY,
    headline_id INT NOT NULL,
    is_clicked TINYINT(1) DEFAULT 0,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    context VARCHAR(50) DEFAULT 'global',

    shown_mean DOUBLE,
    optimal_mean DOUBLE,
    regret DOUBLE,

    FOREIGN KEY (headline_id) REFERENCES headlines(headline_id)
);
DROP TABLE IF EXISTS bandit_config;

CREATE TABLE bandit_config (
    id INT AUTO_INCREMENT PRIMARY KEY,
    decay_lambda DOUBLE DEFAULT 0.01,
    base_epsilon DOUBLE DEFAULT 0.2,
    min_epsilon DOUBLE DEFAULT 0.01,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
