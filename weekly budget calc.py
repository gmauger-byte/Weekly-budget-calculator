def calculate_weekly_budget(monthly_income, disposable_income, monthly_expenses, savings_pct=0.0):

    """
    Calculates weekly budget based on monthly income and monthly expenses,
    while saving a chosen percentage of the monthly income.

    Args:
        monthly_income (float): total monthly income
        monthly_expenses (float): total monthly expenses
        savings_percentage (float): percentage of income to save (5%, 10%, 15%, 20%, 25%)
        disposable_income (float): monthly income left after expenses

    Returns:
        float: weekly budget
    """
def calculate_weekly_budget(monthly_income, disposable_income, monthly_expenses, savings_pct=0.0):
    """Calculate a recommended weekly budget.

    Args:
        monthly_income (float): income per month
        monthly_expenses (float): total monthly expenses
        savings_pct (float): fraction of monthly income to save (e.g. 0.10 for 10%)
        disposable_income (float): monthly income left after expenses

    Returns:
        float: available weekly budget after savings and expenses
    """
    savings_amount = savings_pct * disposable_income  # calculate savings amount
    disposable_income = monthly_income - monthly_expenses # calculate disposable income
    weekly_disposable = disposable_income / 4 # calculate weekly disposable income
    weekly_budget = (weekly_disposable - savings_amount) / 4 # calculate weekly budget after savings
    return weekly_budget  # return weekly budget


if __name__ == '__main__':
    print("Welcome to your weekly budget calculator")
    # prompt user for inputs with basic validation
    while True:
        try:
            monthly_income = float(input("Enter your monthly income: ").strip())
            break
        except ValueError:
            print("Please enter a valid number for monthly income.")

    while True:
        try:
            monthly_expenses = float(input("Enter your total monthly expenses: ").strip())
            break
        except ValueError:
            print("Please enter a valid number for monthly expenses.")

    # choose savings percent
    valid_options = {'5':0.05, '10':0.10, '15':0.15, '20':0.20, '25':0.25}
    print("Choose a savings percentage: 5, 10, 15, 20, 25 (or type a custom percent)")
    while True:
        choice = input("Savings percent (e.g. 10 for 10%): ").strip()
        if choice in valid_options:
            savings_pct = valid_options[choice]
            break
        try:
            # allow custom numbers like '12.5'
            val = float(choice)
            savings_pct = val / 100.0
            break
        except ValueError:
            print("Enter one of the options or a numeric percent (e.g. 12.5).")
    
    weekly_budget = calculate_weekly_budget(monthly_income, monthly_expenses, savings_pct)
    print(f"Your weekly budget (after {savings_pct*100:.1f}% savings): ${weekly_budget:,.2f}")




    



