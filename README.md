💰 Smart Expense Tracker Application

Developed by: GAURAV VERMA

📌 Project Overview

The Smart Expense Tracker Application is a Python-based project designed to help users manage and track their daily expenses efficiently.

It allows users to add expenses, view all expense records, calculate summaries, filter expenses by category, generate reports, and visualize spending patterns through different charts.

The application uses CSV files to store expense data permanently, making it easy to access and manage financial records.

🎯 Objectives
To track daily expenses efficiently.
To maintain expense records using CSV files.
To calculate total and average expenses.
To categorize expenses for better financial management.
To generate expense reports automatically.
To visualize spending patterns using graphs and charts.
To provide a simple and user-friendly menu-driven interface.
✨ Features
Add Expense: Add a new expense with date, amount, category, and description.
View All Expenses: Display all recorded expenses.
Expense Summary: Calculate total expenses, average expenses, and number of transactions.
Category-wise Summary: Display total spending in each category.
Filter Expenses: Search expenses based on categories.
View Charts: Generate different graphical representations of expenses.
Generate Report: Export expense records into an expense_report.csv file.
CSV Data Management: Automatically create, load, clean, and save expense records.
📊 Categories

The application supports the following expense categories:

Food
Transport
Utilities
Shopping
Other
🛠️ Technologies Used
Technology	Purpose
Python	Main programming language
Pandas	Data handling and CSV management
NumPy	Numerical calculations
Matplotlib	Data visualization
Seaborn	Statistical data visualization
CSV	Permanent data storage
📂 Project Structure
text
Smart-Expense-Tracker/
│
├── main.py
│
├── data.csv
│
└── README.md


File Description:

main.py – Contains the complete Python application.
data.csv – Stores all expense records.
expense_report.csv – Stores the generated expense report.
README.md – Contains project information and documentation.
⚙️ Installation and Setup
Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Step 2: Clone the Repository
bash
git clone <your-repository-url>

Step 3: Navigate to the Project Directory
bash
cd Smart-Expense-Tracker

Step 4: Install Required Libraries
bash
pip install pandas numpy matplotlib seaborn

Step 5: Run the Application
bash
python main.py

🖥️ Application Menu

When you run the program, the following menu will appear:

text
===== SMART EXPENSE TRACKER =====

1. Add Expense
2. View All Expenses
3. View Summary Report
4. Filter by Category
5. View Charts
6. Generate Report
7. Exit

Enter your choice (1-7):

📈 Available Charts

The application provides four types of charts to analyze expenses:

1. Bar Chart

Displays category-wise expenses.

2. Pie Chart

Shows the percentage distribution of expenses across different categories.

3. Line Chart

Displays daily expense trends.

4. Histogram

Shows the distribution and frequency of expense amounts.

💾 Data Storage

Expense records are stored in data.csv with the following columns:

Date	Amount	Category	Description
2026-12-03	250	Food	Lunch
2026-12-03	100	Transport	Bus fare
2026-12-03	500	Shopping	Clothes

👨‍💻 AUTHOR

**GAURAV VERMA**

