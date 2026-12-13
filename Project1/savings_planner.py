"""
Savings Goal Planner
Lesson 01 project for the Python Mastery Journey.

This program collects basic personal and financial information,
calculates monthly savings and estimates how long it will take
to reach a savings goal.

Concepts used: variables, input, type conversion, arithmetic and f strings.
"""
print("=" * 50)
print("SAVINGS GOAL PLANNER")
print("=" * 50)
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
monthly_income = float(input("Enter your monthly income: "))
monthly_expenses = float(input("Enter your monthly expenses: "))
savings_goal = float(input("Enter your savings goal: "))
birth_year = 2026 - age
monthly_savings = monthly_income - monthly_expenses
savings_rate = (monthly_savings / monthly_income) * 100
months_exact = savings_goal / monthly_savings
full_months = savings_goal // monthly_savings
remaining = savings_goal % monthly_savings
print()
print("=" * 50)
print("PROFILE AND SAVINGS REPORT")
print("=" * 50)
print(f"Name                : {name}")
print(f"Age                 : {age}")
print(f"City                : {city}")
print(f"Born around         : {birth_year}")
print("-"*50)
print(f"Monthly income      : ${monthly_income:.2f}")
print(f"Monthly expenses    : ${monthly_expenses:.2f}")
print(f"Monthly savings     : ${monthly_savings:.2f}")
print(f"Savings rate        : ${savings_rate:.1f}")
print("-"*50)
print(f"Goal                : ${savings_goal:.2f}")
print(f"Months needed       : ${months_exact:.2f}")
print(f"Full months         : {int(full_months)}")
print(f"Remaining amount     : ${remaining:.2f}")
print("="*50)
