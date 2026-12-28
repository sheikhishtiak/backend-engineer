"""Shift sumary: net pay and hourly rate for one work shift."""

gross_text = input("Gross pay in dollars: ")
cost_text = input("Gas and tolls in dollars: ")
hours_text = input("Hours worked: ")

gross = float(gross_text)
costs = float(cost_text)
hours = float(hours_text)

if hours <= 0:
    print("Hours worked must be greater than zero.")
elif gross < 0 or costs < 0:
    print("Gross pay and costs must be non-negative.")
else:
    net = gross - costs
    print(f"Net pay: ${net:.2f}")
    print(f"Hourly rate: ${net / hours:.2f}")
