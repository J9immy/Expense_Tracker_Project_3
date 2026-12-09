"""Unit tests for the Expense and Category classes."""

import unittest

from context import Category, Expense


class Test_Expense(unittest.TestCase):

    def test_valid_expense(self):
        expense = Expense('2026-11-1', 'food', ' Lunch ', '$1,012.5')
        assert expense.date == '2026-11-01'
        assert expense.category == 'Food'
        assert expense.description == 'Lunch'
        assert expense.amount == 1012.50
        assert expense.id == 0

    def test_bad_date_raises(self):
        with self.assertRaises(Exception):
            Expense('2026-13-01', 'Food', 'Lunch', '10')

    def test_bad_amount_raises(self):
        with self.assertRaises(Exception):
            Expense('2026-11-01', 'Food', 'Lunch', '-5')

    def test_blank_category_raises(self):
        with self.assertRaises(Exception):
            Expense('2026-11-01', '   ', 'Lunch', '10')

    def test_to_dict(self):
        expense = Expense('2026-11-01', 'Food', 'Lunch', 12.5)
        assert expense.to_dict() == {'date': '2026-11-01',
                                     'category': 'Food',
                                     'description': 'Lunch',
                                     'amount': 12.5}

    def test_category_name(self):
        category = Category('  travel ', 3)
        assert category.name == 'Travel'
        assert category.id == 3
        