Name = input("Enter customer name: ")
Balance = float(input("Enter initial balance: "))
Deposit = float(input("Enter deposit amount: "))
balance = Balance + Deposit
Withdrawal = float(input("Enter withdrawal amount: "))
balance = balance - Withdrawal

print("Customer Name:", Name)
print("Updated Balance:", balance)