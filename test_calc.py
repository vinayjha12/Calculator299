agir.py

import sys
from pathlib import Path
import pytest
from unittest.mock import MagicMock, patch
import tkinter

# PATH SETUP — MUST COME IMMEDIATELY AFTER STANDARD IMPORTS
# This ensures project modules can be imported below

REPO_ROOT = Path(__file__).parent.parent.parent / f"Calculator"
# PROJECT_ROOT = Path(f"/home/vvdn/projects/agentic_sfit_latest/cloned_repo_cache/Calculator")
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent / "Calculator"
sys.path.insert(0, str(PROJECT_ROOT))

# NOW ADD PROJECT-SPECIFIC IMPORTS
# Example:
# from utils.authenticator import Authenticator
# from pages.devices_clients_page import DevicesClientsPage

# PATCHING RULES - FOLLOW EXACTLY:

# - When using @patch, ALWAYS patch standard library modules correctly:
#   • For json.dump/dumps → use @patch("json.dumps") or @patch("json.dump")
#   • For os.getcwd, os.makedirs → @patch("os.getcwd"), @patch("os.makedirs")
#   • For open() → @patch("builtins.open")

# - NEVER patch as 'utils.mock_dynamic_data.json' or similar
# - NEVER patch your own module for standard library calls unless it explicitly re-exports them

# Correct examples:
# @patch("json.dump")
# @patch("os.makedirs")
# @patch("builtins.open")

# Wrong:
# @patch("utils.mock_dynamic_data.json")
# @patch("utils.mock_dynamic_data.open")

# PATCHING EXAMPLES FOR THIS MODULE:
# - To mock json.dump: @patch("json.dump")
# - To mock file writing: @patch("builtins.open")
# - To mock os.makedirs: @patch("os.makedirs")
# - Never use @patch("utils.mock_dynamic_data.json")

class TestCalculator:
    @pytest.fixture
    def calculator(self):
        return Calculator()

    def test_calculator_construction(self, calculator):
        assert isinstance(calculator, Calculator)

    def test_add_to_expression(self, calculator):
        calculator.add_to_expression("1")
        assert calculator.current_expression == "1"
        calculator.add_to_expression("+")
        assert calculator.current_expression == "1+"
        calculator.add_to_expression("2")
        assert calculator.current_expression == "1+2"

    def test_append_operator(self, calculator):
        calculator.append_operator("+")
        assert calculator.current_expression == "+"
        calculator.append_operator("*")
        assert calculator.current_expression == "+*"

    def test_evaluate_valid_expression(self, calculator):
        calculator.current_expression = "2+3"
        result = calculator.evaluate()
        assert result == "5"

    def test_evaluate_invalid_expression(self, calculator):
        calculator.current_expression = "2+a"
        result = calculator.evaluate()
        assert result == "Error"

    def test_clear(self, calculator):
        calculator.current_expression = "1+2"
        calculator.total_expression = "1+2"
        calculator.clear()
        assert calculator.current_expression == ""
        assert calculator.total_expression == ""

    def test_square(self, calculator):
        calculator.current_expression = "3"
        calculator.square()
        assert calculator.current_expression == "9"

    def test_sqrt(self, calculator):
        calculator.current_expression = "9"
        calculator.sqrt()
        assert calculator.current_expression == "3.0"

    def test_update_total_label(self, calculator):
        calculator.total_expression = "1+2"
        calculator.update_total_label()
        assert calculator.total_label.cget("text") == "1 + 2"

    def test_update_label(self, calculator):
        calculator.current_expression = "1+2"
        calculator.update_label()
        assert calculator.label.cget("text") == "1+2"
