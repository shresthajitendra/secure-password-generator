import secrets
import string
import argparse
from typing import Tuple


def generate_password(length: int = 16) -> str:
 
    # Define character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation
    
    # Ensure at least one character from each set
    password_chars = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]
    
    # Fill remaining length with random characters from all sets
    all_chars = uppercase + lowercase + digits + special
    password_chars += [secrets.choice(all_chars) for _ in range(length - 4)]
    
    # Shuffle to avoid predictable pattern
    password = ''.join(secrets.SystemRandom().sample(password_chars, len(password_chars)))
    
    return password


def calculate_strength(password: str) -> Tuple[str, int]:

    score = 0
    
    # Length check (max 30 points)
    if len(password) >= 8:
        score += 10
    if len(password) >= 12:
        score += 10
    if len(password) >= 16:
        score += 10
    
    # Character variety checks (max 70 points)
    if any(c.isupper() for c in password):
        score += 14
    if any(c.islower() for c in password):
        score += 14
    if any(c.isdigit() for c in password):
        score += 14
    if any(c in string.punctuation for c in password):
        score += 14
    
    # Bonus for mixed complexity
    if len(set(password)) > len(password) * 0.7:
        score += 14
    
    # Determine strength level
    if score >= 90:
        strength = "🔒 VERY STRONG"
    elif score >= 70:
        strength = "💪 STRONG"
    elif score >= 50:
        strength = "⚠️  MODERATE"
    elif score >= 30:
        strength = "⚠️  WEAK"
    else:
        strength = "❌ VERY WEAK"
    
    return strength, min(score, 100)


def display_password(password: str) -> None:
    """Display password with strength indicator and details."""
    strength, score = calculate_strength(password)
    
    print("\n" + "="*50)
    print("🔐 PASSWORD GENERATOR")
    print("="*50)
    print(f"\n📝 Password:   {password}")
    print(f"📏 Length:     {len(password)} characters")
    print(f"💯 Strength:   {strength} ({score}/100)")
    print("\n✓ Contains uppercase letters")
    print("✓ Contains lowercase letters")
    print("✓ Contains digits")
    print("✓ Contains special characters")
    print("\n" + "="*50 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Generate strong passwords with strength indicator"
    )
    parser.add_argument(
        '-l', '--length',
        type=int,
        default=16,
        help='Password length (default: 16)'
    )
    parser.add_argument(
        '-n', '--number',
        type=int,
        default=1,
        help='Number of passwords to generate (default: 1)'
    )
    
    args = parser.parse_args()
    
    # Validate length
    if args.length < 4:
        print("❌ Error: Password length must be at least 4 characters")
        return
    
    if args.number < 1:
        print("❌ Error: Number of passwords must be at least 1")
        return
    
    # Generate and display password(s)
    for i in range(args.number):
        password = generate_password(args.length)
        display_password(password)


if __name__ == "__main__":
    main()
