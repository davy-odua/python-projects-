#Python compound interest calculator
#
# principal = float(input("Enter the principal: "))
# rate = float(input("Enter the rate: "))
# times = float(input("Enter the times in years: "))
#
# amount = (principal * (rate/100) * times) + principal
# print(f"{amount} Ksh")

principal = float(input("Enter the principal: "))
rate = float(input("Enter the rate: "))
times = int(input("Enter the times in years: "))

amount = principal * ((1 + rate /100)** times)
print(f"The balance after {times} years {amount:.2f} Ksh")














