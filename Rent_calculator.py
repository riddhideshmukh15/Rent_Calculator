
print("========== RENT CALCULATOR ==========")

while True:

    rent = float(input("\nEnter hostel/flat rent: "))
    food = float(input("Enter total food expense: "))
    electricity_units = float(input("Enter electricity units consumed: "))
    charge_per_unit = float(input("Enter charge per electricity unit: "))
    extra_expense = float(input("Enter extra expenses: "))
    persons = int(input("Enter number of persons: "))

    if persons <= 0:
        print("Number of persons must be greater than 0.")
        continue

    electricity_bill = electricity_units * charge_per_unit
    total_bill = rent + food + electricity_bill + extra_expense
    each_person = total_bill / persons

    print("\n========== BILL SUMMARY ==========")
    print("Rent              :", round(rent, 2))
    print("Food Expense      :", round(food, 2))
    print("Electricity Bill  :", round(electricity_bill, 2))
    print("Extra Expenses    :", round(extra_expense, 2))
    print("----------------------------------")
    print("Total Bill        :", round(total_bill, 2))
    print("Number of Persons :", persons)
    print("Each Person Pays  :", round(each_person, 2))
    
    paid_count = 0
    unpaid_count = 0

    print("\n========== PAYMENT STATUS ==========")

    for i in range(persons):
        name = input(f"\nEnter person {i+1} name: ")

        status = input("Has paid? (yes/no): ").lower()

        if status == "yes":
            print(name, "- Paid")
            paid_count += 1

        else:
            print(name, "- Not Paid")
            unpaid_count += 1

    print("\n========== PAYMENT REPORT ==========")
    print("Total Persons :", persons)
    print("Paid Persons  :", paid_count)
    print("Unpaid Persons:", unpaid_count)
    

    again = input("\nDo you want to calculate another bill? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using Rent Calculator!")
        break
