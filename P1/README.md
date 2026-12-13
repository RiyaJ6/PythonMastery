# Savings Goal Planner

A beginner friendly Python command line project that calculates monthly savings, savings rate and the estimated time needed to reach a financial goal.

This repository is **Lesson 01** of a structured Python mastery journey. It is designed for anyone starting Python who wants to learn by building a complete, understandable project rather than memorizing isolated syntax.

---

## Output

![Savings Goal Planner terminal output showing a $10,000 savings goal](assets/screenshot.png)

---

## Project Overview

The Savings Goal Planner asks the user for basic personal and financial information, performs a set of calculations and displays a formatted report.

It demonstrates how a small Python program can:

- Collect input from a user
- Convert text into numbers
- Store values in variables
- Perform arithmetic
- Format output professionally
- Produce a useful result from simple building blocks


---

## What Has Been Built

The project includes:

- A complete Python CLI application
- User input for name, age, city, income, expenses and savings goal
- Approximate birth year calculation
- Monthly savings calculation
- Savings rate calculation
- Time to goal calculation using division, floor division and modulus
- A formatted report using f strings
- Currency and percentage formatting

---

## What You Will Learn

By reading and rebuilding this project you will practice:

### Python fundamentals

- Creating and using variables
- Working with `str`, `int`, and `float`
- Converting user input with `int()` and `float()`
- Performing arithmetic with `+`, `-`, `*`, `/`, `//` and `%`
- Formatting output with f strings
- Using format specifiers such as `:.2f` and `:.1f`

### Engineering habits

- Building a program in small stages
- Testing input types before writing calculations
- Running code frequently
- Writing clear variable names
- Documenting a project with a README
- Publishing work with Git and GitHub

### Problem solving

- Translating a real world question into calculations
- Verifying formulas with known values
- Understanding the difference between exact division, floor division and remainder

---

## Repository Navigation

```text
python-savings-planner/
├── assets/
│   └── screenshot.png   # Screenshot of the working application
├── savings_planner.py   # Main application
├── README.md            # Project documentation
├── .gitignore           # Files Git should ignore
└── LICENSE              # Open-source license
```

- Start with `savings_planner.py` to read the application.
- Open `assets/screenshot.png` to see the expected output.
- Read this README for context, setup instructions,and explanations.
- Use `.gitignore` to keep generated and private files out of version control.
- See `LICENSE` for usage permissions.

---

## Requirements

- Python 3.10 or newer
- A terminal or command prompt
- Optional: VS Code or another code editor

No third party packages are required.

---

## Setup and Run

### 1. Clone the repository

```bash
git clone [https://github.com/RiyaJ6/Project1.git](https://github.com/RiyaJ6/P1.git)
cd P1
```

### 2. Run the program

```bash
python savings_planner.py
```

On some systems, use:

```bash
python3 savings_planner.py
```

### 3. Enter values

Use the exact values from the screenshot to reproduce the documented output:

```text
Name: Amina
Age: 24
City: Dubai
Monthly income: 8000
Monthly expenses: 5500
Savings goal: 10000
```

---

## How It Works

### Birth year

```python
birth_year = CURRENT_YEAR - age
```

This estimates the birth year by subtracting age from the current year. It does not account for whether the user has had their birthday this year.

### Monthly savings

```python
monthly_savings = monthly_income - monthly_expenses
```

This calculates how much money remains after monthly expenses.

### Savings rate

```python
savings_rate = (monthly_savings / monthly_income) * 100
```

This shows monthly savings as a percentage of income.

### Time to goal

```python
months_exact = savings_goal / monthly_savings
full_months = savings_goal // monthly_savings
remaining = savings_goal % monthly_savings
```

- `/` calculates the exact number of months.
- `//` calculates how many complete months are needed.
- `%` calculates the amount left after those complete months.

### Output formatting

```python
print(f"Monthly savings    : ${monthly_savings:.2f}")
```

- `f` marks the string as an f-string.
- `{}` inserts a variable.
- `:.2f` displays two decimal places.
- `:.1f` displays one decimal place.

---

## Assumptions and Limitations

This project is intentionally simple and assumes:

- The user enters valid numeric values.
- Monthly income is greater than zero.
- Monthly expenses are lower than monthly income.
- The user wants an approximate birth year and savings timeline.

The program does not yet handle:

- Invalid text where a number is expected
- Zero or negative monthly savings
- Different currencies
- Multiple expense categories
- Exact birthday calculations
- Saved reports or persistent data

These limitations are intentional. They become the next lessons in the learning journey.

---

## Future Improvements

Planned extensions:

- Add input validation and friendly error messages
- Support multiple expense categories
- Calculate the goal date using calendar months
- Add a monthly savings breakdown
- Save reports to a JSON or CSV file
- Add automated tests with `pytest`
- Convert the program into a reusable command-line tool
- Build a web version with FastAPI

---

## Learning Reflection

After completing this project answer these questions in your own words:

1. Why does `input()` return a string?
2. When should you use `int()` instead of `float()`?
3. What is the difference between `/`, `//` and `%`?
4. What does `:.2f` do inside an f string?
5. Why is the birth year calculation only an estimate?
6. What error occurs when monthly expenses exceed monthly income and why?

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
