# 🔐 S3CUR3 PASS G3N by 4RT15T F41J4N

A secure, flexible, terminal-based password generator built with Python's standard library.

[![Tests](https://github.com/USERNAME/REPOSITORY/actions/workflows/tests.yml/badge.svg)](https://github.com/USERNAME/REPOSITORY/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> Replace `USERNAME/REPOSITORY` in the badge URLs after creating your GitHub repository.

## ✨ Features

- 🔢 Password length: **4–128**
- 🔠 Independent `A-Z`, `a-z`, `0-9`, and special-character controls
- ➕ Adjustable minimum numbers
- ➕ Adjustable minimum special characters
- 🚫 Avoid ambiguous characters such as `O`, `0`, `I`, `l`, and `1`
- 🚷 Custom excluded characters
- 🔣 Custom special-character set
- 🔐 Cryptographically secure generation with Python `secrets`
- 🔀 Secure Fisher–Yates shuffle
- 📊 Estimated entropy in bits
- 💪 Strength classification and visual indicator
- 🔄 Regenerate instantly
- 📋 Copy to clipboard
- ⚡ Generate multiple passwords at once
- 🕘 Session history: latest 10 passwords
- 🗑️ Clear history
- ♻️ Reset settings
- 🧪 Automated test suite
- 🤖 GitHub Actions CI
- 📦 No third-party Python dependencies

## Motivation
## Quick Starts
## Usage
## Contributing

## 🖥️ Interface

```text
+----------------------------------------------------------------------+
|                     S3CUR3 PASS G3N by 4RT15T F41J4N                |
|                       •  PASSWORD GENERATOR                         |
+----------------------------------------------------------------------+

Generated password
----------------------------------------------------------------------
  xK7@pQ9#mL2$vR8!wN4z
----------------------------------------------------------------------

  Length       : 20
  Est. entropy : ~131.1 bits
  Strength     : EXCELLENT

[R] Regenerate
[C] Copy
[O] Change options
[B] Back
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
```

No package installation is required.

## ▶️ Usage

```bash
python S3CUR3 PASS G3N.py
```

On systems where Python 3 is exposed as `python3`:

```bash
python3 S3CUR3 PASS G3N.py
```

## ⚙️ Password configuration

You can independently choose:

```text
A-Z        [✓]
a-z        [✓]
0-9        [✓]
Special    [✓]

Length              20
Minimum numbers      2
Minimum special      2
Avoid ambiguous      Yes/No
Excluded characters  custom
```

### Minimum requirements

Minimum numbers and minimum special characters are actual minimum counts.

For example:

```text
Length:              24
Minimum numbers:      5
Minimum special:      4
```

The generated password contains at least 5 numbers and at least 4 special characters.

## 🛡️ Security design

S3CUR3 PASS G3N uses Python's `secrets` module instead of the non-security-oriented
`random` module.

Generated passwords are not intentionally stored on disk.

The history feature is **RAM-only** and keeps at most the latest 10 generated
passwords. It disappears when the program exits.

The project does not intentionally transmit generated passwords over a network.

### Entropy estimate

The displayed entropy is an idealized theoretical estimate based on the effective
character pool and password length:

```text
entropy ≈ length × log2(character_pool_size)
```

It is a useful comparison metric, not a guarantee of real-world security.

## 📋 Clipboard

- Windows: built-in `clip`
- macOS: `pbcopy`
- Linux: `xclip` or `xsel`

If no supported clipboard utility is available, S3CUR3 PASS G3N does not require it;
you can still use the terminal output.

## 🧪 Testing

Run all tests:

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow automatically tests the project across supported
Python versions.

## 📁 Project structure

```text
S3CUR3 PASS G3N/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── workflows/
│   │   └── tests.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── tests/
│   └── test_securegen.py
├── S3CUR3 PASS G3N.py
├── README.md
├── SECURITY.md
├── CONTRIBUTING.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## ⚠️ Responsible use

Use generated passwords for legitimate account-security purposes.

Never commit real passwords, API keys, authentication tokens, recovery codes,
or other secrets to source control.

For important accounts, use a reputable password manager and enable
multi-factor authentication where possible.

## 📜 License

MIT License.
