# Database Design

Database: `expense_tracker` (MySQL on MAMP)

## categories

| Column | Type | Notes |
|---|---|---|
| id | int UNSIGNED | Primary key, AUTO_INCREMENT |
| name | varchar(50) | Unique, title case (Food, Travel) |

## expenses

| Column | Type | Notes |
|---|---|---|
| id | int UNSIGNED | Primary key, AUTO_INCREMENT |
| expense_date | varchar(10) | yyyy-mm-dd, sorts correctly as text |
| category_id | int UNSIGNED | Foreign key to categories.id |
| description | varchar(100) | |
| amount | decimal(10,2) | Exact money value |

## Relationship

One category has many expenses. Each expense has exactly one category.

    categories.id  1 ──────< many  expenses.category_id

`ON DELETE RESTRICT` stops a category from being deleted while expenses still use it.

## Database User

The app connects as `expense_tracker_user@localhost`, which has only SELECT, INSERT, UPDATE, and DELETE rights on `expense_tracker`. The create and drop scripts run as your own MySQL account (ODBC@localhost on Windows, set up in Chapter 22).
