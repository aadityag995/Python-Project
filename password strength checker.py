from getpass import getpass

COMMON_PASSWORDS = ["password", "12345678", "qwerty123", "admin123"]


def check_password(password):
    score = 0
    suggestions = []

    
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Consider using 12 or more characters.")

    
    if any(character.islower() for character in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    if any(character.isupper() for character in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    if any(character.isdigit() for character in password):
        score += 1
    else:
        suggestions.append("Add a number.")

    if any(not character.isalnum() and not character.isspace() for character in password):
        score += 1
    else:
        suggestions.append("Add a symbol, such as !, @, or #.")

    
    if password.lower() in COMMON_PASSWORDS:
        return "Weak", ["This is a commonly used password. Choose a less predictable one."]

    
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


def main():
    print("=== Password Strength Checker ===")
    print("Your password is checked on this computer and is not saved.\n")

    password = getpass("Enter a password to check: ")

    if not password:
        print("Please enter a password next time.")
        return

    strength, suggestions = check_password(password)

    print(f"\nPassword strength: {strength}")

    if suggestions:
        print("Suggestions:")
        for suggestion in suggestions:
            print(f"- {suggestion}")
    else:
        print("Good job! Your password meets all the checks.")


if __name__ == "__main__":
    main()