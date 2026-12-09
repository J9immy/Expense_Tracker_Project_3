"""Contains the definition for the Category class.

Date: 8 December 2026 (Yes, I am redoing this project from scratch.)
Project: Expense Tracker (Project 3)
Student: Jimmy Morrison
Class: IT-566: Computer Scripting Techniques
"""


def format_category_name(name: str) -> str:
    """Return a category name cleaned up and in title case."""
    if not name.strip():
        raise Exception('Category cannot be blank.')
    # title() saves food, FOOD, and Food all as "Food" so one
    # category does not end up with three spellings.
    return name.strip().title()


class Category():
    """Implements a Category entity (one row in the categories table)."""

    def __init__(self, name: str, category_id: int = 0) -> None:
        """Initialize Category object."""
        # An id of 0 means the category has not been saved to the
        # database yet. MySQL assigns the real id.
        self.id: int = category_id
        self.name: str = format_category_name(name)

    def __str__(self) -> str:
        """Return the category name."""
        return self.name

    def __repr__(self) -> str:
        """Return the category as text for debugging."""
        return f'Category(id={self.id}, name={self.name})'