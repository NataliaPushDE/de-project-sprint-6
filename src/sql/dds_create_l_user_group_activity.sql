-- Шаг 4. Таблица связи l_user_group_activity
CREATE TABLE IF NOT EXISTS MY__DWH.l_user_group_activity (
    hk_l_user_group_activity INT PRIMARY KEY,
    hk_user_id               INT NOT NULL,
    hk_group_id              INT NOT NULL,
    load_dt                  TIMESTAMP NOT NULL,
    load_src                 VARCHAR(20)
);
