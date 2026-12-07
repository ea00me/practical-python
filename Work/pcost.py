# pcost.py
#
# Exercise 1.27
import csv
import sys

# def portfolio_cost(filename):
#     with open(filename, 'rt') as f:
#         next(f)
#         total_cost = 0
#         for line in f:
#             row = line.split(',')
#             try:
#                 num = float(row[1])
#                 price = float(row[2]) 
#                 cost = num * price
#                 total_cost += cost   
#             except ValueError:
#                 print("Counld not parse", line)
#         return total_cost

def portfolio_cost(filename):
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        next(rows)
        total_cost = 0
        for row in rows:
            try:
                num = float(row[1])
                price = float(row[2]) 
                cost = num * price
                total_cost += cost   
            except ValueError:
                print("Counld not parse", row)
        return total_cost

if len(sys.argv) == 2:
    filename = sys.argv[1]
else:
    filename = 'Data/portfolio.csv'

cost = portfolio_cost(filename)
print(f'Total Cost: {cost}')