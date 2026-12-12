-- Oracle SQL lab: qualify employees and apply an update-or-insert bonus.
-- Run after oracle-table-and-interval.sql in the same isolated lab schema.

CREATE TABLE lab_bonus (
    employee_id NUMBER(4) PRIMARY KEY REFERENCES lab_employee(employee_id),
    bonus_amount NUMBER(7, 2) DEFAULT 0 NOT NULL
);

INSERT INTO lab_bonus (employee_id) VALUES (101);
COMMIT;

MERGE INTO lab_bonus target
USING (
    SELECT employee_id, salary
      FROM lab_employee
     WHERE department_id = 10
) candidate
ON (target.employee_id = candidate.employee_id)
WHEN MATCHED THEN
    UPDATE SET target.bonus_amount = ROUND(candidate.salary * 0.01, 2)
WHEN NOT MATCHED THEN
    INSERT (employee_id, bonus_amount)
    VALUES (candidate.employee_id, ROUND(candidate.salary * 0.005, 2));

SELECT employee_id, bonus_amount
  FROM lab_bonus
 ORDER BY employee_id;
