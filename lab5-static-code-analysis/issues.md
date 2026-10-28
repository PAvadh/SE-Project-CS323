# Lab 5 — Static Code Analysis Issues Report

## Project
Supplier Purchase Order Tracker

## Tools Used
- Pylint
- Flake8
- Bandit

## Issues Identified and Fixes Applied

| No. | Issue | Severity | Fix |
|---|---|---|---|
| 1 | SQL query constructed using string formatting | Medium | Used parameterized SQL queries. |
| 2 | Shell command executed using `os.system()` | High | Replaced shell execution with a Python print statement. |
| 3 | Exceptions silently ignored in cleanup | Low | Removed the broad exception handler. |
| 4 | Global variable used for order total | Code quality | Passed the total through function arguments and return values. |
| 5 | Inconsistent function naming | Code quality | Used Python's `snake_case` naming convention. |
| 6 | Missing documentation strings | Code quality | Added module and function docstrings. |
| 7 | Long lines and formatting violations | Code style | Reformatted the code to satisfy Flake8. |
| 8 | Unused import and argument | Code quality | Removed the unused import and stored order remarks in the database. |

## Before and After Results

| Tool | Before | After |
|---|---|---|
| Pylint | 2.41/10 | 10.00/10 |
| Flake8 | 4 violations | No reported violations |
| Bandit | 3 findings | No issues identified |

## Conclusion

Static analysis identified security risks and code-quality problems in the original program. After correcting the issues, the program ran successfully, achieved a Pylint score of 10/10, passed the configured Flake8 checks and had no findings reported by Bandit.