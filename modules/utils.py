"""
modules/utils.py
Reusable helper functions for terminal formatting, clearing screens, and robust input validation.
"""

import os

def clear_screen():
    """Clear the terminal screen safely across operating systems."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner(title: str, subtitle: str = ""):
    """Print a standardized, clean section banner."""
    print("=" * 70)
    print(f"  {title.upper()}")
    if subtitle:
        print(f"  {subtitle}")
    print("=" * 70)

def get_validated_choice(prompt: str, min_val: int, max_val: int) -> int:
    """Prompt user for a numeric choice within a specified range, preventing menu crashes."""
    while True:
        try:
            choice_str = input(prompt).strip()
            choice = int(choice_str)
            if min_val <= choice <= max_val:
                return choice
            print(f"Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")