def calculate_weekly_budget(monthly_income, monthly_expenses):

    """
    Calculates weekly budget based on weekly income and monthly expenses,
    while saving 10% of the monthly income.

    Args:
        weekly_income (float): total weekly income
        monthly_expenses (float): total monthly expenses

    Returns:
        float: weekly budget
    """
    monthly_income = weekly_income * 4
    savings = 0.10 * monthly_income
    weekly_budget = (monthly_income - monthly_expenses - savings) / 4
    return weekly_budget 







