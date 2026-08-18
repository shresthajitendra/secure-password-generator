# Secure Password Generator

A secure, lightweight, and user-friendly command-line tool written in Python. This project leverages Python's cryptographically secure pseudo-random number generator (`secrets` module) to create robust passwords, complete with a built-in scoring algorithm to analyze and rate password strength.

## Key Features

*   **Cryptographically Secure:** Uses Python's `secrets` module, making it safe for generating production-grade, highly unpredictable passwords.
*   **Guaranteed Complexity:** Automatically mandates and includes at least one uppercase letter, lowercase letter, digit, and special character.
*   **Customizable Length & Batch Generation:** Easily configure password lengths via flags and generate multiple passwords simultaneously.
*   **Advanced Strength Analyzer:** Evaluates generated passwords using length thresholds, character variety checks, and uniqueness metrics to deliver an accurate score out of `100` alongside categorized strength indicators (e.g., `VERY STRONG`, `STRONG`, `MODERATE`).
*   **Clean CLI Interface:** Styled with intuitive formatting and clear visual feedback for terminal users.

## Usage

### Prerequisites
*   Python 3.x installed on your system.

### Running the Script

You can customize the output using optional flags:

*   `-l`, `--length`: Specify the length of the password (default is `16`, minimum is `4`).
*   `-n`, `--number`: Specify how many passwords to generate (default is `1`).

**Default usage:**
```bash
python password_generator.py
