-- Oracle SQL lab: INTERVAL, CREATE TABLE AS SELECT, and ALTER TABLE.
-- Run once in a fresh lab schema.

CREATE TABLE lab_periods (
    elapsed INTERVAL DAY(3) TO SECOND
);
INSERT INTO lab_periods VALUES (INTERVAL '100' DAY(3));

SELECT elapsed,
       DATE '2020-01-01' AS base_date,
       DATE '2020-01-01' + elapsed AS computed_date
  FROM lab_periods;

CREATE TABLE lab_employee (
    employee_id NUMBER(4) PRIMARY KEY,
    display_label VARCHAR2(20) NOT NULL,
    department_id NUMBER(2) NOT NULL,
    salary NUMBER(7, 2) NOT NULL
);
INSERT INTO lab_employee VALUES (101, 'employee-a', 10, 2100);
INSERT INTO lab_employee VALUES (102, 'employee-b', 10, 2800);
INSERT INTO lab_employee VALUES (103, 'employee-c', 20, 3300);

CREATE TABLE lab_employee_department_10 AS
SELECT employee_id, display_label
  FROM lab_employee
 WHERE department_id = 10;

ALTER TABLE lab_employee_department_10 ADD (job_code VARCHAR2(9));

SELECT employee_id, display_label, job_code
  FROM lab_employee_department_10
 ORDER BY employee_id;
