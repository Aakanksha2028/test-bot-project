# test-bot-project

This repo ships a minimal Python module that exposes a reusable `factorial` helper
and a tiny CLI wrapper. Use it whenever you need deterministic factorial logic
without pulling in external dependencies.

## Requirements
- Python 3.9+ (standard library only)
- Non-negative integer inputs; the helper raises `ValueError` for negatives and
  `TypeError` for non-integers.

## Usage
1. Calculate a factorial from the command line:
   ```bash
   python factorial.py 5
   # => 120
   ```
2. Import in other modules:
   ```python
   from factorial import factorial

   result = factorial(7)
   ```

## Testing
- Quick self-checks:
  ```bash
  python factorial.py --test
  ```
- Full suite via pytest (ensure it is installed):
  ```bash
  pytest
  ```

Both pathways validate 0!, 1!, larger inputs, and error handling so you can
trust the exported functionality.
