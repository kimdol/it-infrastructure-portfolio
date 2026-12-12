-- Oracle PL/SQL lab: one procedure for insert, update, and delete.
-- Run once in a fresh lab schema. The test rows are synthetic.

CREATE TABLE lab_department (
    department_id NUMBER(4) PRIMARY KEY,
    department_name VARCHAR2(50) NOT NULL
);

CREATE OR REPLACE PROCEDURE lab_department_change (
    p_department_id IN lab_department.department_id%TYPE,
    p_department_name IN lab_department.department_name%TYPE,
    p_operation IN VARCHAR2
) AS
BEGIN
    CASE UPPER(p_operation)
        WHEN 'I' THEN
            INSERT INTO lab_department (department_id, department_name)
            VALUES (p_department_id, p_department_name);
        WHEN 'U' THEN
            UPDATE lab_department
               SET department_name = p_department_name
             WHERE department_id = p_department_id;
            IF SQL%ROWCOUNT = 0 THEN
                RAISE_APPLICATION_ERROR(-20001, 'Department not found.');
            END IF;
        WHEN 'D' THEN
            DELETE FROM lab_department WHERE department_id = p_department_id;
            IF SQL%ROWCOUNT = 0 THEN
                RAISE_APPLICATION_ERROR(-20001, 'Department not found.');
            END IF;
        ELSE
            RAISE_APPLICATION_ERROR(-20002, 'Expected I, U, or D.');
    END CASE;
END;
/

BEGIN
    lab_department_change(10, 'Network Lab', 'I');
    lab_department_change(10, 'Infrastructure Lab', 'U');
END;
/
SELECT department_name FROM lab_department WHERE department_id = 10;

BEGIN
    lab_department_change(10, NULL, 'D');
END;
/
SELECT COUNT(*) AS remaining_rows FROM lab_department WHERE department_id = 10;
ROLLBACK;
