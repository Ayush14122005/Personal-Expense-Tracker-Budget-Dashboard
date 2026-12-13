-- Personal Expense Tracker and Budget Dashboard
-- Oracle SQL script. Run as a schema user in SQL Developer.

CREATE TABLE expenses (
    expense_id       VARCHAR2(20) PRIMARY KEY,
    expense_date     DATE NOT NULL,
    category         VARCHAR2(40) NOT NULL,
    subcategory      VARCHAR2(50),
    merchant         VARCHAR2(100),
    amount           NUMBER(12,2) NOT NULL,
    payment_method   VARCHAR2(30),
    description      VARCHAR2(250),
    CONSTRAINT chk_expense_amount CHECK (amount <> 0)
);

CREATE TABLE monthly_budgets (
    budget_month     VARCHAR2(7) NOT NULL,
    category         VARCHAR2(40) NOT NULL,
    budget_amount    NUMBER(12,2) NOT NULL,
    CONSTRAINT pk_monthly_budgets PRIMARY KEY (budget_month, category),
    CONSTRAINT chk_budget_amount CHECK (budget_amount >= 0)
);

-- After importing expenses_clean.csv and monthly_budgets.csv with SQL Developer
-- Data Import wizard, run the queries below.

CREATE OR REPLACE VIEW vw_monthly_spend AS
SELECT TO_CHAR(expense_date, 'YYYY-MM') AS spend_month,
       SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) AS total_expenses,
       SUM(CASE WHEN amount < 0 THEN -amount ELSE 0 END) AS total_refunds,
       SUM(amount) AS net_spend
FROM expenses
GROUP BY TO_CHAR(expense_date, 'YYYY-MM');

CREATE OR REPLACE VIEW vw_category_spend AS
SELECT TO_CHAR(expense_date, 'YYYY-MM') AS spend_month,
       category,
       SUM(amount) AS net_spend,
       COUNT(*) AS transaction_count
FROM expenses
GROUP BY TO_CHAR(expense_date, 'YYYY-MM'), category;

-- Budget comparison for each month and category.
SELECT b.budget_month, b.category, b.budget_amount,
       NVL(SUM(e.amount), 0) AS actual_net_spend,
       CASE WHEN NVL(SUM(e.amount), 0) > b.budget_amount
            THEN 'BUDGET EXCEEDED' ELSE 'WITHIN BUDGET' END AS budget_status
FROM monthly_budgets b
LEFT JOIN expenses e
  ON TO_CHAR(e.expense_date, 'YYYY-MM') = b.budget_month
 AND e.category = b.category
GROUP BY b.budget_month, b.category, b.budget_amount
ORDER BY b.budget_month, b.category;

-- Top categories by net spend.
SELECT category, SUM(amount) AS net_spend
FROM expenses
GROUP BY category
ORDER BY net_spend DESC;

-- Monthly trend.
SELECT * FROM vw_monthly_spend ORDER BY spend_month;

-- PL/SQL budget check procedure.
CREATE OR REPLACE PROCEDURE check_monthly_budget (
    p_month IN VARCHAR2
) AS
BEGIN
    FOR r IN (
        SELECT b.category, b.budget_amount,
               NVL(SUM(e.amount), 0) AS actual_spend
        FROM monthly_budgets b
        LEFT JOIN expenses e
          ON TO_CHAR(e.expense_date, 'YYYY-MM') = b.budget_month
         AND e.category = b.category
        WHERE b.budget_month = p_month
        GROUP BY b.category, b.budget_amount
        ORDER BY b.category
    ) LOOP
        IF r.actual_spend > r.budget_amount THEN
            DBMS_OUTPUT.PUT_LINE('ALERT: ' || r.category ||
                ' exceeded budget. Actual=' || r.actual_spend ||
                ', Budget=' || r.budget_amount);
        ELSE
            DBMS_OUTPUT.PUT_LINE('OK: ' || r.category ||
                ' within budget. Actual=' || r.actual_spend ||
                ', Budget=' || r.budget_amount);
        END IF;
    END LOOP;
END;
/

-- Example:
-- SET SERVEROUTPUT ON;
-- EXEC check_monthly_budget('2026-03');
