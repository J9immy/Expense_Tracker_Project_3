"""Lets tests import modules from the src directory."""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),
                                                '../src/')))

from expense_tracker.infrastructure_layer.category import Category
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.service_layer.app_services import AppServices
