"""Defines the FilePersistenceWrapper class.

Date: 8 December 2026
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""

import csv
import json
import os
from typing import List

from expense_tracker.infrastructure_layer.expense import (Expense,
                                                         get_expense_date)
from expense_tracker.persistence_layer.expense_store import ExpenseStore


class FilePersistenceWrapper(ExpenseStore):
    """Saves expenses to JSON files, reads them back, and exports CSV."""

    # Top-level key in the JSON file
    EXPENSES_KEY = 'expenses'

    # Column headings written to the first row of the CSV file
    CSV_HEADINGS = ['Date', 'Category', 'Description', 'Amount']

    def __init__(self, config: dict) -> None:
        """Initialize object with settings from the config file."""
        files_config = config['files']
        self.DATA_DIR = files_config['data_dir']
        self.DEFAULT_JSON_FILENAME = files_config['default_json_filename']
        self.DEFAULT_CSV_FILENAME = files_config['default_csv_filename']
        # The service layer sets this before calling save or load.
        self.filename = self.DEFAULT_JSON_FILENAME

    def save_expenses(self, expense_list: List[Expense]) -> str:
        """Write a list of expenses to a JSON file and return the path."""
        file_path = os.path.join(self._get_data_dir_path(), self.filename)

        data = {}
        data[FilePersistenceWrapper.EXPENSES_KEY] = []
        for expense in expense_list:
            data[FilePersistenceWrapper.EXPENSES_KEY].append(expense.to_dict())

        # Convert the dictionary to JSON text. indent=4 makes it readable.
        json_string = json.dumps(data, indent=4)

        # "with" closes the file automatically when the block ends.
        with open(file_path, 'w') as f:
            f.write(json_string)

        return file_path

    def load_expenses(self) -> List[Expense]:
        """Read a JSON file and return its contents as a list of expenses."""
        file_path = os.path.join(self._get_data_dir_path(), self.filename)

        with open(file_path, 'r') as f:
            json_string = f.read()
        data = json.loads(json_string)

        expense_list = []
        # Rebuild each expense with the Expense constructor so a file
        # that was edited by hand still gets checked.
        for item in data[FilePersistenceWrapper.EXPENSES_KEY]:
            expense = Expense(item[Expense.DATE],
                              item[Expense.CATEGORY],
                              item[Expense.DESCRIPTION],
                              item[Expense.AMOUNT])
            expense_list.append(expense)
        return expense_list

    def export_expenses_to_csv(self, expense_list: List[Expense],
                               filename: str) -> str:
        """Write a list of expenses to a CSV file and return the path."""
        file_path = os.path.join(self._get_data_dir_path(), filename)

        # newline='' stops Windows from adding a blank row between
        # every expense.
        with open(file_path, 'w', newline='') as f:
            # csv.writer puts quotes around values with commas, so
            # "Dinner, drinks" stays in one Excel cell.
            writer = csv.writer(f)
            writer.writerow(FilePersistenceWrapper.CSV_HEADINGS)
            for expense in sorted(expense_list, key=get_expense_date):
                # The amount is written without a dollar sign so Excel
                # treats it as a number it can total.
                writer.writerow([expense.date, expense.category,
                                 expense.description,
                                 f'{expense.amount:.2f}'])
        return file_path

    ##### Private Utility Methods #####

    def _get_data_dir_path(self) -> str:
        """Return the path to the data directory, creating it if needed."""
        # os.path.join uses the right slash for Windows or Mac.
        data_dir_path = os.path.join(os.getcwd(), self.DATA_DIR)
        if not os.path.exists(data_dir_path):
            os.mkdir(data_dir_path)
        return data_dir_path
    