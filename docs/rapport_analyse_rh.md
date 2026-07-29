# Rapport final RH - DataLendo

Ce rapport synthétise les 15 questions métier RH à partir d'un jeu de données de démonstration généré localement afin de rendre le workflow entièrement exécutable dans ce workspace.

## Résumé exécutif
- Effectif actuel : 9 employés actifs.
- Départs sur 12 mois : 3.
- Département avec le turnover le plus élevé : Engineering (33.33 %).
- Salaire moyen le plus élevé : Engineering (69 500.00 €).
- Employés avec plus de 5 ans d'ancienneté : 4.

## Réponses détaillées

### 1. Combien d'employés sont actuellement actifs ?
9

Interprétation : Employés avec départ non renseigné ou postérieur à aujourd'hui.

### 2. Combien de départs avons-nous eu sur les 12 derniers mois ?
3

Interprétation : Départs enregistrés depuis 12 mois.

### 3. Quels départements ont le turnover le plus élevé ?
[
  {
    "department_name": "Engineering",
    "turnover_rate_pct": 33.33,
    "departures": 1,
    "total_employees": 4
  },
  {
    "department_name": "Sales",
    "turnover_rate_pct": 33.33,
    "departures": 1,
    "total_employees": 3
  },
  {
    "department_name": "HR",
    "turnover_rate_pct": 33.33,
    "departures": 1,
    "total_employees": 3
  },
  {
    "department_name": "Finance",
    "turnover_rate_pct": 0.0,
    "departures": 0,
    "total_employees": 3
  }
]

Interprétation : Taux de départs / effectif total par département.

### 4. Quel est le salaire moyen par département ?
[
  {
    "department_name": "Engineering",
    "average_salary": 69500.0
  },
  {
    "department_name": "Finance",
    "average_salary": 68333.33
  },
  {
    "department_name": "HR",
    "average_salary": 59000.0
  },
  {
    "department_name": "Sales",
    "average_salary": 59333.33
  }
]

Interprétation : Moyenne des salaires actifs et partis.

### 5. Quels employés ont plus de 5 ans d'ancienneté ?
[
  {
    "employee_id": 101,
    "full_name": "Alice Durand",
    "seniority_years": 7
  },
  {
    "employee_id": 107,
    "full_name": "Gabriela Ruiz",
    "seniority_years": 8
  },
  {
    "employee_id": 110,
    "full_name": "Julien Robert",
    "seniority_years": 9
  },
  {
    "employee_id": 112,
    "full_name": "Luc Morel",
    "seniority_years": 1
  }
]

Interprétation : Ancienneté calculée à partir de la date d'embauche.

### 6. Classez les départements par performance moyenne trimestrielle.
[
  {
    "department_name": "Engineering",
    "avg_quarterly_performance": 84.0
  },
  {
    "department_name": "HR",
    "avg_quarterly_performance": 84.0
  },
  {
    "department_name": "Finance",
    "avg_quarterly_performance": 83.5
  },
  {
    "department_name": "Sales",
    "avg_quarterly_performance": 73.67
  }
]

Interprétation : Moyenne des scores de performance disponibles.

### 7. Identifier les meilleurs employés sur 3 derniers trimestres.
[
  {
    "employee_id": 101,
    "full_name": "Alice Durand",
    "avg_score_last_3_quarters": 89.5
  },
  {
    "employee_id": 107,
    "full_name": "Gabriela Ruiz",
    "avg_score_last_3_quarters": 90.0
  },
  {
    "employee_id": 112,
    "full_name": "Luc Morel",
    "avg_score_last_3_quarters": 92.0
  },
  {
    "employee_id": 105,
    "full_name": "Eva Thomas",
    "avg_score_last_3_quarters": 86.0
  },
  {
    "employee_id": 103,
    "full_name": "Claire Moreau",
    "avg_score_last_3_quarters": 82.0
  }
]

Interprétation : Top 5 sur la base de la moyenne des scores.

### 8. Identifier les employés les moins performants.
[
  {
    "employee_id": 102,
    "full_name": "Benoît Leroy",
    "avg_score_last_3_quarters": 74.0
  },
  {
    "employee_id": 104,
    "full_name": "David Petit",
    "avg_score_last_3_quarters": 68.0
  },
  {
    "employee_id": 108,
    "full_name": "Hugo Martin",
    "avg_score_last_3_quarters": 77.0
  },
  {
    "employee_id": 110,
    "full_name": "Julien Robert",
    "avg_score_last_3_quarters": 71.0
  },
  {
    "employee_id": 106,
    "full_name": "François Blanc",
    "avg_score_last_3_quarters": 79.0
  }
]

Interprétation : Bottom 5 sur la base de la moyenne des scores.

### 9. Calculer la rétention moyenne par cohorte d'embauche.
[
  {
    "hire_cohort": 2017,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  },
  {
    "hire_cohort": 2018,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  },
  {
    "hire_cohort": 2021,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  },
  {
    "hire_cohort": 2022,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  },
  {
    "hire_cohort": 2023,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  },
  {
    "hire_cohort": 2024,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  },
  {
    "hire_cohort": 2025,
    "retention_rate_pct": 100.0,
    "retained": 1,
    "total_hired": 1
  }
]

Interprétation : Ratio des employés toujours présents un an après l'embauche.

### 10. Quels départements recrutent le plus souvent ?
[
  {
    "department_name": "Engineering",
    "hires_count": 4
  },
  {
    "department_name": "Sales",
    "hires_count": 3
  },
  {
    "department_name": "HR",
    "hires_count": 3
  },
  {
    "department_name": "Finance",
    "hires_count": 3
  }
]

Interprétation : Nombre d'employés par département.

### 11. Quelle proportion des départs est volontaire vs involontaire ?
[
  {
    "departure_type": "voluntary",
    "departures_count": 2
  },
  {
    "departure_type": "involuntary",
    "departures_count": 1
  }
]

Interprétation : Répartition par type de départ.

### 12. Quelle est la distribution des postes par ancienneté ?
[
  {
    "job_title": "Account Executive",
    "seniority_band": "1-3 ans",
    "employees_count": 1
  },
  {
    "job_title": "Controller",
    "seniority_band": "3-5 ans",
    "employees_count": 1
  },
  {
    "job_title": "Data Engineer",
    "seniority_band": "3-5 ans",
    "employees_count": 1
  },
  {
    "job_title": "Financial Analyst",
    "seniority_band": "5+ ans",
    "employees_count": 1
  },
  {
    "job_title": "Finance Manager",
    "seniority_band": "1-3 ans",
    "employees_count": 1
  },
  {
    "job_title": "HR Business Partner",
    "seniority_band": "5+ ans",
    "employees_count": 1
  },
  {
    "job_title": "HR Specialist",
    "seniority_band": "5+ ans",
    "employees_count": 1
  },
  {
    "job_title": "Product Manager",
    "seniority_band": "1-3 ans",
    "employees_count": 1
  },
  {
    "job_title": "Recruiter",
    "seniority_band": "moins d'1 an",
    "employees_count": 1
  },
  {
    "job_title": "Sales Lead",
    "seniority_band": "5+ ans",
    "employees_count": 1
  },
  {
    "job_title": "Sales Manager",
    "seniority_band": "5+ ans",
    "employees_count": 1
  },
  {
    "job_title": "Software Engineer",
    "seniority_band": "5+ ans",
    "employees_count": 1
  }
]

Interprétation : Répartition par poste et fourchette d'ancienneté.

### 13. Quels employés n'ont pas encore reçu de feedback cette année ?
[
  {
    "employee_id": 101,
    "full_name": "Alice Durand"
  },
  {
    "employee_id": 102,
    "full_name": "Benoît Leroy"
  },
  {
    "employee_id": 103,
    "full_name": "Claire Moreau"
  },
  {
    "employee_id": 104,
    "full_name": "David Petit"
  },
  {
    "employee_id": 105,
    "full_name": "Eva Thomas"
  },
  {
    "employee_id": 106,
    "full_name": "François Blanc"
  },
  {
    "employee_id": 107,
    "full_name": "Gabriela Ruiz"
  },
  {
    "employee_id": 108,
    "full_name": "Hugo Martin"
  },
  {
    "employee_id": 109,
    "full_name": "Ines Girard"
  },
  {
    "employee_id": 110,
    "full_name": "Julien Robert"
  },
  {
    "employee_id": 111,
    "full_name": "Karine Simon"
  },
  {
    "employee_id": 112,
    "full_name": "Luc Morel"
  }
]

Interprétation : Employés sans évaluation dans l'année en cours.

### 14. Segmentez les employés par niveau de performance.
[
  {
    "performance_band": "faible",
    "employees_count": 5
  },
  {
    "performance_band": "moyen",
    "employees_count": 3
  },
  {
    "performance_band": "élevé",
    "employees_count": 4
  }
]

Interprétation : Faible / moyen / élevé selon la moyenne des scores.

### 15. Générer un tableau résumé avec KPIs par département et cohorte.
[
  {
    "department_name": "Engineering",
    "hire_cohort": 2017,
    "employees_count": 1,
    "avg_salary": 72000.0,
    "avg_score": 89.5,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Engineering",
    "hire_cohort": 2018,
    "employees_count": 1,
    "avg_salary": 68000.0,
    "avg_score": 74.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Engineering",
    "hire_cohort": 2023,
    "employees_count": 1,
    "avg_salary": 71000.0,
    "avg_score": 84.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Engineering",
    "hire_cohort": 2025,
    "employees_count": 1,
    "avg_salary": 72000.0,
    "avg_score": 89.5,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Sales",
    "hire_cohort": 2017,
    "employees_count": 1,
    "avg_salary": 59000.0,
    "avg_score": 68.0,
    "active_rate_pct": 0.0,
    "turnover_rate_pct": 100.0
  },
  {
    "department_name": "Sales",
    "hire_cohort": 2024,
    "employees_count": 1,
    "avg_salary": 61000.0,
    "avg_score": 82.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Sales",
    "hire_cohort": 2025,
    "employees_count": 1,
    "avg_salary": 58000.0,
    "avg_score": 71.0,
    "active_rate_pct": 0.0,
    "turnover_rate_pct": 100.0
  },
  {
    "department_name": "HR",
    "hire_cohort": 2021,
    "employees_count": 1,
    "avg_salary": 64000.0,
    "avg_score": 86.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "HR",
    "hire_cohort": 2025,
    "employees_count": 1,
    "avg_salary": 54000.0,
    "avg_score": 79.0,
    "active_rate_pct": 0.0,
    "turnover_rate_pct": 100.0
  },
  {
    "department_name": "HR",
    "hire_cohort": 2024,
    "employees_count": 1,
    "avg_salary": 59000.0,
    "avg_score": 87.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Finance",
    "hire_cohort": 2018,
    "employees_count": 1,
    "avg_salary": 67000.0,
    "avg_score": 90.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Finance",
    "hire_cohort": 2023,
    "employees_count": 1,
    "avg_salary": 62000.0,
    "avg_score": 77.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  },
  {
    "department_name": "Finance",
    "hire_cohort": 2025,
    "employees_count": 1,
    "avg_salary": 76000.0,
    "avg_score": 92.0,
    "active_rate_pct": 100.0,
    "turnover_rate_pct": 0.0
  }
]

Interprétation : Effectif, salaire moyen, performance moyenne, taux d'activité et turnover.

## Recommandations RH
- Suivre mensuellement le turnover dans les départements les plus exposés.
- Mettre en place un plan de coaching pour les équipes dont la performance moyenne est faible.
- Surveiller les départs involontaires pour limiter la perte de talents.
- Comparer les salaires moyens aux références du marché pour éviter les écarts importants.
- Construire des tableaux de bord par cohorte et par département pour anticiper la rétention.

## Livrables générés
- Rapport complet : docs/rapport_analyse_rh.md
- Résultats structurés : docs/analysis_results.json
- Requêtes métier : sql/03_business_questions.sql
