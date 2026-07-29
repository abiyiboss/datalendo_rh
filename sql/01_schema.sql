-- Schéma de base pour le projet RH Analytics - DataLendo
-- PostgreSQL-compatible

DROP TABLE IF EXISTS turnover;
DROP TABLE IF EXISTS performances;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL,
    manager_name VARCHAR(100),
    budget NUMERIC(12,2)
);

CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    department_id INTEGER REFERENCES departments(department_id),
    hire_date DATE NOT NULL,
    departure_date DATE,
    job_title VARCHAR(100),
    salary NUMERIC(12,2)
);

CREATE TABLE performances (
    performance_id INTEGER PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(employee_id),
    evaluation_date DATE NOT NULL,
    score NUMERIC(5,2) NOT NULL,
    objectives_achieved BOOLEAN DEFAULT FALSE
);

CREATE TABLE turnover (
    turnover_id INTEGER PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(employee_id),
    departure_date DATE NOT NULL,
    reason VARCHAR(150),
    departure_type VARCHAR(50) -- voluntary / involuntary
);

-- Chargement des CSV (à adapter au moteur SQL utilisé)
-- Exemple PostgreSQL :
-- \copy departments(department_id, department_name, manager_name, budget) FROM 'departements.csv' WITH CSV HEADER;
-- \copy employees(employee_id, full_name, department_id, hire_date, departure_date, job_title, salary) FROM 'employes.csv' WITH CSV HEADER;
-- \copy performances(performance_id, employee_id, evaluation_date, score, objectives_achieved) FROM 'performances.csv' WITH CSV HEADER;
-- \copy turnover(turnover_id, employee_id, departure_date, reason, departure_type) FROM 'turnover.csv' WITH CSV HEADER;
