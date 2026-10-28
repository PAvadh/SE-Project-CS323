# Lab 5 — Static Code Analysis Issues Report

## Project
Supplier Purchase Order Tracker

## Tools Used
- Pylint
- Flake8
- Bandit

## Issues Identified and Fixes Applied

| Issue | Type | Line(s) | Description | Fix Approach |
|---|---|---|---|---|
| SQL query constructed using string formatting | Security — Medium | 11 | Supplier and item values were inserted directly into the SQL query, creating a potential SQL injection vulnerability. | Replaced string formatting with parameterized SQL queries using placeholders. |
| Unsafe shell command execution | Security — High | 21 | `os.system()` executed a shell command containing concatenated input, creating a potential command injection vulnerability. | Removed shell execution and used a Python print statement for the warehouse notification. |
| Broad exception silently ignored | Reliability — Low | 25–28 | `cleanup()` caught all exceptions and ignored them, potentially hiding errors. | Removed the broad exception handler so errors are not silently discarded. |
| Global variable used for order total | Code quality | 6, 9–12 | The function depended on global state, making the code harder to test and maintain. | Passed the total through function arguments and return values. |
| Inconsistent function naming | Code style | 9, 16, 20, 31 | Function names did not follow Python's `snake_case` convention. | Renamed functions to use `snake_case`. |
| Missing documentation strings | Code quality | 1, 9, 16, 20, 24, 31, 35 | The original module and functions lacked descriptive docstrings. | Added a module docstring and function docstrings. |
| Long lines and formatting violations | Code style | 5, 11, 12, 32 | Several lines exceeded the configured length limit, and an operator lacked surrounding whitespace. | Reformatted statements and corrected whitespace to satisfy Flake8. |
| Unused remarks argument | Code quality | 16 | The `remarks` argument was accepted but not used. | Updated the database schema and function to store order remarks. |

## Before and After Results

| Tool | Before | After |
|---|---|---|
| Pylint | 2.41/10 | 10.00/10 |
| Flake8 | 4 reported violations | No reported violations |
| Bandit | 3 findings | No issues identified |

## Conclusion

Static analysis identified security risks and code-quality problems in the original program. After applying the fixes, the program ran successfully, achieved a Pylint score of 10/10, passed the configured Flake8 checks, and had no findings reported by Bandit.
