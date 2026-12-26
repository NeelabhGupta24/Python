#----------Tip Calculator----------#
total = float(input("What was the total bill?\n"))
people = float(input("How many people are splitting the bill?\n"))
tip = float(input("What percentage tip do you want to give?\n"))
cost_per_person = (total*(1+(tip/100)))/people
print(f"Each person should pay {cost_per_person:.2f}")