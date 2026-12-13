```mermaid
erDiagram
    EXPENSES {
        varchar2 expense_id PK
        date expense_date
        varchar2 category
        varchar2 subcategory
        varchar2 merchant
        number amount
        varchar2 payment_method
        varchar2 description
    }
    MONTHLY_BUDGETS {
        varchar2 budget_month PK
        varchar2 category PK
        number budget_amount
    }
```
