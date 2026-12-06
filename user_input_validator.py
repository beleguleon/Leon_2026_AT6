"""User input validation for the equipment-loan system."""


class UserInputValidator:
    """Validates lists of user-entered strings."""

    def __init__(self, name):
        self.name = name

    def validate_positive_integers(self, values):
        """Return a new list of ints for the strings that are positive integers.

        Leading/trailing spaces are ignored. Zero, negative numbers, decimals
        and non-numeric text are left out. The input list is not changed.
        """
        valid = []
        for value in values:
            text = value.strip()
            if text.isdigit() and int(text) > 0:
                valid.append(int(text))
        return valid

    def display_validation_message(self, original, valid):
        """Print a message summarising the result of a validation."""
        print(f"[{self.name}] Validation complete: "
              f"{len(valid)} of {len(original)} inputs are positive integers.")
        print(f"[{self.name}] Valid values: {valid}")