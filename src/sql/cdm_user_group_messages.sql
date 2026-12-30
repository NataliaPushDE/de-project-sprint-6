-- Шаг 7.1. CTE user_group_messages:
-- уникальные пользователи, написавшие хотя бы одно сообщение в группе
WITH user_group_messages AS (
    SELECT
        lgd.hk_group_id,
        count(DISTINCT lum.hk_user_id) AS cnt_users_in_group_with_messages
    FROM MY__DWH.l_groups_dialogs AS lgd
    INNER JOIN MY__DWH.l_user_message AS lum
        ON lum.hk_message_id = lgd.hk_message_id
    GROUP BY lgd.hk_group_id
)
SELECT hk_group_id,
       cnt_users_in_group_with_messages
FROM user_group_messages
ORDER BY cnt_users_in_group_with_messages
LIMIT 10;
