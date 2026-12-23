select 
  session_id,
  user_id,
  session_duration_sec
  session_start
FROM user_sessions
WHERE
session_duration_sec <= 100
AND YEAR(session_start) = '2026'
