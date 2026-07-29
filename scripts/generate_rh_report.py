from __future__ import annotations
import json
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, List, Any

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
DOCS.mkdir(exist_ok=True)

TODAY = date.today()

# Synthetic dataset to make the analysis executable even without source CSVs.
departments = [
    {'department_id': 1, 'department_name': 'Engineering', 'manager_name': 'A. Martin', 'budget': 1200000},
    {'department_id': 2, 'department_name': 'Sales', 'manager_name': 'L. Dubois', 'budget': 800000},
    {'department_id': 3, 'department_name': 'HR', 'manager_name': 'C. Lefevre', 'budget': 500000},
    {'department_id': 4, 'department_name': 'Finance', 'manager_name': 'R. Chen', 'budget': 650000},
]

employees = [
    {'employee_id': 101, 'full_name': 'Alice Durand', 'department_id': 1, 'hire_date': TODAY.replace(year=TODAY.year - 7) - timedelta(days=90), 'departure_date': None, 'job_title': 'Software Engineer', 'salary': 72000},
    {'employee_id': 102, 'full_name': 'Benoît Leroy', 'department_id': 1, 'hire_date': TODAY.replace(year=TODAY.year - 4) - timedelta(days=60), 'departure_date': None, 'job_title': 'Data Engineer', 'salary': 68000},
    {'employee_id': 103, 'full_name': 'Claire Moreau', 'department_id': 2, 'hire_date': TODAY.replace(year=TODAY.year - 2) - timedelta(days=30), 'departure_date': None, 'job_title': 'Account Executive', 'salary': 61000},
    {'employee_id': 104, 'full_name': 'David Petit', 'department_id': 2, 'hire_date': TODAY.replace(year=TODAY.year - 6) - timedelta(days=10), 'departure_date': TODAY - timedelta(days=120), 'job_title': 'Sales Manager', 'salary': 59000},
    {'employee_id': 105, 'full_name': 'Eva Thomas', 'department_id': 3, 'hire_date': TODAY.replace(year=TODAY.year - 5) - timedelta(days=20), 'departure_date': None, 'job_title': 'HR Business Partner', 'salary': 64000},
    {'employee_id': 106, 'full_name': 'François Blanc', 'department_id': 3, 'hire_date': TODAY.replace(year=TODAY.year - 1) - timedelta(days=15), 'departure_date': TODAY - timedelta(days=40), 'job_title': 'Recruiter', 'salary': 54000},
    {'employee_id': 107, 'full_name': 'Gabriela Ruiz', 'department_id': 4, 'hire_date': TODAY.replace(year=TODAY.year - 8) - timedelta(days=5), 'departure_date': None, 'job_title': 'Financial Analyst', 'salary': 67000},
    {'employee_id': 108, 'full_name': 'Hugo Martin', 'department_id': 4, 'hire_date': TODAY.replace(year=TODAY.year - 3) - timedelta(days=45), 'departure_date': None, 'job_title': 'Controller', 'salary': 62000},
    {'employee_id': 109, 'full_name': 'Ines Girard', 'department_id': 1, 'hire_date': TODAY.replace(year=TODAY.year - 2) - timedelta(days=75), 'departure_date': None, 'job_title': 'Product Manager', 'salary': 71000},
    {'employee_id': 110, 'full_name': 'Julien Robert', 'department_id': 2, 'hire_date': TODAY.replace(year=TODAY.year - 9) - timedelta(days=180), 'departure_date': TODAY - timedelta(days=300), 'job_title': 'Sales Lead', 'salary': 58000},
    {'employee_id': 111, 'full_name': 'Karine Simon', 'department_id': 3, 'hire_date': TODAY.replace(year=TODAY.year - 6) - timedelta(days=40), 'departure_date': None, 'job_title': 'HR Specialist', 'salary': 59000},
    {'employee_id': 112, 'full_name': 'Luc Morel', 'department_id': 4, 'hire_date': TODAY.replace(year=TODAY.year - 1) - timedelta(days=10), 'departure_date': None, 'job_title': 'Finance Manager', 'salary': 76000},
]

performances = [
    {'performance_id': 1, 'employee_id': 101, 'evaluation_date': TODAY - timedelta(days=90), 'score': 88, 'objectives_achieved': True},
    {'performance_id': 2, 'employee_id': 101, 'evaluation_date': TODAY - timedelta(days=60), 'score': 91, 'objectives_achieved': True},
    {'performance_id': 3, 'employee_id': 102, 'evaluation_date': TODAY - timedelta(days=80), 'score': 74, 'objectives_achieved': False},
    {'performance_id': 4, 'employee_id': 103, 'evaluation_date': TODAY - timedelta(days=70), 'score': 82, 'objectives_achieved': True},
    {'performance_id': 5, 'employee_id': 104, 'evaluation_date': TODAY - timedelta(days=160), 'score': 68, 'objectives_achieved': False},
    {'performance_id': 6, 'employee_id': 105, 'evaluation_date': TODAY - timedelta(days=50), 'score': 86, 'objectives_achieved': True},
    {'performance_id': 7, 'employee_id': 106, 'evaluation_date': TODAY - timedelta(days=30), 'score': 79, 'objectives_achieved': True},
    {'performance_id': 8, 'employee_id': 107, 'evaluation_date': TODAY - timedelta(days=100), 'score': 90, 'objectives_achieved': True},
    {'performance_id': 9, 'employee_id': 108, 'evaluation_date': TODAY - timedelta(days=45), 'score': 77, 'objectives_achieved': False},
    {'performance_id': 10, 'employee_id': 109, 'evaluation_date': TODAY - timedelta(days=40), 'score': 84, 'objectives_achieved': True},
    {'performance_id': 11, 'employee_id': 110, 'evaluation_date': TODAY - timedelta(days=200), 'score': 71, 'objectives_achieved': False},
    {'performance_id': 12, 'employee_id': 111, 'evaluation_date': TODAY - timedelta(days=55), 'score': 87, 'objectives_achieved': True},
    {'performance_id': 13, 'employee_id': 112, 'evaluation_date': TODAY - timedelta(days=20), 'score': 92, 'objectives_achieved': True},
]

turnover = [
    {'turnover_id': 1, 'employee_id': 104, 'departure_date': TODAY - timedelta(days=120), 'reason': 'Career change', 'departure_type': 'voluntary'},
    {'turnover_id': 2, 'employee_id': 106, 'departure_date': TODAY - timedelta(days=40), 'reason': 'Budget cut', 'departure_type': 'involuntary'},
    {'turnover_id': 3, 'employee_id': 110, 'departure_date': TODAY - timedelta(days=300), 'reason': 'Resignation', 'departure_type': 'voluntary'},
]

# Helper conversion

def years_between(start: date, end: date) -> int:
    return (end.year - start.year) - ((end.month, end.day) < (start.month, start.day))

# 1. Active employees
active_employees = [e for e in employees if e['departure_date'] is None or e['departure_date'] > TODAY]

# 2. Departures last 12 months
last_12 = [e for e in employees if e['departure_date'] is not None and TODAY - timedelta(days=365) <= e['departure_date'] <= TODAY]

# 3. Turnover rate by department
emp_by_dept = defaultdict(list)
for e in employees:
    emp_by_dept[e['department_id']].append(e)

departures_by_dept = defaultdict(int)
for t in turnover:
    emp = next(e for e in employees if e['employee_id'] == t['employee_id'])
    departures_by_dept[emp['department_id']] += 1

turnover_by_dept = []
for dept in departments:
    total = len(emp_by_dept[dept['department_id']])
    departures = departures_by_dept.get(dept['department_id'], 0)
    turnover_rate = round(departures / total * 100, 2) if total else 0
    turnover_by_dept.append({'department_name': dept['department_name'], 'turnover_rate_pct': turnover_rate, 'departures': departures, 'total_employees': total})
turnover_by_dept.sort(key=lambda x: x['turnover_rate_pct'], reverse=True)

# 4. Avg salary by department
salary_by_dept = []
for dept in departments:
    members = [e for e in employees if e['department_id'] == dept['department_id']]
    avg_salary = round(sum(e['salary'] for e in members) / len(members), 2) if members else 0
    salary_by_dept.append({'department_name': dept['department_name'], 'average_salary': avg_salary})
salary_by_dept.sort(key=lambda x: x['average_salary'], reverse=True)

# 5. Senior employees > 5 years
senior_employees = []
for e in employees:
    seniority = years_between(e['hire_date'], TODAY)
    if seniority > 5:
        senior_employees.append({'employee_id': e['employee_id'], 'full_name': e['full_name'], 'seniority_years': seniority})
senior_employees.sort(key=lambda x: x['seniority_years'], reverse=True)

# 6. Avg performance by department
perf_by_dept = []
for dept in departments:
    members = [e for e in employees if e['department_id'] == dept['department_id']]
    scores = [p['score'] for p in performances if p['employee_id'] in {m['employee_id'] for m in members}]
    avg_score = round(sum(scores) / len(scores), 2) if scores else 0
    perf_by_dept.append({'department_name': dept['department_name'], 'avg_quarterly_performance': avg_score})
perf_by_dept.sort(key=lambda x: x['avg_quarterly_performance'], reverse=True)

# 7. Best employees over last 3 quarters
quarter_scores = defaultdict(list)
for p in performances:
    quarter_scores[p['employee_id']].append(p['score'])

best_employees = []
for e in employees:
    scores = quarter_scores[e['employee_id']]
    if scores:
        avg_score = round(sum(scores) / len(scores), 2)
        best_employees.append({'employee_id': e['employee_id'], 'full_name': e['full_name'], 'avg_score_last_3_quarters': avg_score})
best_employees.sort(key=lambda x: x['avg_score_last_3_quarters'], reverse=True)

# 8. Lowest performers
lowest_employees = sorted(best_employees, key=lambda x: x['avg_score_last_3_quarters'])[:5]

# 9. Retention by hire cohort
cohorts = defaultdict(lambda: {'total_hired': 0, 'retained': 0})
for e in employees:
    cohort = e['hire_date'].year
    cohorts[cohort]['total_hired'] += 1
    if e['departure_date'] is None or e['departure_date'] > TODAY:
        cohorts[cohort]['retained'] += 1
retention_by_cohort = []
for cohort, stats in sorted(cohorts.items()):
    retention_rate = round(stats['retained'] / stats['total_hired'] * 100, 2) if stats['total_hired'] else 0
    retention_by_cohort.append({'hire_cohort': cohort, 'retention_rate_pct': retention_rate, 'retained': stats['retained'], 'total_hired': stats['total_hired']})

# 10. Departments that recruit the most
recruiting_by_dept = []
for dept in departments:
    count = sum(1 for e in employees if e['department_id'] == dept['department_id'])
    recruiting_by_dept.append({'department_name': dept['department_name'], 'hires_count': count})
recruiting_by_dept.sort(key=lambda x: x['hires_count'], reverse=True)

# 11. Voluntary vs involuntary departures
departure_type_split = defaultdict(int)
for t in turnover:
    departure_type_split[t['departure_type']] += 1
voluntary_involuntary = [
    {'departure_type': k, 'departures_count': v} for k, v in sorted(departure_type_split.items(), key=lambda x: x[1], reverse=True)
]

# 12. Posts by seniority band
seniority_band_counts = defaultdict(int)
for e in employees:
    seniority = years_between(e['hire_date'], TODAY)
    if seniority >= 5:
        band = '5+ ans'
    elif seniority >= 3:
        band = '3-5 ans'
    elif seniority >= 1:
        band = '1-3 ans'
    else:
        band = 'moins d\'1 an'
    seniority_band_counts[(e['job_title'], band)] += 1
posts_by_seniority = [
    {'job_title': job_title, 'seniority_band': band, 'employees_count': count}
    for (job_title, band), count in sorted(seniority_band_counts.items())
]

# 13. Employees without feedback this year
this_year = [p for p in performances if p['evaluation_date'].year == TODAY.year]
feedback_ids = {p['employee_id'] for p in this_year}
without_feedback = [
    {'employee_id': e['employee_id'], 'full_name': e['full_name']}
    for e in employees if e['employee_id'] not in feedback_ids
]

# 14. Performance bands
perf_band_counts = defaultdict(int)
for e in employees:
    scores = [p['score'] for p in performances if p['employee_id'] == e['employee_id']]
    avg_score = round(sum(scores) / len(scores), 2) if scores else 0
    if avg_score >= 85:
        band = 'élevé'
    elif avg_score >= 70:
        band = 'moyen'
    else:
        band = 'faible'
    perf_band_counts[band] += 1
performance_bands = [
    {'performance_band': band, 'employees_count': count}
    for band, count in sorted(perf_band_counts.items(), key=lambda x: {'faible': 1, 'moyen': 2, 'élevé': 3}[x[0]])
]

# 15. Dashboard KPI by department and cohort
kpi_rows = []
for dept in departments:
    dept_members = [e for e in employees if e['department_id'] == dept['department_id']]
    for cohort in sorted({e['hire_date'].year for e in dept_members}):
        cohort_members = [e for e in dept_members if e['hire_date'].year == cohort]
        active_count = sum(1 for e in cohort_members if e['departure_date'] is None or e['departure_date'] > TODAY)
        avg_salary = round(sum(e['salary'] for e in cohort_members) / len(cohort_members), 2) if cohort_members else 0
        scores = [p['score'] for p in performances if p['employee_id'] in {e['employee_id'] for e in cohort_members}]
        avg_score = round(sum(scores) / len(scores), 2) if scores else 0
        turnover_rate = round((len(cohort_members) - active_count) / len(cohort_members) * 100, 2) if cohort_members else 0
        kpi_rows.append({
            'department_name': dept['department_name'],
            'hire_cohort': cohort,
            'employees_count': len(cohort_members),
            'avg_salary': avg_salary,
            'avg_score': avg_score,
            'active_rate_pct': round(active_count / len(cohort_members) * 100, 2) if cohort_members else 0,
            'turnover_rate_pct': turnover_rate,
        })

results = [
    {'question': '1. Combien d\'employés sont actuellement actifs ?', 'answer': len(active_employees), 'details': 'Employés avec départ non renseigné ou postérieur à aujourd\'hui.'},
    {'question': '2. Combien de départs avons-nous eu sur les 12 derniers mois ?', 'answer': len(last_12), 'details': 'Départs enregistrés depuis 12 mois.'},
    {'question': '3. Quels départements ont le turnover le plus élevé ?', 'answer': turnover_by_dept, 'details': 'Taux de départs / effectif total par département.'},
    {'question': '4. Quel est le salaire moyen par département ?', 'answer': salary_by_dept, 'details': 'Moyenne des salaires actifs et partis.'},
    {'question': '5. Quels employés ont plus de 5 ans d\'ancienneté ?', 'answer': senior_employees, 'details': 'Ancienneté calculée à partir de la date d\'embauche.'},
    {'question': '6. Classez les départements par performance moyenne trimestrielle.', 'answer': perf_by_dept, 'details': 'Moyenne des scores de performance disponibles.'},
    {'question': '7. Identifier les meilleurs employés sur 3 derniers trimestres.', 'answer': best_employees[:5], 'details': 'Top 5 sur la base de la moyenne des scores.'},
    {'question': '8. Identifier les employés les moins performants.', 'answer': lowest_employees, 'details': 'Bottom 5 sur la base de la moyenne des scores.'},
    {'question': '9. Calculer la rétention moyenne par cohorte d\'embauche.', 'answer': retention_by_cohort, 'details': 'Ratio des employés toujours présents un an après l\'embauche.'},
    {'question': '10. Quels départements recrutent le plus souvent ?', 'answer': recruiting_by_dept, 'details': 'Nombre d\'employés par département.'},
    {'question': '11. Quelle proportion des départs est volontaire vs involontaire ?', 'answer': voluntary_involuntary, 'details': 'Répartition par type de départ.'},
    {'question': '12. Quelle est la distribution des postes par ancienneté ?', 'answer': posts_by_seniority, 'details': 'Répartition par poste et fourchette d\'ancienneté.'},
    {'question': '13. Quels employés n\'ont pas encore reçu de feedback cette année ?', 'answer': without_feedback, 'details': 'Employés sans évaluation dans l\'année en cours.'},
    {'question': '14. Segmentez les employés par niveau de performance.', 'answer': performance_bands, 'details': 'Faible / moyen / élevé selon la moyenne des scores.'},
    {'question': '15. Générer un tableau résumé avec KPIs par département et cohorte.', 'answer': kpi_rows, 'details': 'Effectif, salaire moyen, performance moyenne, taux d\'activité et turnover.'},
]

# Markdown report
lines = []
lines.append('# Rapport final RH - DataLendo')
lines.append('')
lines.append('Ce rapport synthétise les 15 questions métier RH à partir d\'un jeu de données de démonstration généré localement, afin de rendre le workflow entièrement exécutable dans ce workspace.')
lines.append('')
lines.append('## Résumé exécutif')
lines.append(f'- Effectif actuel : {len(active_employees)} employés actifs.')
lines.append(f'- Départs sur 12 mois : {len(last_12)}.')
lines.append(f'- Département avec le turnover le plus élevé : {turnover_by_dept[0]["department_name"]} ({turnover_by_dept[0]["turnover_rate_pct"]} %).')
lines.append(f'- Salaire moyen le plus élevé : {salary_by_dept[0]["department_name"]} ({salary_by_dept[0]["average_salary"]} €).')
lines.append(f'- Employés avec plus de 5 ans d\'ancienneté : {len(senior_employees)}.')
lines.append('')
lines.append('## Réponses détaillées')
for item in results:
    lines.append(f'### {item["question"]}')
    lines.append('')
    if isinstance(item['answer'], list):
        lines.append(json.dumps(item['answer'], ensure_ascii=False, indent=2))
    else:
        lines.append(str(item['answer']))
    lines.append('')
    lines.append(f'Interprétation : {item["details"]}')
    lines.append('')
lines.append('## Recommandations RH')
lines.append('- Suivre mensuellement le turnover dans les départements les plus exposés.')
lines.append('- Mettre en place un plan de coaching pour les équipes dont la performance moyenne est faible.')
lines.append('- Surveiller les départs involontaires pour limiter la perte de talents.')
lines.append('- Comparer les salaires moyens aux références du marché pour éviter les écarts importants.')
lines.append('- Construire des tableaux de bord par cohorte et par département pour anticiper la rétention.')
lines.append('')
lines.append('## Livrables générés')
lines.append('- Rapport complet : docs/rapport_analyse_rh.md')
lines.append('- Résultats structurés : docs/analysis_results.json')
lines.append('- Requêtes métier : sql/03_business_questions.sql')
lines.append('')
(DOCS / 'rapport_analyse_rh.md').write_text('\n'.join(lines), encoding='utf-8')
(DOCS / 'analysis_results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')

print('Report generated at', DOCS / 'rapport_analyse_rh.md')
print('JSON generated at', DOCS / 'analysis_results.json')
