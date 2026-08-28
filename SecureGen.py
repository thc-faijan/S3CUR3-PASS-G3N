"""
S3CUR3 PASS G3N
Advanced terminal password generator.

Security:
- Uses secrets.SystemRandom through secrets.choice/randbelow.
- Does not write generated passwords to disk.
- History is RAM-only and limited to the latest 10 passwords.
- Passwords are never printed automatically except when requested by the UI.
"""

from __future__ import annotations

import math
import secrets
import shutil
import string
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime


APP_NAME = "S3CUR3 PASS G3N by 4RT15T F41J4N"
DEFAULT_SPECIAL = "!@#$%^&*"
AMBIGUOUS_CHARS = "O0Il1"


@dataclass
class PasswordOptions:
    length: int = 20
    upper: bool = True
    lower: bool = True
    digits: bool = True
    special: bool = True
    special_chars: str = DEFAULT_SPECIAL
    avoid_ambiguous: bool = False
    exclude_chars: str = ""
    min_numbers: int = 2
    min_special: int = 2


options = PasswordOptions()

# RAM-only: newest 10 first in the UI.
history: list[dict[str, str | int]] = []


# ============================================================
# UI
# ============================================================

def clear_screen() -> None:
    print("\033[2J\033[H", end="")


def header(title: str) -> None:
    print()
    print("+" + "-" * 70 + "+")
    print("|" + APP_NAME.center(70) + "|")
    print("|" + f"•  {title}".center(70) + "|")
    print("+" + "-" * 70 + "+")


def pause() -> None:
    input("\nPress Enter to continue...")


def mark(enabled: bool) -> str:
    return "✓" if enabled else " "


def ask_int(prompt: str, minimum: int, maximum: int, current: int) -> int:
    while True:
        answer = input(f"{prompt} [{current}]: ").strip()

        if not answer:
            return current

        try:
            value = int(answer)
        except ValueError:
            print("  ! Enter a whole number.")
            continue

        if not minimum <= value <= maximum:
            print(f"  ! Enter a value from {minimum} to {maximum}.")
            continue

        return value


# ============================================================
# Character pools
# ============================================================

def cleaned(text: str) -> str:
    """Remove duplicates while preserving order."""
    return "".join(dict.fromkeys(text))


def get_pools() -> dict[str, str]:
    pools: dict[str, str] = {}

    if options.upper:
        pools["upper"] = string.ascii_uppercase
    if options.lower:
        pools["lower"] = string.ascii_lowercase
    if options.digits:
        pools["digits"] = string.digits
    if options.special:
        pools["special"] = options.special_chars

    excluded = set(options.exclude_chars)

    for name, chars in list(pools.items()):
        if options.avoid_ambiguous:
            chars = "".join(
                c for c in chars if c not in AMBIGUOUS_CHARS
            )

        chars = "".join(c for c in chars if c not in excluded)
        chars = cleaned(chars)

        if chars:
            pools[name] = chars
        else:
            del pools[name]

    return pools


def validate_options() -> tuple[bool, str]:
    if not 4 <= options.length <= 128:
        return False, "Password length must be between 4 and 128."

    if options.min_numbers < 0 or options.min_special < 0:
        return False, "Minimum values cannot be negative."

    if options.min_numbers + options.min_special > options.length:
        return False, (
            "Minimum numbers + minimum special characters "
            "cannot exceed the password length."
        )

    enabled = [
        options.upper,
        options.lower,
        options.digits,
        options.special,
    ]

    if not any(enabled):
        return False, "Enable at least one character category."

    if options.min_numbers > 0 and not options.digits:
        return False, (
            "Minimum numbers is greater than 0, but 0-9 is disabled."
        )

    if options.min_special > 0 and not options.special:
        return False, (
            "Minimum special is greater than 0, "
            "but special characters are disabled."
        )

    pools = get_pools()

    required = []
    if options.upper:
        required.append(("A-Z", "upper"))
    if options.lower:
        required.append(("a-z", "lower"))
    if options.digits:
        required.append(("0-9", "digits"))
    if options.special:
        required.append(("special", "special"))

    for display, key in required:
        if key not in pools:
            return False, (
                f"No usable {display} characters remain after "
                "your filters."
            )

    if len(set("".join(pools.values()))) < 2:
        return False, "At least two usable characters are required."

    return True, ""


# ============================================================
# Generation
# ============================================================

def generate_password() -> str:
    valid, error = validate_options()
    if not valid:
        raise ValueError(error)

    pools = get_pools()
    combined = "".join(pools.values())
    result: list[str] = []

    # These are the only mandatory category counts.
    for _ in range(options.min_numbers):
        result.append(secrets.choice(pools["digits"]))

    for _ in range(options.min_special):
        result.append(secrets.choice(pools["special"]))

    # Fill the remaining positions from all enabled categories.
    while len(result) < options.length:
        result.append(secrets.choice(combined))

    # Cryptographically secure Fisher-Yates shuffle.
    for i in range(len(result) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        result[i], result[j] = result[j], result[i]

    return "".join(result)


# ============================================================
# Strength information
# ============================================================

def effective_pool_size() -> int:
    pools = get_pools()
    return len(set("".join(pools.values())))


def estimated_entropy(password: str) -> float:
    pool_size = effective_pool_size()

    if pool_size <= 1:
        return 0.0

    # This is an idealized estimate based on the character pool.
    return len(password) * math.log2(pool_size)


def strength(entropy: float) -> str:
    if entropy < 40:
        return "WEAK"
    if entropy < 60:
        return "MODERATE"
    if entropy < 80:
        return "STRONG"
    if entropy < 100:
        return "VERY STRONG"
    return "EXCELLENT"


def strength_bar(entropy: float) -> str:
    filled = min(24, max(1, int(entropy / 6)))
    return "█" * filled + "░" * (24 - filled)


# ============================================================
# History
# ============================================================

def add_history(password: str) -> None:
    history.append({
        "password": password,
        "time": datetime.now().strftime("%H:%M:%S"),
        "length": len(password),
    })

    del history[:-10]


def show_history() -> None:
    clear_screen()
    header("HISTORY")

    if not history:
        print("\nNo passwords generated in this session.")
    else:
        print("\nLatest 10 generated passwords (RAM only)")
        print("-" * 70)

        for index, item in enumerate(reversed(history), 1):
            print(
                f"{index:>2}. {item['time']}  "
                f"[{item['length']:>3}]  {item['password']}"
            )

        print("-" * 70)
        print("History is erased automatically when SecureGen exits.")

    print("\n[C] Clear history")
    print("[B] Back")

    while True:
        choice = input("\nChoose: ").strip().lower()

        if choice == "c":
            history.clear()
            print("  ✓ History cleared.")
            pause()
            return

        if choice in ("b", ""):
            return

        print("  ! Invalid choice.")


# ============================================================
# Clipboard
# ============================================================

def copy_to_clipboard(text: str) -> bool:
    """Use native clipboard utilities when available."""
    commands = []

    if sys.platform.startswith("win"):
        commands = [["clip"]]
    elif sys.platform == "darwin":
        commands = [["pbcopy"]]
    else:
        if shutil.which("xclip"):
            commands.append(["xclip", "-selection", "clipboard"])
        if shutil.which("xsel"):
            commands.append(["xsel", "--clipboard", "--input"])

    for command in commands:
        try:
            subprocess.run(
                command,
                input=text,
                text=True,
                check=True,
            )
            return True
        except (OSError, subprocess.SubprocessError):
            continue

    return False


# ============================================================
# Options UI
# ============================================================

def display_options() -> None:
    print()
    print("Password configuration")
    print("-" * 70)
    print(f"  Length                  : {options.length}")
    print()
    print("  Character sets")
    print(f"    [{mark(options.upper)}] A-Z")
    print(f"    [{mark(options.lower)}] a-z")
    print(f"    [{mark(options.digits)}] 0-9")
    print(
        f"    [{mark(options.special)}] "
        f"{options.special_chars}"
    )
    print()
    print(f"  Minimum numbers         : {options.min_numbers}")
    print(f"  Minimum special        : {options.min_special}")
    print(
        f"  Avoid ambiguous         : "
        f"{'Yes' if options.avoid_ambiguous else 'No'}"
    )
    print(
        f"  Excluded characters     : "
        f"{options.exclude_chars or '(none)'}"
    )


def toggle_character_menu() -> None:
    while True:
        print("\nCharacter sets")
        print(f"  1. A-Z       [{mark(options.upper)}]")
        print(f"  2. a-z       [{mark(options.lower)}]")
        print(f"  3. 0-9       [{mark(options.digits)}]")
        print(f"  4. Special   [{mark(options.special)}]")
        print("  B. Back")

        choice = input("\nChoose: ").strip().lower()

        if choice == "1":
            options.upper = not options.upper
        elif choice == "2":
            options.lower = not options.lower
        elif choice == "3":
            options.digits = not options.digits
        elif choice == "4":
            options.special = not options.special
        elif choice == "b":
            return
        else:
            print("  ! Invalid choice.")


def options_menu() -> bool:
    while True:
        clear_screen()
        header("OPTIONS")
        display_options()

        print("\n" + "-" * 70)
        print("  1. Change length")
        print("  2. Toggle character sets")
        print("  3. Change minimum numbers")
        print("  4. Change minimum special")
        print("  5. Toggle avoid ambiguous")
        print("  6. Set excluded characters")
        print("  7. Set special characters")
        print("  8. Reset to defaults")
        print("  9. Save & generate")
        print("  B. Back")

        choice = input("\nChoose: ").strip().lower()

        if choice == "1":
            options.length = ask_int(
                "Length (4-128)",
                4,
                128,
                options.length,
            )

        elif choice == "2":
            toggle_character_menu()

        elif choice == "3":
            options.min_numbers = ask_int(
                "Minimum numbers",
                0,
                options.length,
                options.min_numbers,
            )

        elif choice == "4":
            options.min_special = ask_int(
                "Minimum special characters",
                0,
                options.length,
                options.min_special,
            )

        elif choice == "5":
            options.avoid_ambiguous = not options.avoid_ambiguous

        elif choice == "6":
            print(
                "\nEnter characters that must never appear."
                "\nExample: 0OIl1"
            )
            value = input(
                f"Excluded characters [{options.exclude_chars}]: "
            )
            if value:
                options.exclude_chars = cleaned(value)
            else:
                options.exclude_chars = ""

        elif choice == "7":
            print(
                "\nEnter the complete special-character set."
                "\nExample: !@#$%^&*_-+=?"
            )
            value = input(
                f"Special characters [{options.special_chars}]: "
            )
            if value:
                options.special_chars = cleaned(value)
            else:
                print("  ! Special-character set cannot be empty.")

        elif choice == "8":
            options.length = 20
            options.upper = True
            options.lower = True
            options.digits = True
            options.special = True
            options.special_chars = DEFAULT_SPECIAL
            options.avoid_ambiguous = False
            options.exclude_chars = ""
            options.min_numbers = 2
            options.min_special = 2
            print("\n  ✓ Options reset.")
            pause()

        elif choice == "9":
            valid, error = validate_options()

            if valid:
                return True

            print(f"\n  ! {error}")
            pause()

        elif choice == "b":
            return False

        else:
            print("  ! Invalid choice.")


# ============================================================
# Batch generation
# ============================================================

def batch_generate() -> None:
    clear_screen()
    header("BATCH GENERATOR")

    valid, error = validate_options()

    if not valid:
        print(f"\n  ! {error}")
        pause()
        return

    count = ask_int(
        "\nHow many passwords (1-20)",
        1,
        20,
        5,
    )

    print("\nGenerated passwords")
    print("-" * 70)

    generated = []

    for index in range(1, count + 1):
        password = generate_password()
        generated.append(password)
        add_history(password)
        print(f"{index:>2}. {password}")

    print("-" * 70)

    while True:
        print("\n[C] Copy a password")
        print("[B] Back")

        choice = input("\nChoose: ").strip().lower()

        if choice == "b":
            return

        if choice == "c":
            number = ask_int(
                "Password number",
                1,
                len(generated),
                1,
            )
            selected = generated[number - 1]

            if copy_to_clipboard(selected):
                print("  ✓ Copied to clipboard.")
            else:
                print("  ! Clipboard utility unavailable.")
            pause()
            return

        print("  ! Invalid choice.")


# ============================================================
# Main generator screen
# ============================================================

def generator_screen() -> None:
    try:
        current = generate_password()
        add_history(current)
    except ValueError as error:
        print(f"\n  ! {error}")
        pause()
        return

    while True:
        clear_screen()
        header("PASSWORD GENERATOR")

        entropy = estimated_entropy(current)

        print("\nGenerated password")
        print("-" * 70)
        print(f"  {current}")
        print("-" * 70)

        print(f"\n  Length       : {len(current)}")
        print(f"  Est. entropy : ~{entropy:.1f} bits")
        print(f"  Strength     : {strength(entropy)}")
        print(f"  Score        : [{strength_bar(entropy)}]")

        print("\nCurrent configuration")
        print(
            f"  Length {options.length} | "
            f"A-Z {'✓' if options.upper else '✗'} | "
            f"a-z {'✓' if options.lower else '✗'} | "
            f"0-9 {'✓' if options.digits else '✗'} | "
            f"Special {'✓' if options.special else '✗'}"
        )
        print(
            f"  Min numbers {options.min_numbers} | "
            f"Min special {options.min_special} | "
            f"Avoid ambiguous "
            f"{'✓' if options.avoid_ambiguous else '✗'}"
        )

        print("\n[R] Regenerate")
        print("[C] Copy")
        print("[O] Change options")
        print("[B] Back")

        choice = input("\nChoose: ").strip().lower()

        if choice == "r":
            try:
                current = generate_password()
                add_history(current)
            except ValueError as error:
                print(f"\n  ! {error}")
                pause()

        elif choice == "c":
            if copy_to_clipboard(current):
                print("\n  ✓ Password copied to clipboard.")
            else:
                print(
                    "\n  ! Clipboard support is unavailable."
                    "\n    Windows/macOS work natively; Linux may need "
                    "xclip or xsel."
                )
            pause()

        elif choice == "o":
            if options_menu():
                try:
                    current = generate_password()
                    add_history(current)
                except ValueError as error:
                    print(f"\n  ! {error}")
                    pause()

        elif choice == "b":
            return

        else:
            print("  ! Invalid choice.")
            pause()


# ============================================================
# Main menu
# ============================================================

def main() -> None:
    while True:
        clear_screen()
        header("ADVANCED PASSWORD GENERATOR")

        print()
        print("  1. Generate password")
        print("  2. Password options")
        print("  3. Generate multiple passwords")
        print("  4. History")
        print("  5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            generator_screen()
        elif choice == "2":
            options_menu()
        elif choice == "3":
            batch_generate()
        elif choice == "4":
            show_history()
        elif choice == "5":
            clear_screen()
            print(APP_NAME)
            print("Goodbye.\n")
            return
        else:
            print("\n  ! Invalid option.")
            pause()


if __name__ == "__main__":
    main()
