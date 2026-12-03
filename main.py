import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import datetime as dt
import numpy as np

print("Welcome to the Smart Expense Tracker Application")


class ExpenseTracker:

    def __init__(self, date=None, amount=0, category="", description=""):
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

        self.categories = [
            "Food", "Transport", "Utilities", "Shopping", "Other"
        ]

    def display(self):
        print(
            f"Date: {self.date} | Amount: {self.amount} | "
            f"Category: {self.category} | Description: {self.description}"
        )


class Management(ExpenseTracker):

    def __init__(self):
        super().__init__()

        self.file_name = input(
            "Enter the CSV file name (e.g., data.csv): "
        ).strip()

        self.columns = [
            "Date", "Amount", "Category", "Description"
        ]

        if self.file_name != "data.csv":
            print("Enter the valid file name (data.csv)")
            self.df = None
            return

        try:
            self.df = pd.read_csv(self.file_name)
            self.clean_data()
            print("CSV file loaded successfully!")

        except FileNotFoundError:
            self.df = pd.DataFrame(columns=self.columns)
            self.save_data()
            print("New data.csv file created!")

        except pd.errors.EmptyDataError:
            self.df = pd.DataFrame(columns=self.columns)
            self.save_data()
            print("Empty CSV file initialized successfully!")

    # Clean CSV data and remove extra columns
    def clean_data(self):

        # Standardize column names
        normalized_names = {
            str(col).strip().lower(): col
            for col in self.df.columns
        }

        cleaned_df = pd.DataFrame(index=self.df.index)

        for col in self.columns:

            key = col.lower()

            matching_columns = [
                original_col
                for normalized, original_col in normalized_names.items()
                if normalized == key
            ]

            if matching_columns:

                # Merge duplicate columns and preserve existing values
                cleaned_df[col] = (
                    self.df[matching_columns]
                    .replace(r"^\s*$", np.nan, regex=True)
                    .bfill(axis=1)
                    .iloc[:, 0]
                )

            else:
                cleaned_df[col] = np.nan

        # Remove completely empty rows
        cleaned_df = cleaned_df.dropna(how="all")

        # Convert amount into numeric values
        cleaned_df["Amount"] = pd.to_numeric(
            cleaned_df["Amount"], errors="coerce"
        )

        # Remove rows without essential information
        cleaned_df = cleaned_df.dropna(
            subset=["Date", "Amount"]
        )

        # Standardize category names
        cleaned_df["Category"] = (
            cleaned_df["Category"]
            .fillna("Other")
            .astype(str)
            .str.strip()
            .str.title()
        )

        # Keep only valid categories
        cleaned_df.loc[
            ~cleaned_df["Category"].isin(self.categories),
            "Category"
        ] = "Other"

        cleaned_df["Description"] = (
            cleaned_df["Description"].fillna("").astype(str)
        )

        # Keep exactly four columns
        self.df = cleaned_df[self.columns].reset_index(drop=True)

        # Save cleaned data
        self.save_data()

    def save_data(self):

        if self.df is not None:

            self.df = self.df[self.columns]

            self.df.to_csv(
                self.file_name,
                index=False
            )

    # Add Expense
    def add(self):

        if self.df is None:
            return

        while True:

            try:

                date = str(dt.now().date())

                amount = float(input("Enter the amount: "))

                if amount <= 0:
                    print("Enter a positive amount!")
                    continue

                print("Available Categories:", self.categories)

                category = input("Enter the category: ").strip().title()

                if category not in self.categories:
                    print("Invalid category! Saving as 'Other'.")
                    category = "Other"

                description = input("Enter the description: ")

                new_row = pd.DataFrame(
                    [[date, amount, category, description]],
                    columns=self.columns
                )

                self.df = pd.concat(
                    [self.df, new_row],
                    ignore_index=True
                )

                self.save_data()

                print("Expense added and saved successfully!")
                break

            except ValueError:
                print("Enter a valid amount!")

    # View All Expenses
    def view_expenses(self):

        if self.df is None:
            return

        print("\n========== ALL EXPENSES ==========")

        if self.df.empty:
            print("No expenses added yet.")

        else:
            print(self.df.to_string(index=False))

    # Expense Summary
    def get_summary(self):

        if self.df is None or self.df.empty:
            print("No expenses available!")
            return

        amounts = self.df["Amount"].to_numpy()

        total = np.sum(amounts)
        average = np.mean(amounts)

        print("\n========== EXPENSE SUMMARY ==========")

        print("Total Expenses    :", total)
        print(f"Average Expense   : {average:.2f}")
        print("Number of Expenses:", len(self.df))

        print("\nTotal by Category:")

        print(
            self.df.groupby("Category")["Amount"].sum()
        )

    # Filter Expenses
    def filter_expenses(self, condition):

        if self.df is None:
            return

        filtered_df = self.df[
            self.df["Category"].str.lower()
            == condition.strip().lower()
        ]

        if filtered_df.empty:
            print("No matching expenses found!")

        else:
            print("\n========== FILTERED EXPENSES ==========")
            print(filtered_df.to_string(index=False))

    # Generate Report
    def generate_report(self):

        if self.df is None or self.df.empty:
            print("No expenses available for report!")
            return

        print("\n========== EXPENSE REPORT ==========")

        print("Total Expense:", self.df["Amount"].sum())

        print(
            "Average Expense:",
            self.df["Amount"].mean()
        )

        print(
            "Highest Expense:",
            self.df["Amount"].max()
        )

        print(
            "Lowest Expense:",
            self.df["Amount"].min()
        )

        print("\nCategory Wise Report:")

        print(
            self.df.groupby("Category")["Amount"].sum()
        )

        self.df[self.columns].to_csv(
            "expense_report.csv",
            index=False
        )

        print("\nReport saved as expense_report.csv")

    # Show Charts
    def show_charts(self):

        if self.df is None or self.df.empty:
            print("Please add expenses first to view charts.")
            return

        print("\n===== SELECT CHART TYPE =====")

        print("1. Bar Chart (Category Wise Expense)")
        print("2. Pie Chart (Expense Percentage)")
        print("3. Line Chart (Daily Expense)")
        print("4. Histogram (Expense Distribution)")

        chart_choice = input("Enter your chart choice (1-4): ")

        cat_total = self.df.groupby("Category")["Amount"].sum()

        if chart_choice == "1":

            plt.figure(figsize=(8, 5))

            sns.barplot(
                x=cat_total.index,
                y=cat_total.values
            )

            plt.title("Category Wise Expense")
            plt.xlabel("Category")
            plt.ylabel("Amount")
            plt.xticks(rotation=30)
            plt.tight_layout()
            plt.show()

        elif chart_choice == "2":

            plt.figure(figsize=(7, 7))

            plt.pie(
                cat_total.values,
                labels=cat_total.index,
                autopct="%1.1f%%"
            )

            plt.title("Expense Percentage")
            plt.tight_layout()
            plt.show()

        elif chart_choice == "3":

            plt.figure(figsize=(8, 5))

            date_data = self.df.copy()

            date_data["Date"] = pd.to_datetime(
                date_data["Date"], errors="coerce"
            )

            date_total = (
                date_data.groupby("Date")["Amount"]
                .sum()
                .sort_index()
            )

            plt.plot(
                date_total.index,
                date_total.values,
                marker="o"
            )

            plt.title("Daily Expense")
            plt.xlabel("Date")
            plt.ylabel("Amount")
            plt.xticks(rotation=30)
            plt.tight_layout()
            plt.show()

        elif chart_choice == "4":

            plt.figure(figsize=(8, 5))

            plt.hist(
                self.df["Amount"],
                bins=5,
                edgecolor="black"
            )

            plt.title("Expense Distribution")
            plt.xlabel("Amount")
            plt.ylabel("Frequency")
            plt.tight_layout()
            plt.show()

        else:
            print("Invalid chart choice! Please select between 1 and 4.")


# Main Program
s2 = Management()

while True:

    print("\n===== SMART EXPENSE TRACKER =====")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary Report")
    print("4. Filter by Category")
    print("5. View Charts")
    print("6. Generate Report")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        s2.add()

    elif choice == "2":
        s2.view_expenses()

    elif choice == "3":
        s2.get_summary()

    elif choice == "4":
        cat = input("Enter category to filter: ")
        s2.filter_expenses(cat)

    elif choice == "5":
        s2.show_charts()

    elif choice == "6":
        s2.generate_report()

    elif choice == "7":
        print("Thank you! Exiting program.")
        break

    else:
        print("Invalid choice! Please select between 1 and 7.")