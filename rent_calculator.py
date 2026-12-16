# Input we need from the user
# Total rent amount
# Total food order for snaking
# Electricity bill
# Charge per unit
# Persons living in the hostel


## Output we need to display
# Total  amount you've to pay 

rent = int(input("Enter the hostel rent amount: "))
food = int(input("Enter the food order amount: "))
electricity_bill = int(input("Enter the electricity bill amount: "))
charge_per_unit = int(input("Enter the charge per unit: "))
persons = int(input("Enter the number of persons living in the hostel: "))

total_bill = electricity_bill * charge_per_unit

output = (food + rent + total_bill) // persons

print("Total amount you've to pay:", output)
