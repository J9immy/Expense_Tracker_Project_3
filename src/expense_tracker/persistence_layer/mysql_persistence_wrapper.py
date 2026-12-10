"""Defines the MySQLPersistenceWrapper class.

Date: 10 December 2026
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""

from typing import List

from mysql.connector.pooling import MySQLConnectionPool

from expense_tracker.infrastructure_layer.category import Category
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.persistence_layer.expense_store import ExpenseStore


class MySQLPersistenceWrapper(ExpenseStore):
    """Saves expenses to and loads expenses from a MySQL database."""

    def __init__(self, config: dict) -> None:
        """Initialize object and create the database connection pool."""
        self.DATABASE = config['database']

        # Database Configuration Constants
        self.DB_CONFIG = {}
        self.DB_CONFIG['database'] = self.DATABASE['connection']['database']
        self.DB_CONFIG['user'] = self.DATABASE['connection']['user']
        self.DB_CONFIG['host'] = self.DATABASE['connection']['host']
        self.DB_CONFIG['port'] = self.DATABASE['connection']['port']
        # MAMP runs MySQL 5.7. Newer connectors default to a collation
        # that 5.7 does not have, so name one that it does.
        self.DB_CONFIG['collation'] = 'utf8mb4_general_ci'

        # Database Connection Pool
        # This raises an error if MySQL is not running or the
        # settings are wrong. The service layer catches it.
        self._connection_pool = \
            self._initialize_database_connection_pool(self.DB_CONFIG)

        # SQL Query Constants
        # %s marks a query parameter. The connector fills it in
        # safely, so user input is never pasted into the SQL text.
        self.SELECT_ALL_EXPENSES = \
            "SELECT expenses.id, expense_date, name, description, amount " \
            "FROM expenses, categories " \
            "WHERE (expenses.category_id = categories.id) " \
            "ORDER BY expense_date, expenses.id"

        self.SELECT_ALL_CATEGORIES = \
            "SELECT id, name FROM categories ORDER BY name"

        self.INSERT_CATEGORY = \
            "INSERT INTO categories (name) VALUES (%s)"

        self.INSERT_EXPENSE = \
            "INSERT INTO expenses " \
            "(expense_date, category_id, description, amount) " \
            "VALUES (%s, %s, %s, %s)"

        self.DELETE_ALL_EXPENSES = "DELETE FROM expenses"

    def save_expenses(self, expense_list: List[Expense]) -> str:
        """Replace the rows in the expenses table with expense_list.

        This works like saving a file: afterward the expenses table
        holds exactly the expenses in memory. Categories are kept,
        and any new category is added to the categories table.
        """
        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                try:
                    category_ids = self._get_category_ids(cursor)
                    cursor.execute(self.DELETE_ALL_EXPENSES)
                    for expense in expense_list:
                        # Add the category first if it is new, so the
                        # expense has a category id to point to.
                        if expense.category not in category_ids:
                            cursor.execute(self.INSERT_CATEGORY,
                                           ([expense.category]))
                            category_ids[expense.category] = cursor.lastrowid
                        cursor.execute(self.INSERT_EXPENSE,
                                       ([expense.date,
                                         category_ids[expense.category],
                                         expense.description,
                                         expense.amount]))
                        expense.id = cursor.lastrowid
                    # Nothing is permanent until commit. If any step
                    # above fails, rollback undoes the whole save.
                    connection.commit()
                except Exception:
                    connection.rollback()
                    raise
        return f"{self.DB_CONFIG['database']} database"

    def load_expenses(self) -> List[Expense]:
        """Return a list of all expenses in the database."""
        results = []
        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_ALL_EXPENSES)
                results = cursor.fetchall()
        return self._populate_expense_objects(results)

    def select_all_categories(self) -> List[Category]:
        """Return a list of all categories in the database."""
        results = []
        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_ALL_CATEGORIES)
                results = cursor.fetchall()
        return self._populate_category_objects(results)

    ##### Private Utility Methods #####

    def _initialize_database_connection_pool(self, config: dict) \
            -> MySQLConnectionPool:
        """Initialize and return a database connection pool."""
        cnx_pool = \
            MySQLConnectionPool(pool_name=self.DATABASE['pool']['name'],
                                pool_size=self.DATABASE['pool']['size'],
                                pool_reset_session=
                                self.DATABASE['pool']['reset_session'],
                                **config)
        return cnx_pool

    def _get_category_ids(self, cursor) -> dict:
        """Return a dictionary of category name to category id."""
        cursor.execute(self.SELECT_ALL_CATEGORIES)
        category_ids = {}
        for category in self._populate_category_objects(cursor.fetchall()):
            category_ids[category.name] = category.id
        return category_ids

    def _populate_expense_objects(self, results: List) -> List[Expense]:
        """Build and return a list of Expense objects from query rows."""
        expense_list = []
        for row in results:
            # Each row is a tuple in the same order as the SELECT.
            (expense_id, expense_date, category_name,
             description, amount) = row
            expense = Expense(expense_date, category_name, description,
                              amount, expense_id)
            expense_list.append(expense)
        return expense_list

    def _populate_category_objects(self, results: List) -> List[Category]:
        """Build and return a list of Category objects from query rows."""
        category_list = []
        for row in results:
            (category_id, name) = row
            category_list.append(Category(name, category_id))
        return category_list
    