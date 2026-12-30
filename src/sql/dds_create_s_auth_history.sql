-- Шаг 6. Сателлит s_auth_history (первичного ключа нет)
CREATE TABLE IF NOT EXISTS MY__DWH.s_auth_history (
    hk_l_user_group_activity INT NOT NULL,
    user_id_from             INT,
    event                    VARCHAR(10),
    event_dt                 TIMESTAMP,
    load_dt                  TIMESTAMP,
    load_src                 VARCHAR(20)
);
