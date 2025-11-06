def calculate_tax(income):
    tax = 0

    if income > 14000:
        tax += (income - 14000) * 0.35
        income = 14000
    if income > 10000:
        tax += (income - 10000) * 0.30
        income = 10000
    if income > 7000:
        tax += (income - 7000) * 0.25
        income = 7000
    if income > 4000:
        tax += (income - 4000) * 0.20
        income = 4000
    if income > 2000:
        tax += (income - 2000) * 0.15
        income = 2000

    net_income = income + (income - 2000 if income <= 2000 else 0)  
    net_income = original_income - tax

    return tax, net_income

original_income = float(input("Enter your annual income: "))
tax, net = calculate_tax(original_income)
print(f"\nTotal tax owed: ${tax:.2f}")
print(f"Net income after tax: ${net:.2f}")
