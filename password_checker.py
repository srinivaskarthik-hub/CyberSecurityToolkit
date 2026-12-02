def check_password(password):

    length = len(password)

    common_passwords = [
        "password",
        "password123",
        "123456",
        "12345678",
        "qwerty",
        "admin",
        "welcome",
        "letmein"
    ]

    is_common = password.lower() in common_passwords

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:

        if char.isupper():
            has_upper = True

        if char.islower():
            has_lower = True

        if char.isdigit():
            has_digit = True

        if not char.isalnum():
            has_special = True

    # Calculate score
    score = 0

    if length >= 12:
        score += 3
    elif length >= 8:
        score += 2
    elif length >= 5:
        score += 1

    if has_upper:
        score += 1

    if has_lower:
        score += 1

    if has_digit:
        score += 1

    if has_special:
        score += 1

    # Determine strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    elif score <= 6:
        strength = "Strong"
    else:
        strength = "Very Strong"

    score_percentage = int((score / 7) * 100)

    return {
        "length": length,
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_digit": has_digit,
        "has_special": has_special,
        "score": score,
        "strength": strength,
        "is_common": is_common,
        "score_percentage": score_percentage
    }