# Lab 5: Static Code Analysis — Reflection

## 1. What is the purpose of static code analysis?

Static code analysis checks source code without executing it to identify potential bugs, security vulnerabilities and coding-style problems. In this lab, I used Pylint, Flake8 and Bandit to analyze the supplier purchase order program.

## 2. What issues did the tools identify?

Pylint identified problems such as missing docstrings, inconsistent naming, global variables and unused code. Flake8 identified long lines and formatting violations. Bandit identified a possible SQL injection vulnerability, unsafe shell command execution and a broad exception handler that silently ignored errors.

## 3. How were the issues fixed?

I replaced string-formatted SQL with parameterized queries, removed shell execution from warehouse notifications, eliminated the global dependency for the order total and improved naming and documentation. I also removed the broad exception handler, stored order remarks in the database and corrected formatting issues.

## 4. How did static analysis improve the program?

Static analysis helped me identify problems that were not obvious from simply running the program. After making the changes, the program continued to run successfully. Pylint achieved a score of 10/10, Flake8 reported no violations and Bandit identified no issues. This showed me the importance of checking code quality and security in addition to functionality.