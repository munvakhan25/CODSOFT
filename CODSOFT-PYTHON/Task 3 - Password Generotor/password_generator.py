import random
import string
import time
from typing import Literal
def slow_print(text: str, delay: float = 0.02) -> None:
    """Slowly print text (used only in interactive mode)."""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()
def _pool_for_mode(mode: Literal["A", "B", "C"]) -> str:
    """Return the character pool for the given complexity mode.
    A -> letters only
    B -> letters + digits
    C -> letters + digits + symbols
    """
    if mode == "A":
        return string.ascii_letters
    if mode == "B":
        return string.ascii_letters + string.digits
    return string.ascii_letters + string.digits + "!@#$%&*?/"
def generate_password(length: int, mode: str = "C") -> str:
    """Generate a password of the given length and complexity mode.

    - length must be >= 1
    - mode may be 'A', 'B', or 'C' (case-insensitive). Unknown modes default to 'C'.

    Returns the generated password string.
    """
    if length < 1:
        raise ValueError("length must be >= 1")
    mode_up = mode.strip().upper()
    pool = _pool_for_mode(mode_up)
    required = []
    if mode_up == "A":
        required = [string.ascii_letters]
    elif mode_up == "B":
        required = [string.ascii_letters, string.digits]
    else: 
        required = [string.ascii_letters, string.digits, "!@#$%&*?/"]
    if length < len(required):
        raise ValueError(f"length must be at least {len(required)} for mode {mode_up}")
    pwd_chars = [random.choice(charset) for charset in required]
    remaining = length - len(pwd_chars)
    pwd_chars += [random.choice(pool) for _ in range(remaining)]
    random.shuffle(pwd_chars)
    return "".join(pwd_chars)
def _interactive_main() -> None:
    slow_print("\n--- Password Generator ---\n")
    while True:
        length_input = input("Enter how long the password should be: ")

        if length_input.isdigit() and int(length_input) >= 4:
            length = int(length_input)
            break
        else:
            print("Invalid input. Length must be a number and at least 4.")
    print("\nChoose password style:")
    print("  A. Letters only")
    print("  B. Letters and Numbers")
    print("  C. Strong (Letters, Numbers, Symbols)")
    complexity = input("\nEnter A, B, or C: ").strip().upper()
    if complexity not in ("A", "B", "C"):
        slow_print("\nInvalid choice. Defaulting to strongest mode...\n")
        complexity = "C"
    final_password = generate_password(length, complexity)
    slow_print("\nGenerating password...", delay=0.05)
    time.sleep(0.4)
    print("\nYour secure password is:")
    print("--------------------------------")
    print(final_password)
    print("--------------------------------\n")
if __name__ == "__main__":
    _interactive_main()