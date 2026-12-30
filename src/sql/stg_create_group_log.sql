-- Шаг 2. Таблица group_log в staging-слое
CREATE TABLE IF NOT EXISTS MY__STAGING.group_log (
    group_id     INT          NOT NULL,
    user_id      INT          NOT NULL,
    user_id_from INT,
    event        VARCHAR(10),
    datetime     TIMESTAMP
);
