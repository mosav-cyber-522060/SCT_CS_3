"""
Simple Password Strength Checker
--------------------------------
Checks a password for:
- Length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters
"""

import getpass


def evaluate_password(password: str):
    """Evaluate a password and return its properties, score and label."""
    length = len(password)

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)

    # Score from character types (0–4)
    type_score = sum([has_lower, has_upper, has_digit, has_special])

    # Score from length (0–3)
    if length < 8:
        length_score = 0
    elif length < 12:
        length_score = 1
    elif length < 16:
        length_score = 2
    else:
        length_score = 3

    score = type_score + length_score  # 0–7

    if score <= 2:
        label = "Very weak"
    elif score <= 3:
        label = "Weak"
    elif score <= 4:
        label = "Moderate"
    elif score <= 6:
        label = "Strong"
    else:
        label = "Very strong"

    feedback = []
    if length < 12:
        feedback.append("Use at least 12 characters for better security.")
    if not has_lower:
        feedback.append("Add at least one lowercase letter (a–z).")
    if not has_upper:
        feedback.append("Add at least one uppercase letter (A–Z).")
    if not has_digit:
        feedback.append("Add at least one digit (0–9).")
    if not has_special:
        feedback.append("Add at least one special character (e.g. !, @, #, ?).")

    return {
        "score": score,
        "label": label,
        "length": length,
        "has_lower": has_lower,
        "has_upper": has_upper,
        "has_digit": has_digit,
        "has_special": has_special,
        "feedback": feedback,
    }


def yes_no(value: bool) -> str:
    return "Yes" if value else "No"


def main() -> None:
    print("====================================")
    print("      Password Strength Checker     ")
    print("====================================")
    print("Your input will not be shown as you type.\n")

    try:
        password = getpass.getpass("Enter a password to evaluate: ")
    except (KeyboardInterrupt, EOFError):
        print("\nOperation cancelled.")
        return

    if not password:
        print("No password entered. Exiting.")
        return

    result = evaluate_password(password)

    print("\n---------- Result ----------")
    print(f"Strength: {result['label']} ({result['score']}/7)")
    print(f"Length  : {result['length']} characters\n")

    print("Character types present:")
    print(f"- Lowercase letters : {yes_no(result['has_lower'])}")
    print(f"- Uppercase letters : {yes_no(result['has_upper'])}")
    print(f"- Numbers           : {yes_no(result['has_digit'])}")
    print(f"- Special characters: {yes_no(result['has_special'])}")

    if result["feedback"]:
        print("\nSuggestions:")
        for item in result["feedback"]:
            print(f"- {item}")

    print("\nDone.")


if __name__ == "__main__":
    main()
