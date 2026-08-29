# stringutils

A tiny collection of string helper functions, written in Python.

## Functions

- `is_palindrome(text)` — returns `True` if `text` reads the same forwards and backwards, ignoring case and spaces.
- `count_vowels(text)` — returns the number of vowels (a, e, i, o, u) in `text`, case-insensitive.

## Usage

```python
from stringutils import is_palindrome, count_vowels

is_palindrome("Race car")   # True
count_vowels("Hello World") # 3
```

## Running tests

```bash
python3 -m unittest discover
```
