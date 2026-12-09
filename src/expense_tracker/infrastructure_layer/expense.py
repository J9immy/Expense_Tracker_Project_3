"""Contains the definition for the Expense class.

Date: 8 December 2026
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""

from datetime import datetime

from expense_tracker.infrastructure_layer.category import format_category_name


def validate_date(date_string: str) -> str:
    """Return date_string in yyyy-mm-dd format or raise an Exception."""
    date_parts = str(date_string).strip().split('-')
    if len(date_parts) != 3:
        raise Exception('Date must be entered as yyyy-mm-dd.')
    # Building a datetime is the real check. Python raises an
    # error for a date that does not exist, like month 13.
    try:
        year = int(date_parts[0])
        month = int(date_parts[1])
        day = int(date_parts[2])
        valid_date = datetime(year, month, day)
    except Exception:
        raise Exception(f'"{date_string}" is not a valid date. '
                        'Use yyyy-mm-dd.')
    # strftime pads the month and day with zeros, so 2026-11-1
    # is stored as 2026-11-01.
    return valid_date.strftime('%Y-%m-%d')


def validate_amount(amount_string: str) -> float:
    """Return amount_string as a positive float or raise an Exception."""
    cleaned_string = str(amount_string).strip().replace('$', '').replace(',', '')
    try:
        amount = float(cleaned_string)
    except Exception:
        raise Exception(f'"{amount_string}" is not a valid amount. '
                        'Enter a number such as 12.50.')
    if amount <= 0:
        raise Exception('Amount must be greater than zero.')
    return round(amount, 2)


def get_expense_date(expense) -> str:
    """Return the date of an expense. Used as a sort key."""
    return expense.date


class Expense():
    """Implements an Expense entity."""

    # Dictionary key names used in JSON files.
    DATE = 'date'
    CATEGORY = 'category'
    DESCRIPTION = 'description'
    AMOUNT = 'amount'

    def __init__(self, expense_date: str, category: str, description: str,
                 amount, expense_id: int = 0) -> None:
        """Initialize Expense object from validated values."""
        # Every expense is built here, whether it comes from the
        # keyboard, a JSON file, or the database, so every expense
        # gets the same checks.
        self.id: int = expense_id
        self.date: str = validate_date(expense_date)
        self.category: str = format_category_name(category)
        self.description: str = description.strip()
        self.amount: float = validate_amount(amount)

    def to_dict(self) -> dict:
        """Return the expense as a dictionary for saving to JSON."""
        expense_dict = {}
        expense_dict[Expense.DATE] = self.date
        expense_dict[Expense.CATEGORY] = self.category
        expense_dict[Expense.DESCRIPTION] = self.description
        expense_dict[Expense.AMOUNT] = self.amount
        return expense_dict

    def __str__(self) -> str:
        """Return the expense as one line of text."""
        return (f'{self.date} {self.category} {self.description} '
                f'{self.amount:.2f}')

    def __repr__(self) -> str:
        """Return the expense as text for debugging."""
        return f'Expense(id={self.id}, {self.to_dict()})'
    
# This was a bit long, but I wanted to make sure the Expense class is well defined and validated!