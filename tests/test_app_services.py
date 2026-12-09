"""Unit tests for the AppServices class (file storage and filters)."""

import os
import tempfile
import unittest

from context import AppServices


def make_config(data_dir):
    """Return a config dictionary that saves files in data_dir."""
    config = {}
    config['files'] = {'data_dir': data_dir,
                       'default_json_filename': 'expenses.json',
                       'default_csv_filename': 'expenses.csv'}
    return config


class Test_AppServices(unittest.TestCase):

    def setUp(self):
        # Each test gets its own empty folder for data files.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.services = AppServices(make_config(self.temp_dir.name))
        self.services.add_expense('2026-10-03', 'Food', 'Groceries', '64.05')
        self.services.add_expense('2026-10-16', 'Travel', 'Gas', '42')
        self.services.add_expense('2026-11-01', 'food', 'Lunch', '15.50')

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_total(self):
        expenses = self.services.get_expenses()
        assert self.services.calculate_total(expenses) == 121.55

    def test_categories(self):
        assert self.services.get_categories() == ['Food', 'Travel']

    def test_filter_by_date(self):
        result = self.services.filter_expenses('2026-10-10', '2026-10-31')
        assert len(result) == 1
        assert result[0].description == 'Gas'

    def test_filter_by_category(self):
        result = self.services.filter_expenses(category='FOOD')
        assert len(result) == 2

    def test_filter_start_after_end_raises(self):
        with self.assertRaises(Exception):
            self.services.filter_expenses('2026-12-01', '2026-01-01')

    def test_save_and_open_file(self):
        path = self.services.save_to_file('test.json')
        assert os.path.exists(path)
        other = AppServices(make_config(self.temp_dir.name))
        assert other.open_file('test.json') == 3
        assert other.calculate_total(other.get_expenses()) == 121.55

    def test_export_csv(self):
        path = self.services.export_to_csv('test.csv')
        with open(path, 'r') as f:
            lines = f.read().splitlines()
        assert lines[0] == 'Date,Category,Description,Amount'
        assert len(lines) == 4

## Note: I have not yet written tests for the ConsoleUI class. It is a lot of work to test user input and output.