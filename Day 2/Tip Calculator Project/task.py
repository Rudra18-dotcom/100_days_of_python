print("Welcome to the tip calculator!")
bill = float(input("What was the total bill"))
tip = int(input("What percentage tip would you like to give? 10 14 18"))
people = int(input("How many people to split teh bill? "))

bill_with_tip = tip / 100 * bill + bill
print(bill_with_tip)

print(round(bill_with_tip, 2))