# Expense Tracker CLI

A Python-based Command Line Expense Tracker that helps users manage their daily expenses, monitor monthly budgets, and analyze spending habits.

# Features

Core Features

Add Expenses: Add expenses with descriptions and amounts.

Update Expenses: Modify existing expense details.

Delete Expenses: Remove expenses using their IDs.

List Expenses: View all recorded expenses.

Total Summary: View the total amount spent.

Monthly Summary: View expenses for a specific month of the current year.

Additional Features

Expense Categories: Organize expenses into Food, Travel, Shopping, Bills, Entertainment, Health, Education, and Other.

Monthly Budget: Set a monthly spending limit.

Budget Alerts: Receive warnings when monthly spending exceeds the budget.

CSV Export: Export expense records into a CSV file that can be opened in Excel.

Category-wise Summary: View spending totals for each category.

Search Expenses: Find expenses using keywords.

Category Filtering: Display expenses belonging to a particular category.

# Technologies Used

Python 3

JSON for data storage

Argparse for command-line argument handling

CSV for exporting expense records

OS module for file handling

Datetime module for date management

# Project Structure

expense_tracker/
│
├── expense_tracker.py
├── expenses.json
├── budgets.json
├── expenses.csv
└── README.md

Note: The JSON and CSV data files are created automatically when required by the application.

# Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project folder

cd expense_tracker

3. Check Python installation

python --version

4. Run the application

python expense_tracker.py

# Available Commands

1. Add an Expense

python expense_tracker.py add --description "Lunch" --amount 20 --category Food

2. View All Expenses

python expense_tracker.py list

3. Filter Expenses by Category

python expense_tracker.py list --category Food

4. Search Expenses

python expense_tracker.py search --keyword Lunch

5. Update an Expense

python expense_tracker.py update --id 1 --amount 25

Update the description:

python expense_tracker.py update --id 1 --description "Dinner"

Update the category:

python expense_tracker.py update --id 1 --category Shopping

6. Delete an Expense

python expense_tracker.py delete --id 1

7. View Total Expense Summary

python expense_tracker.py summary

8. View Monthly Expense Summary

python expense_tracker.py summary --month 8

9. Set Monthly Budget

python expense_tracker.py budget --amount 5000

10. Check Monthly Budget

python expense_tracker.py check-budget

11. View Category-wise Summary

python expense_tracker.py category-summary

12. Export Expenses to CSV

python expense_tracker.py export

# Example Output

Adding an Expense

Expense added successfully (ID: 1)

Listing Expenses

ID   Date         Description       Category          Amount
---------------------------------------------------------------------------
1    2026-12-04   Lunch              Food              $20.00
2    2026-12-04   Bus Ticket         Travel            $50.00

Expense Summary

Total expenses: $70.00

Monthly Budget Warning

Monthly budget: $5000.00
Total spent: $5300.00
WARNING! Budget exceeded by $300.00

CSV Export

Expenses exported successfully to expenses.csv

# Data Storage

The application uses JSON files to store information:

expenses.json stores all expense records.

budgets.json stores monthly budget information.

expenses.csv stores exported expense records.

Data remains saved even after the application is closed.

# Project Objective
The objective of this project is to develop a simple and efficient command-line application that helps users track expenses, manage budgets, organize spending categories, and understand their spending habits.

# Author
Kilari Kinnera

# License
This project is open-source and available for learning and educational purposes.