"""Demonstration of UserInputValidator."""

from user_input_validator import UserInputValidator

# Two separate validator instances
loan_days_validator = UserInputValidator("Loan days")
quantity_validator = UserInputValidator("Quantity")

# Example user inputs (strings, as typed into a form)
loan_days_input = ["1", "7", "0", "-2", "2.5", "abc", " 3 "]
quantity_input = ["10", "", "4", "five", "+6", "25"]

# Validate with both instances
loan_days_result = loan_days_validator.validate_positive_integers(loan_days_input)
quantity_result = quantity_validator.validate_positive_integers(quantity_input)

# Display the results
loan_days_validator.display_validation_message(loan_days_input, loan_days_result)
quantity_validator.display_validation_message(quantity_input, quantity_result)