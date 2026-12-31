# Contributing to Velora Vehicle Rental

Thank you for contributing! Please follow these guidelines:

1. Create a focused feature, fix, test, or docs branch from `main`.
2. Keep pull requests small, descriptive, and scoped to one logical change.
3. Run the automated checks locally before opening a PR:
   ```bash
   python -m compileall -q core enterprise tests app.py
   python -m unittest discover -s tests -v
   ```
4. Never commit real credentials, `.env` files, or local database artifacts.
5. Update relevant documentation under `docs/` when adding or modifying module interfaces.
