-- Réponses aux 15 questions métier RH
-- PostgreSQL-compatible

-- 1. Combien d'employés sont actuellement actifs ?
SELECT COUNT(*) AS active_employees
FROM employees
WHERE departure_date IS NULL OR departure_date > CURRENT_DATE;

-- 2. Combien de départs avons-nous eu sur les 12 derniers mois ?
SELECT COUNT(*) AS departures_last_12_months
FROM employees
WHERE departure_date IS NOT NULL
  AND departure_date BETWEEN CURRENT_DATE - INTERVAL '12 months' AND CURRENT_DATE;

-- 3. Quels départements ont le turnover le plus élevé ?
SELECT
    d.department_name,
    ROUND(
        100.0 * COUNT(e.employee_id) / NULLIF((SELECT COUNT(*) FROM employees e2 WHERE e2.department_id = d.department_id), 0),
        2
    ) AS turnover_rate
FROM departments d
LEFT JOIN employees e ON e.department_id = d.department_id AND e.departure_date IS NOT NULL
GROUP BY d.department_id, d.department_name
ORDER BY turnover_rate DESC;

-- 4. Quel est le salaire moyen par département ?
SELECT
    d.department_name,
    ROUND(AVG(e.salary), 2) AS average_salary
FROM employees e
JOIN departments d ON d.department_id = e.department_id
GROUP BY d.department_name
ORDER BY average_salary DESC;

-- 5. Quels employés ont plus de 5 ans d'ancienneté ?
SELECT
    employee_id,
    full_name,
    hire_date,
    DATE_PART('year', AGE(CURRENT_DATE, hire_date)) AS seniority_years
FROM employees
WHERE DATE_PART('year', AGE(CURRENT_DATE, hire_date)) > 5
ORDER BY seniority_years DESC;

-- 6. Classez les départements par performance moyenne trimestrielle.
SELECT
    d.department_name,
    ROUND(AVG(p.score), 2) AS avg_quarterly_performance
FROM performances p
JOIN employees e ON e.employee_id = p.employee_id
JOIN departments d ON d.department_id = e.department_id
GROUP BY d.department_name
ORDER BY avg_quarterly_performance DESC;

-- 7. Identifier les 10 meilleurs employés sur 3 derniers trimestres.
SELECT
    e.employee_id,
    e.full_name,
    ROUND(AVG(p.score), 2) AS avg_score_last_3_quarters
FROM performances p
JOIN employees e ON e.employee_id = p.employee_id
WHERE p.evaluation_date >= CURRENT_DATE - INTERVAL '9 months'
GROUP BY e.employee_id, e.full_name
ORDER BY avg_score_last_3_quarters DESC
LIMIT 10;

-- 8. Identifier les employés les moins performants et leur département.
SELECT
    e.employee_id,
    e.full_name,
    d.department_name,
    ROUND(AVG(p.score), 2) AS avg_score
FROM performances p
JOIN employees e ON e.employee_id = p.employee_id
JOIN departments d ON d.department_id = e.department_id
GROUP BY e.employee_id, e.full_name, d.department_name
ORDER BY avg_score ASC
LIMIT 10;

-- 9. Calculer la rétention moyenne par cohorte d'embauche.
WITH cohort_stats AS (
    SELECT
        DATE_TRUNC('year', hire_date)::DATE AS hire_cohort,
        COUNT(*) AS total_hired,
        COUNT(*) FILTER (
            WHERE departure_date IS NULL OR departure_date > hire_date + INTERVAL '1 year'
        ) AS retained_after_1_year
    FROM employees
    GROUP BY DATE_TRUNC('year', hire_date)::DATE
)
SELECT
    hire_cohort,
    ROUND(100.0 * retained_after_1_year / NULLIF(total_hired, 0), 2) AS retention_rate_pct
FROM cohort_stats
ORDER BY hire_cohort;

-- 10. Quels départements recrutent le plus souvent ?
SELECT
    d.department_name,
    COUNT(*) AS hires_count
FROM employees e
JOIN departments d ON d.department_id = e.department_id
GROUP BY d.department_name
ORDER BY hires_count DESC;

-- 11. Quelle proportion des départs est volontaire vs involontaire ?
SELECT
    COALESCE(t.departure_type, 'non_renseigne') AS departure_type,
    COUNT(*) AS departures_count,
    ROUND(100.0 * COUNT(*) / NULLIF((SELECT COUNT(*) FROM turnover), 0), 2) AS pct_of_departures
FROM turnover t
GROUP BY COALESCE(t.departure_type, 'non_renseigne')
ORDER BY departures_count DESC;

-- 12. Quelle est la distribution des postes par ancienneté ?
SELECT
    e.job_title,
    CASE
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 5 THEN '5+ ans'
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 3 THEN '3-5 ans'
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 1 THEN '1-3 ans'
        ELSE 'moins d\'1 an'
    END AS seniority_band,
    COUNT(*) AS employees_count
FROM employees e
GROUP BY e.job_title,
    CASE
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 5 THEN '5+ ans'
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 3 THEN '3-5 ans'
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 1 THEN '1-3 ans'
        ELSE 'moins d\'1 an'
    END
ORDER BY e.job_title, seniority_band;

-- 13. Quels employés n'ont pas encore reçu de feedback cette année ?
SELECT e.employee_id, e.full_name
FROM employees e
WHERE e.employee_id NOT IN (
    SELECT p.employee_id
    FROM performances p
    WHERE p.evaluation_date >= DATE_TRUNC('year', CURRENT_DATE)
);

-- 14. Segmentez les employés par niveau de performance : faible / moyen / élevé.
SELECT
    CASE
        WHEN avg_score >= 85 THEN 'élevé'
        WHEN avg_score >= 70 THEN 'moyen'
        ELSE 'faible'
    END AS performance_band,
    COUNT(*) AS employees_count
FROM (
    SELECT e.employee_id, ROUND(AVG(p.score), 2) AS avg_score
    FROM employees e
    LEFT JOIN performances p ON p.employee_id = e.employee_id
    GROUP BY e.employee_id
) x
GROUP BY CASE
    WHEN avg_score >= 85 THEN 'élevé'
    WHEN avg_score >= 70 THEN 'moyen'
    ELSE 'faible'
END
ORDER BY CASE
    WHEN avg_score >= 85 THEN 3
    WHEN avg_score >= 70 THEN 2
    ELSE 1
END;

-- 15. Générer un tableau résumé avec KPIs par département et cohorte.
SELECT
    d.department_name,
    DATE_TRUNC('year', e.hire_date)::DATE AS hire_cohort,
    COUNT(*) AS employees_count,
    ROUND(AVG(e.salary), 2) AS avg_salary,
    ROUND(AVG(COALESCE(p.score, 0)), 2) AS avg_score,
    ROUND(100.0 * SUM(CASE WHEN e.departure_date IS NULL OR e.departure_date > CURRENT_DATE THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS active_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN e.departure_date IS NOT NULL THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS turnover_rate_pct
FROM employees e
JOIN departments d ON d.department_id = e.department_id
LEFT JOIN performances p ON p.employee_id = e.employee_id
GROUP BY d.department_name, DATE_TRUNC('year', e.hire_date)::DATE
ORDER BY d.department_name, hire_cohort;
