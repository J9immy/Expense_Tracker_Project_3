# Expense Tracker (Project 3)

IT-566 Project 3. A multi-tier Python console application that lets users enter, filter, and print expenses, and save them to a JSON file, a MySQL database, or both.

## Tasks:
* Modify the Expense Tracker application to use a database while keeping the original functionality
* Give the user a choice between saving expense data to a file, the database, or both
* Store expenses in a database with two related tables: `expenses` and `categories`

## Requirements Met
* Multi-module, multi-tier architecture (presentation, service, persistence, and infrastructure layers)
* Standard project structure: `src`, `tests`, `docs`, `config`, `database`, `data`
* pipenv virtual environment (`Pipfile`)
* `build.sh` consolidates common commands
* Object-oriented design: `Expense`, `Category`, `ExpenseStore` (abstract base class), `FilePersistenceWrapper`, `MySQLPersistenceWrapper`, `AppServices`, `ConsoleUI`
* Database connection settings are read from `config/expense_tracker_config.yaml` with PyYAML
* MySQL database runs on MAMP
* Bash scripts create and drop the database: `database/create_database.sh` and `database/drop_database.sh`

## Setup

1. Install Python 3.10 or newer, pipenv, a bash terminal (Git Bash or MSYS2 on Windows), and MAMP.
2. Start the MAMP servers. Make sure the `mysql` client is on your PATH (Chapter 22).
3. From the project folder, install the packages:

        ./build.sh --install

4. Create the database, the app's database user, and the tables:

        ./build.sh --createdb

5. Check the port in `config/expense_tracker_config.yaml`. MAMP uses 3306 on Windows and 8889 on macOS.

## How to Run

    ./build.sh --runmain

This runs `pipenv run python src/main.py -c config/expense_tracker_config.yaml`.

To try the program with sample data, choose 5 (Open Expenses), then 1 (File), and type `sample_expenses.json`.

## build.sh Commands

| Command | What it does |
|---|---|
| `./build.sh` | Check tools and show help |
| `./build.sh --install` | Install packages from the Pipfile |
| `./build.sh --runmain` | Run the application |
| `./build.sh --runtests` | Run the unit tests |
| `./build.sh --docstrings` | Check docstrings with pydocstyle |
| `./build.sh --createdb` | Create the database, user, and tables |
| `./build.sh --dropdb` | Drop the database and user |
| `./build.sh --resetdb` | Drop, then create the database |

## Menu Commands

1. Add Expense: enter a date (yyyy-mm-dd), category, description, and amount
2. Print Expenses: show all expenses in date order with a total
3. Filter Expenses: show expenses within a date range and/or category
4. Save Expenses: save to a JSON file, the database, or both
5. Open Expenses: open a JSON file or load from the database
6. Export Expenses To CSV: create a CSV file that opens in Excel
7. Exit

## Database Design

`categories` (id, name) and `expenses` (id, expense_date, category_id, description, amount).
`expenses.category_id` is a foreign key to `categories.id`, so each expense belongs to one category and each category can have many expenses. Saving to the database replaces the rows in `expenses` with the expenses in memory, the same way saving a file replaces the file. New categories are added to `categories` automatically. See `docs/database_design.md` for the full design.

## Project Structure

    Expense_Tracker_Project_3/
    ├── build.sh
    ├── Pipfile
    ├── Pipfile.lock
    ├── README.md
    ├── config/
    │   └── expense_tracker_config.yaml
    ├── data/
    │   └── sample_expenses.json
    ├── database/
    │   ├── create_database.sh
    │   ├── drop_database.sh
    │   └── db_version_1/   (SQL scripts)
    ├── docs/
    ├── src/
    │   ├── main.py
    │   └── expense_tracker/
    │       ├── infrastructure_layer/   (Expense, Category)
    │       ├── persistence_layer/      (ExpenseStore, file and MySQL wrappers)
    │       ├── service_layer/          (AppServices)
    │       └── presentation_layer/     (ConsoleUI)
    └── tests/

## AI Assistance

I used Claude (AI language model) to help with this project. Especially the Final README input above. AI also helped me when I ran into unforseen problems with my code.