"""Defines the ExpenseStore abstract base class.

Date: 8 December 2026
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""

from abc import ABC, abstractmethod
from typing import List

from expense_tracker.infrastructure_layer.expense import Expense


class ExpenseStore(ABC):
    """Lists the methods every expense storage class must provide.

    FilePersistenceWrapper and MySQLPersistenceWrapper both extend
    this class, so the service layer can save and load expenses the
    same way no matter where they are stored.
    """

    @abstractmethod
    def save_expenses(self, expense_list: List[Expense]) -> str:
        """Save a list of expenses and return where they were saved."""

    @abstractmethod
    def load_expenses(self) -> List[Expense]:
        """Load and return a list of expenses."""
