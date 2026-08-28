# Security Policy

## Reporting a vulnerability

Please do not publicly disclose a suspected security vulnerability before it
has been reviewed.

Open a private GitHub security advisory if your repository has that feature.
Otherwise, contact the repository maintainer privately through the contact
method listed on the GitHub profile.

## Security design

S3CUR3 PASS G3N uses Python's `secrets` module for security-sensitive random
generation.

Generated passwords and session history are not intentionally written to disk.

The project does not transmit generated passwords over a network.

## Important limitation

No password generator can protect a password after it is exposed. Keep your
operating system, terminal, clipboard, browser, password manager, and other
systems secure.

For highly sensitive accounts, use a trusted password manager and enable
multi-factor authentication where available.
