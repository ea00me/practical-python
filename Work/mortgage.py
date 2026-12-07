# mortgage.py
#
# Exercise 1.7
principal = 500000.0
rate = 0.05
payment = 2684.11
total_paid = 0.0
total_months = 0
extra_payment = 1000.0
extra_payment_start_month = 61
extra_payment_end_month = 108

# while principal > 0:
#     total_months += 1
#     current_payment = payment + (extra_payment if total_months <=12 else 0.0)
#     principal = principal * (1+rate/12) - current_payment
#     total_paid += current_payment

    # if total_months <= 12:
    #     principal = principal * (1+rate/12) - payment - extra_payment
    #     total_paid += payment + extra_payment
    # else:
    #     principal = principal * (1+rate/12) - payment
    #     total_paid += payment

while principal > 0:
    total_months += 1
    current_payment = payment + (extra_payment if extra_payment_start_month <= total_months <= extra_payment_end_month else 0.0)
    principal = principal * (1+rate/12)
    if principal < current_payment:
        current_payment = principal
    principal -= current_payment
    total_paid += current_payment
    print(f'{total_months} {total_paid:0.2f} {principal:0.2f}')

print(f'Total paid: {total_paid:0.2f}')
print(f'Months required: {total_months}')