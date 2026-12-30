-- Шаг 5. Миграция данных из staging в таблицу связи
DELETE FROM MY__DWH.l_user_group_activity;

INSERT INTO MY__DWH.l_user_group_activity (
    hk_l_user_group_activity, hk_user_id, hk_group_id, load_dt, load_src
)
SELECT DISTINCT
    hash(hu.hk_user_id, hg.hk_group_id) AS hk_l_user_group_activity,
    hu.hk_user_id,
    hg.hk_group_id,
    now() AS load_dt,
    's3'  AS load_src
FROM MY__STAGING.group_log AS gl
LEFT JOIN MY__DWH.h_users  AS hu ON hu.user_id  = gl.user_id
LEFT JOIN MY__DWH.h_groups AS hg ON hg.group_id = gl.group_id
WHERE hu.hk_user_id  IS NOT NULL
  AND hg.hk_group_id IS NOT NULL;
