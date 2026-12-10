"""Implements the application service layer.

Date: 9 December 2026
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""

from typing import List

from expense_tracker.infrastructure_layer.expense import (Expense,
                                                         validate_date)
from expense_tracker.persistence_layer.file_persistence_wrapper \
    import FilePersistenceWrapper
from expense_tracker.persistence_layer.mysql_persistence_wrapper \
    import MySQLPersistenceWrapper


class AppServices():
    """Holds the expenses in memory and the rules for working with them.

    The presentation layer calls these methods. This class calls the
    persistence layer to save and load. It never prints or asks the
    user for input.
    """

    def __init__(self, config: dict) -> None:
        """Initialize AppServices object."""
        self._config = config
        self._expenses: List[Expense] = []
        self._file_store = FilePersistenceWrapper(config)
        # The database is connected the first time it is needed, so
        # the file features still work when MySQL is not running.
        self._database_store = None        

    ##### Expenses In Memory #####

    def get_expenses(self) -> List[Expense]:
        """Return the list of expenses in memory."""
        return self._expenses

    def get_expense_count(self) -> int:
        """Return the number of expenses in memory."""
        return len(self._expenses)

    def add_expense(self, expense_date: str, category: str,
                    description: str, amount: str) -> Expense:
        """Create an expense, add it to the list, and return it."""
        # The Expense constructor raises an error for a bad date or
        # amount, so nothing is added unless every value is valid.
        expense = Expense(expense_date, category, description, amount)
        self._expenses.append(expense)
        return expense

    def calculate_total(self, expense_list: List[Expense]) -> float:
        """Return the sum of the amounts in a list of expenses."""
        total = 0.0
        for expense in expense_list:
            total += expense.amount
        return round(total, 2)

    def get_categories(self) -> List[str]:
        """Return each category in use once, in alphabetical order."""
        categories = []
        for expense in self._expenses:
            if expense.category not in categories:
                categories.append(expense.category)
        categories.sort()
        return categories

    ##### Filters #####

    def filter_expenses(self, start_date: str = '', end_date: str = '',
                        category: str = '') -> List[Expense]:
        """Return expenses filtered by date range and/or category."""
        if start_date != '':
            start_date = validate_date(start_date)
        if end_date != '':
            end_date = validate_date(end_date)
        # A start date after the end date can never match anything.
        if start_date != '' and end_date != '' and start_date > end_date:
            raise Exception('Start date must not be after end date.')

        filtered_list = self._filter_by_date_range(self._expenses,
                                                   start_date, end_date)
        # Only apply the category filter if the user typed a category.
        if category.strip() != '':
            filtered_list = self._filter_by_category(filtered_list, category)
        return filtered_list

    ##### Saving, Opening, and Exporting #####

    def get_default_json_filename(self) -> str:
        """Return the default JSON file name from the config file."""
        return self._file_store.DEFAULT_JSON_FILENAME

    def get_default_csv_filename(self) -> str:
        """Return the default CSV file name from the config file."""
        return self._file_store.DEFAULT_CSV_FILENAME

    def save_to_file(self, filename: str) -> str:
        """Save expenses to a JSON file and return the file path."""
        self._file_store.filename = filename
        return self._file_store.save_expenses(self._expenses)

    def save_to_database(self) -> str:
        """Save expenses to the database and return its name."""
        return self._get_database_store().save_expenses(self._expenses)
    
    def open_file(self, filename: str) -> int:
        """Replace the expenses in memory with a JSON file's expenses."""
        self._file_store.filename = filename
        self._expenses = self._file_store.load_expenses()
        return len(self._expenses)

    def open_database(self) -> int:
        """Replace the expenses in memory with the database's expenses."""
        self._expenses = self._get_database_store().load_expenses()
        return len(self._expenses)
    
    def export_to_csv(self, filename: str) -> str:
        """Export expenses to a CSV file and return the file path."""
        return self._file_store.export_expenses_to_csv(self._expenses,
                                                       filename)

    ##### Private Utility Methods #####

    def _get_database_store(self) -> MySQLPersistenceWrapper:
        """Return the database store, connecting the first time."""
        if self._database_store is None:
            try:
                self._database_store = MySQLPersistenceWrapper(self._config)
            except Exception as e:
                raise Exception(f'Cannot connect to the database. Is MAMP '
                                f'running? ({e})')
        return self._database_store    

    def _filter_by_date_range(self, expense_list: List[Expense],
                              start_date: str, end_date: str) -> List[Expense]:
        """Return the expenses dated from start_date through end_date."""
        # ISO dates compare correctly as text, so no date math is
        # needed. An empty string means no limit on that side.
        filtered_list = []
        for expense in expense_list:
            if start_date != '' and expense.date < start_date:
                continue
            if end_date != '' and expense.date > end_date:
                continue
            filtered_list.append(expense)
        return filtered_list

    def _filter_by_category(self, expense_list: List[Expense],
                            category: str) -> List[Expense]:
        """Return the expenses in the given category."""
        # Compare in lowercase so food, Food, and FOOD all match.
        wanted_category = category.strip().lower()
        filtered_list = []
        for expense in expense_list:
            if expense.category.lower() == wanted_category:
                filtered_list.append(expense)
        return filtered_list

# Okay, that was more complex than I expected. I think I got it all, but please check the code carefully!