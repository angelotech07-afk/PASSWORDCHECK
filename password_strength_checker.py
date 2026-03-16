import re

# Constants for password criteria regex patterns
LENGTH_MIN = 8
UPPERCASE_PATTERN = r"[A-Z]"
LOWERCASE_PATTERN = r"[a-z]"
DIGIT_PATTERN = r"[0-9]"
SPECIAL_PATTERN = r"[!@#$%^&*(),.?\":{}|<>]"


def check_password_strength(password):
    """
    Evaluates the strength of a given password based on multiple criteria.

    Criteria checked:
    - Minimum length of 8 characters
    - Presence of uppercase letters
    - Presence of lowercase letters
    - Presence of digits
    - Presence of special characters

    Args:
        password (str): The password string to evaluate.

    Returns:
        str: 'Weak Password', 'Medium Password', or 'Strong Password'
    """
    score = 0

    # Check minimum length
    if len(password) >= LENGTH_MIN:
        score += 1

    # Check for uppercase letters
    if re.search(UPPERCASE_PATTERN, password):
        score += 1

    # Check for lowercase letters
    if re.search(LOWERCASE_PATTERN, password):
        score += 1

    # Check for digits
    if re.search(DIGIT_PATTERN, password):
        score += 1

    # Check for special characters
    if re.search(SPECIAL_PATTERN, password):
        score += 1

    # Determine strength based on score
    if score <= 2:
        return "Weak Password"
    elif score == 3 or score == 4:
        return "Medium Password"
    else:
        return "Strong Password"


def main():
    """
    Main function to run the password strength checker.
    Prompts the user for a password and displays its strength.
    """
    print("Password checker project by Angelo")
    print("===== Password Strength Checker =====")

    password = input("Enter your password: ")

    strength = check_password_strength(password)

    print("Password Strength:", strength)


if __name__ == "__main__":
    main()