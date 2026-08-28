# Contributing

Thanks for your interest in S3CUR3 PASS G3N.

## Development

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Run the test suite:

```bash
python -m unittest discover -s tests -v
```

5. Keep generated passwords, secrets, logs containing passwords, and local
environment files out of commits.
6. Open a pull request with a clear description.

## Code style

Prefer:
- Python standard library where practical
- Small, readable functions
- Clear validation
- Security-first behavior
- No hard-coded secrets
- Tests for new behavior
