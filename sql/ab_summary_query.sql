SELECT
  group AS test_group,
  SUM(sum) AS total_conversions,
  SUM(count) AS total_users,
  ROUND(SUM(sum)::numeric / SUM(count) * 100, 2) AS conversion_rate_pct,
  MAX(p_value) AS p_value,
  MAX(inference) AS inference
FROM ab_test_summary
GROUP BY group;
