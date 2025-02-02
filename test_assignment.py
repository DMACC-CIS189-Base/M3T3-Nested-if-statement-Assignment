import pytest
import ast
import subprocess
import importlib
from unittest.mock import patch


steps_total = False
steps_tax = False
steps_subtotal = False

# Test to check for docstring
def test_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your code. Please add a docstring explaining what your code does."

# Test to check for constant named 'SALES_TAX'
def test_sales_tax_constant():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'SALES_TAX'), "DMACC Student, there does not appear to be a constant named 'SALES_TAX' in your code. Please create a constant named 'SALES_TAX' and set it to 0.06."
        assert assignment.SALES_TAX == 0.06, "DMACC Student, the constant 'SALES_TAX' should be set to 0.06."

# Test to check for variable named 'initial_price'
def test_initial_price_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'initial_price'), "DMACC Student, there does not appear to be a variable named 'initial_price' in your code. Please create a variable named 'initial_price' and set it to the user input value."

# Test to check for variable named 'subtotal'
def test_subtotal_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'subtotal'), "DMACC Student, there does not appear to be a variable named 'subtotal' in your code. Please create a variable named 'subtotal' and set it to the value of 'initial_price'."

# Test to check for variable named 'ask_cash_coupon'
def test_ask_cash_coupon_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'ask_cash_coupon'), "DMACC Student, there does not appear to be a variable named 'ask_cash_coupon' in your code. Please create a variable named 'ask_cash_coupon' and set it to the user input value."

# Test to check for variable named 'cash_coupon_amount'
def test_cash_coupon_amount_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'cash_coupon_amount'), "DMACC Student, there does not appear to be a variable named 'cash_coupon_amount' in your code. Please create a variable named 'cash_coupon_amount' and set it to the user input value if 'ask_cash_coupon' is 'yes'."

# Test to check for variable named 'ask_discount_coupon'
def test_ask_discount_coupon_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'ask_discount_coupon'), "DMACC Student, there does not appear to be a variable named 'ask_discount_coupon' in your code. Please create a variable named 'ask_discount_coupon' and set it to the user input value."

# Test to check for variable named 'discount_coupon_amount'
def test_discount_coupon_amount_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'discount_coupon_amount'), "DMACC Student, there does not appear to be a variable named 'discount_coupon_amount' in your code. Please create a variable named 'discount_coupon_amount' and set it to the user input value if 'ask_discount_coupon' is 'yes'."

# Test to check for variable named 'tax_amount'
def test_tax_amount_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'tax_amount'), "DMACC Student, there does not appear to be a variable named 'tax_amount' in your code. Please create a variable named 'tax_amount' and set it to 'subtotal' * 'SALES_TAX'."
        global steps_tax
        steps_tax = True

# Test to check for variable named 'shipping_cost'
def test_shipping_cost_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'shipping_cost'), "DMACC Student, there does not appear to be a variable named 'shipping_cost' in your code. Please create a variable named 'shipping_cost' and set it based on the value of 'subtotal'."
        global steps_subtotal
        steps_subtotal = True

# Test to check for variable named 'total'
def test_total_variable():
    inputs = ["15.99", "yes", "5", "yes", "20"]
    with patch('builtins.input', side_effect=inputs):
        import assignment
        assert hasattr(assignment, 'total'), "DMACC Student, there does not appear to be a variable named 'total' in your code. Please create a variable named 'total' and set it to 'subtotal' + 'tax_amount' + 'shipping_cost'."
        global steps_total 
        steps_total = True

# Helper function to run the assignment.py script with mocked input
# Helper function to run the assignment.py script with mocked input
def run_script_with_input(inputs):
    
    with patch('builtins.input', side_effect=inputs):
        import assignment
        importlib.reload(assignment)
        result = subprocess.run(['python', 'assignment.py'], text=True, capture_output=True)
    return result.stdout

# Test example input flow
def test_example_input_flow():
    inputs = [15.99, "yes", 5, "yes", 20]
    expected_output = "Subtotal.....$8.79\nTax..........$0.53\nShipping.....$5.95\nTotal........$15.27"
    #output = run_script_with_input(inputs)
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment) #Note to grader: This helps it re-execute
            try:
                mock_print.assert_any_call("Subtotal.....$8.79")
                mock_print.assert_any_call("Tax..........$0.53")
                mock_print.assert_any_call("Shipping.....$5.95")
                mock_print.assert_called_with("Total........$15.27")
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["15.99", "yes", "5", "yes", "20"]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
                ) from e

            
    #assert expected_output in output, f"DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."

# Test no cash coupon input flow
def test_no_cash_coupon():
    inputs = [15.99, "no", "yes", 20]
    expected_output = "Subtotal.....$12.79\nTax..........$0.77\nShipping.....$7.95\nTotal........$21.51"
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment)
            try:
                mock_print.assert_any_call("Subtotal.....$12.79")
                mock_print.assert_any_call("Tax..........$0.77")
                mock_print.assert_any_call("Shipping.....$7.95")
                mock_print.assert_called_with("Total........$21.51")
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: ["15.99", "no", "yes", "20"]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
                ) from e

# Test free shipping flow
def test_free_shipping():
    inputs = [99.99, "yes", 10, "yes", 10]
    expected_output = "Subtotal.....$80.99\nTax..........$4.86\nShipping.....$0.00\nTotal........$85.85"
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment)
            try:
                mock_print.assert_any_call("Subtotal.....$80.99")
                mock_print.assert_any_call("Tax..........$4.86")
                mock_print.assert_any_call("Shipping.....$0.00")
                mock_print.assert_called_with("Total........$85.85")
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: [99.99, "yes", 10, "yes", 10]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
                ) from e

# Test no discount code flow
def test_no_discount_code_flow():
    inputs = [49.99, "yes", 10, "no"]
    expected_output = "Subtotal.....$39.99\nTax..........$2.40\nShipping.....$11.95\nTotal........$54.34"
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment)
            try:
                mock_print.assert_any_call("Subtotal.....$39.99")
                mock_print.assert_any_call("Tax..........$2.40")
                mock_print.assert_any_call("Shipping.....$11.95")
                mock_print.assert_called_with("Total........$54.34")
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: [49.99, "yes", 10, "no"]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
                ) from e

# Test no coupon or discount flow
def test_no_coupon_or_discount():
    inputs = [10.00, "no", "no"]
    expected_output = "Subtotal.....$10.00\nTax..........$0.60\nShipping.....$7.95\nTotal........$18.55"
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment)
            try:
                mock_print.assert_any_call("Subtotal.....$10.00")
                mock_print.assert_any_call("Tax..........$0.60")
                mock_print.assert_any_call("Shipping.....$7.95")
                mock_print.assert_called_with("Total........$18.55")
            except AssertionError as e:
                actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
                raise AssertionError(
                    f'Tested using inputs: [10.00, "no", "no"]\n'
                    f"Expected print output: '{expected_output}'\n"
                    f"Actual print output: '{actual_output}'\n"
                    "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
                ) from e
