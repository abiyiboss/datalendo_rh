-- Vue enrichie avec colonnes dérivées pour l'analyse RH
-- PostgreSQL-compatible

CREATE OR REPLACE VIEW employee_enriched AS
SELECT
    e.employee_id,
    e.full_name,
    e.department_id,
    d.department_name,
    e.job_title,
    e.hire_date,
    e.departure_date,
    CASE
        WHEN e.departure_date IS NULL OR e.departure_date > CURRENT_DATE THEN 'actif'
        ELSE 'parti'
    END AS employment_status,
    DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) AS seniority_years,
    CASE
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 5 THEN '5+ ans'
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 3 THEN '3-5 ans'
        WHEN DATE_PART('year', AGE(CURRENT_DATE, e.hire_date)) >= 1 THEN '1-3 ans'
        ELSE 'moins d\'1 an'
    END AS seniority_band,
    DATE_TRUNC('year', e.hire_date)::DATE AS hire_cohort,
    ROUND(COALESCE(AVG(p.score), 0), 2) AS avg_score,
    CASE
        WHEN COALESCE(AVG(p.score), 0) >= 85 THEN 'élevé'
        WHEN COALESCE(AVG(p.score), 0) >= 70 THEN 'moyen'
        ELSE 'faible'
    END AS performance_band,
    e.salary
FROM employees e
LEFT JOIN departments d ON d.department_id = e.department_id
LEFT JOIN performances p ON p.employee_id = e.employee_id
GROUP BY
    e.employee_id,
    e.full_name,
    e.department_id,
    d.department_name,
    e.job_title,
    e.hire_date,
    e.departure_date,
    e.salary;
