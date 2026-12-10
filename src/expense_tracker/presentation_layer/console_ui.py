"""Contains the definition for the ConsoleUI class.

Date: 8 December 2026
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""

import os
import sys
from typing import List

from expense_tracker.infrastructure_layer.expense import (Expense,
                                                         get_expense_date)
from expense_tracker.service_layer.app_services import AppServices


class ConsoleUI():
    """A menu-driven console user interface for the Expense Tracker."""

    # Named constants make the match statement easier to read.
    # Menu Choice Constants
    _ADD_EXPENSE = '1'
    _PRINT_EXPENSES = '2'
    _FILTER_EXPENSES = '3'
    _SAVE_EXPENSES = '4'
    _OPEN_EXPENSES = '5'
    _EXPORT_CSV = '6'
    _EXIT = '7'

    # Storage Choice Constants
    _FILE = '1'
    _DATABASE = '2'
    _BOTH = '3'    

    def __init__(self, config: dict) -> None:
        """Initialize ConsoleUI object."""
        self._app_name = config['meta']['app_name']
        self.app_services = AppServices(config)

    def display_menu(self) -> None:
        """Print menu items to the console."""
        print(f'\n\t\t{self._app_name} Menu\n')
        print('\t1. Add Expense')
        print('\t2. Print Expenses')
        print('\t3. Filter Expenses')
        print('\t4. Save Expenses (File / Database / Both)')
        print('\t5. Open Expenses (File / Database)')
        print('\t6. Export Expenses To CSV')
        print('\t7. Exit')

    def process_menu_choice(self) -> None:
        """Process menu commands."""
        menu_choice = self.get_first_character('\n\tEnter Command Number: ')

        # Run the command that matches the number the user typed.
        # Anything else prints a warning.
        match menu_choice:
            case self._ADD_EXPENSE: self.add_expense()
            case self._PRINT_EXPENSES: self.print_expenses()
            case self._FILTER_EXPENSES: self.filter_expenses()
            case self._SAVE_EXPENSES: self.save_expenses()
            case self._OPEN_EXPENSES: self.open_expenses()
            case self._EXPORT_CSV: self.export_expenses()
            case self._EXIT: sys.exit()
            case _: self.print_error_message(menu_choice)

    def add_expense(self) -> None:
        """Prompt the user for a new expense and add it to the list."""
        print('\n\tAdd Expense\n')
        # If the date or amount is bad, the Expense constructor raises
        # an error. The except shows a message and nothing is added.
        try:
            expense_date = input('\tDate (yyyy-mm-dd): ')
            category = input('\tCategory: ')
            description = input('\tDescription: ')
            amount = input('\tAmount: ')
            self.app_services.add_expense(expense_date, category,
                                          description, amount)
            print('\n\tExpense added.')
        except Exception as e:
            print(f'\n\tInvalid entry: {e}')
            print('\tExpense not added.')

    def print_expenses(self) -> None:
        """Print all expenses to the console."""
        self.print_expense_report(self.app_services.get_expenses(),
                                  'All Expenses')

    def print_expense_report(self, expense_list: List[Expense],
                             title: str) -> None:
        """Print a list of expenses as a table with a total."""
        print(f'\n\t{title}\n')
        if len(expense_list) == 0:
            print('\tThere are no expenses to print.')
            return

        print(f'\t{"Date":<12}{"Category":<16}{"Description":<30}'
              f'{"Amount":>10}')
        print(f'\t{"-" * 68}')
        # sorted() prints the expenses in date order without
        # changing the original list.
        for expense in sorted(expense_list, key=get_expense_date):
            print(f'\t{self.format_expense(expense)}')
        print(f'\t{"-" * 68}')
        total = self.app_services.calculate_total(expense_list)
        print(f'\t{"Total":<58}{total:>10.2f}')
        print(f'\t{len(expense_list)} expense(s)')

    def format_expense(self, expense: Expense) -> str:
        """Return an expense as one line of text in fixed-width columns."""
        return f'{expense.date:<12}{expense.category:<16}' \
               f'{expense.description:<30}{expense.amount:>10.2f}'

    def filter_expenses(self) -> None:
        """Filter expenses by date range and/or category."""
        print('\n\tFilter Expenses')
        print('\tPress Enter to skip any filter you do not want.\n')
        try:
            start_date = input('\tStart date (yyyy-mm-dd): ').strip()
            end_date = input('\tEnd date (yyyy-mm-dd): ').strip()
            categories = self.app_services.get_categories()
            print(f'\tCategories: {", ".join(categories)}')
            category = input('\tCategory: ').strip()

            filtered_list = self.app_services.filter_expenses(
                start_date, end_date, category)

            title = 'Filtered Expenses'
            if start_date != '':
                title += f' | From {start_date}'
            if end_date != '':
                title += f' | Through {end_date}'
            if category != '':
                title += f' | Category {category.title()}'
            self.print_expense_report(filtered_list, title)
        except Exception as e:
            print(f'\n\tInvalid entry: {e}')

    def save_expenses(self) -> None:
        """Save expenses to a file, the database, or both."""
        print('\n\tSave Expenses\n')
        # Saving an empty list would erase the expenses already in
        # the database, so stop here if there is nothing to save.
        if self.app_services.get_expense_count() == 0:
            print('\tThere are no expenses to save.')
            return

        print('\t1. File')
        print('\t2. Database')
        print('\t3. Both')
        storage_choice = self.get_first_character('\n\tSave to: ')

        match storage_choice:
            case self._FILE:
                self.save_to_file()
            case self._DATABASE:
                self.save_to_database()
            case self._BOTH:
                self.save_to_file()
                self.save_to_database()
            case _:
                self.print_error_message(storage_choice)

    def save_to_file(self) -> None:
        """Save expenses to a JSON file."""
        default_filename = self.app_services.get_default_json_filename()
        filename = self.get_filename(default_filename)
        try:
            file_path = self.app_services.save_to_file(filename)
            print(f'\n\tSaved {self.app_services.get_expense_count()} '
                  f'expense(s) to:')
            print(f'\t{file_path}')
        except Exception as e:
            print(f'\n\tProblem saving file: {e}')

    def save_to_database(self) -> None:
        """Save expenses to the database."""
        try:
            database_name = self.app_services.save_to_database()
            print(f'\n\tSaved {self.app_services.get_expense_count()} '
                  f'expense(s) to the {database_name}.')
        except Exception as e:
            print(f'\n\tProblem saving to database: {e}')            

    def open_expenses(self) -> None:
        """Open expenses from a file or the database."""
        print('\n\tOpen Expenses\n')
        print('\t1. File')
        print('\t2. Database')
        storage_choice = self.get_first_character('\n\tOpen from: ')

        match storage_choice:
            case self._FILE:
                self.open_file()
            case self._DATABASE:
                self.open_database()
            case _:
                self.print_error_message(storage_choice)

    def open_file(self) -> None:
        """Open a JSON expense file."""
        default_filename = self.app_services.get_default_json_filename()
        filename = self.get_filename(default_filename)
        try:
            # Opening a file replaces the list in memory.
            count = self.app_services.open_file(filename)
            print(f'\n\tOpened {filename} with {count} expense(s).')
        # The file name the user typed does not exist.
        except FileNotFoundError:
            print(f'\n\tFile not found: {filename}')
            print('\tExpense files are kept in the data directory.')
        except Exception as e:
            print(f'\n\tProblem opening file: {e}')

    def open_database(self) -> None:
        """Load expenses from the database."""
        try:
            # Opening the database replaces the list in memory.
            count = self.app_services.open_database()
            print(f'\n\tOpened {count} expense(s) from the database.')
        except Exception as e:
            print(f'\n\tProblem opening database: {e}')

    def export_expenses(self) -> None:
        """Export expenses to a CSV file."""
        print('\n\tExport Expenses To CSV\n')
        # An export with no expenses would only hold the headings.
        if self.app_services.get_expense_count() == 0:
            print('\tThere are no expenses to export.')
            return

        default_filename = self.app_services.get_default_csv_filename()
        filename = self.get_filename(default_filename)
        try:
            file_path = self.app_services.export_to_csv(filename)
            print(f'\n\tExported {self.app_services.get_expense_count()} '
                  f'expense(s) to:')
            print(f'\t{file_path}')
        except Exception as e:
            print(f'\n\tProblem exporting file: {e}')

    def get_filename(self, default_filename: str) -> str:
        """Prompt for a file name. Return the default if none is entered."""
        filename = input(f'\tFile name [{default_filename}]: ').strip()
        if filename == '':
            filename = default_filename
        return filename

    def get_first_character(self, prompt: str) -> str:
        """Prompt the user and return the first character typed."""
        # If the user presses Enter without typing, there is no first
        # character. The except keeps the program from crashing.
        try:
            user_input = input(prompt)
            return user_input.strip()[0]
        except Exception:
            return ''

    def print_status(self) -> None:
        """Display the number of expenses currently in memory."""
        print(f'\n\tExpenses in memory: '
              f'{self.app_services.get_expense_count()}')

    def print_error_message(self, choice: str) -> None:
        """Warn of an invalid choice."""
        print(f'\tWARNING: "{choice}" is an invalid choice!')

    def pause_program(self) -> None:
        """Wait for the user so output can be read."""
        input('\n\tPress Enter to continue... ')

    def clear_screen(self) -> None:
        """Clear the terminal window."""
        match os.name:
            case 'posix':
                os.system('clear')
            case 'nt':
                os.system('cls')

    def start(self) -> None:
        """Start application processing loop."""
        # Keep showing the menu until the user picks Exit.
        while True:
            self.clear_screen()
            self.display_menu()
            self.print_status()
            self.process_menu_choice()
            self.pause_program()

# This is a long file, I may come back and break it into smaller pieces later.
# But for now I want to get the whole thing working correctly.