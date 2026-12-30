-- Шаг 7.2. CTE user_group_log:
-- уникальные пользователи, вступившие в группу (event = 'add'),
-- только для 10 самых ранних созданных групп
WITH user_group_log AS (
    SELECT
        luga.hk_group_id,
        count(DISTINCT luga.hk_user_id) AS cnt_added_users
    FROM MY__DWH.s_auth_history AS sah
    LEFT JOIN MY__DWH.l_user_group_activity AS luga
        ON luga.hk_l_user_group_activity = sah.hk_l_user_group_activity
    WHERE sah.event = 'add'
      AND luga.hk_group_id IN (
          SELECT hk_group_id
          FROM (
              SELECT hk_group_id,
                     row_number() OVER (ORDER BY registration_dt) AS rn
              FROM MY__DWH.h_groups
          ) AS oldest
          WHERE rn <= 10
      )
    GROUP BY luga.hk_group_id
)
SELECT hk_group_id,
       cnt_added_users
FROM user_group_log
ORDER BY cnt_added_users
LIMIT 10;
