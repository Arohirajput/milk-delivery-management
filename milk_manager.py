print("MILK DELIVERY MANAGEMENT SYSTEM")

name = input("Enter customer name: ")
milk = float(input("Enter amount of milk delivered (in liters): "))
rate = float(input("Enter rate per liter: "))
days = int(input("Enter number of days for delivery: "))

total_cost = milk * rate * days

print("\n---- MILK BILL ----")
print(f"Customer Name: {name}")
print(f"Amount of Milk Delivered: {milk} liters")
print(f"Rate per Liter: ${rate:.2f}")
print(f"Number of Days: {days}")
print(f"Total Cost: ${total_cost:.2f}")

payment = input("Payment done? (yes/no): ")

if payment.lower() == "yes":
    print("Payment received. Thank you!")
else:
    print("Payment pending. Please make the payment at the earliest.")

    print("\nThank you for using the Milk Delivery Management System!")

