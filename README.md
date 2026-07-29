# Projet RH Analytics - DataLendo

Ce dossier contient un pack complet pour analyser les données RH du projet DataLendo avec SQL.

## Objectif

Répondre aux 15 questions métier du service RH à partir de quatre jeux de données :
- employés
- départements
- performances
- turnover

## Structure du projet

- sql/01_schema.sql : création des tables et chargement des données via des instructions SQL
- sql/02_enriched_dataset.sql : vue enrichie avec colonnes dérivées
- sql/03_business_questions.sql : requêtes SQL pour les 15 questions métier
- docs/insights.md : synthèse métier, interprétation et recommandations RH

## Hypothèses de modélisation

Les scripts supposent un modèle relationnel simple avec les colonnes suivantes :

- employés : employee_id, full_name, department_id, hire_date, departure_date, job_title, salary
- départements : department_id, department_name, manager_name, budget
- performances : performance_id, employee_id, evaluation_date, score, objectives_achieved
- turnover : turnover_id, employee_id, departure_date, reason, departure_type

## Méthodologie

1. Charger les fichiers CSV fournis dans les tables SQL correspondantes.
2. Exécuter le script de schéma.
3. Exécuter la vue enrichie.
4. Exécuter les requêtes métier.
5. Utiliser le document d’insights pour synthétiser les résultats.

## Notes

Les requêtes sont écrites en SQL PostgreSQL-compatible et peuvent être adaptées à MySQL, SQL Server ou Snowflake si nécessaire.
