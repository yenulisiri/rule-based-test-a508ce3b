import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI
import math

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract(self):
        result = self.calculator.subtract(10.0, 4.0)
        self.assertEqual(result, 6.0)
        self.assertEqual(self.calculator.getResult(), 6.0)

    def test_multiply(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_divide(self):
        result = self.calculator.divide(20.0, 5.0)
        self.assertEqual(result, 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_divide_by_zero(self):
        result = self.calculator.divide(10.0, 0.0)
        self.assertTrue(math.isnan(result))
        self.assertTrue(math.isnan(self.calculator.getResult()))

    def test_getResult(self):
        self.calculator.add(5.0, 2.0)
        self.assertEqual(self.calculator.getResult(), 7.0)

    def test_clear(self):
        self.calculator.add(5.0, 2.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -3.0)
        self.assertEqual(result, -8.0)
        self.assertEqual(self.calculator.getResult(), -8.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(5.0, -3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5.0, 3.0)
        self.assertEqual(result, -15.0)
        self.assertEqual(self.calculator.getResult(), -15.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_add_zero(self):
        result = self.calculator.add(5.0, 0.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5.0, 0.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5.0, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_one(self):
        result = self.calculator.divide(5.0, 1.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator

    @patch('builtins.input', side_effect=['q'])
    @patch('builtins.print')
    def test_start_quit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Exiting calculator. Goodbye!")

    @patch('builtins.input', side_effect=['c', 'q'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        mock_print.assert_any_call("Calculator state cleared. Result reset to 0.0.")

    @patch('builtins.input', side_effect=['1', '10', '5', 'q'])
    @patch('builtins.print')
    def test_start_add(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 15.0) # Default result is 0.0, then add 10 and 5

    @patch('builtins.input', side_effect=['2', '10', '5', 'q'])
    @patch('builtins.print')
    def test_start_subtract(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['3', '10', '5', 'q'])
    @patch('builtins.print')
    def test_start_multiply(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 50.0)

    @patch('builtins.input', side_effect=['4', '10', '5', 'q'])
    @patch('builtins.print')
    def test_start_divide(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 2.0)

    @patch('builtins.input', side_effect=['5', 'q'])
    @patch('builtins.print')
    def test_start_get_current_result(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with(f"The current result is: {self.calculator.getResult()}")

    @patch('builtins.input', side_effect=['invalid', 'q'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice. Please select a valid option from the menu.")

    @patch('builtins.input', side_effect=['1', 'a', '5', 'q'])
    @patch('builtins.print')
    def test_getNumberInput_invalid_input(self, mock_print, mock_input):
        with self.assertRaises(TypeError):
             self.ui.start()

    @patch('builtins.input', side_effect=['4', '10', '0', 'q'])
    @patch('builtins.print')
    def test_start_divide_by_zero(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(math.isnan(self.calculator.getResult()))
        mock_print.assert_called_with("Error: Division by zero is not allowed.")

    @patch('builtins.input', side_effect=['1', '5', '3', 'q'])
    @patch('builtins.print')
    def test_performCalculation_add(self, mock_print, mock_input):
        self.ui.performCalculation('1')
        self.assertEqual(self.calculator.getResult(),8.0)
        mock_print.assert_called_with(f"Operation completed. New current result: {8.0}")

    @patch('builtins.input', side_effect=['2', '10', '3', 'q'])
    @patch('builtins.print')
    def test_performCalculation_subtract(self, mock_print, mock_input):
        self.ui.performCalculation('2')
        self.assertEqual(self.calculator.getResult(),7.0)
        mock_print.assert_called_with(f"Operation completed. New current result: {7.0}")

    @patch('builtins.input', side_effect=['3', '5', '3', 'q'])
    @patch('builtins.print')
    def test_performCalculation_multiply(self, mock_print, mock_input):
        self.ui.performCalculation('3')
        self.assertEqual(self.calculator.getResult(),15.0)
        mock_print.assert_called_with(f"Operation completed. New current result: {15.0}")

    @patch('builtins.input', side_effect=['4', '10', '2', 'q'])
    @patch('builtins.print')
    def test_performCalculation_divide(self, mock_print, mock_input):
        self.ui.performCalculation('4')
        self.assertEqual(self.calculator.getResult(),5.0)
        mock_print.assert_called_with(f"Operation completed. New current result: {5.0}")

if __name__ == '__main__':
    unittest.main()