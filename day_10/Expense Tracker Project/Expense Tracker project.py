print("===SIMPLE EXPENSE TRACKER ===")

total_expense = 0

while True:
 expense = input("\nEnter expense amount (or type 'done' to finish): ")

 if expense.lower() == "done":
  break
 
 expense = float(expense)

 total_expense += expense

 print(f"Current Total Expense: GH₵ {total_expense}")
 
 print("\n=== EXPENSE SUMMARY ===")
 print(f"Total Expenses:GH₵ {total_expense}")

