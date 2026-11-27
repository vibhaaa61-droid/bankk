Name = input("Enter customer name: ")
Balance = float(input("Enter initial balance: "))
Deposit = float(input("Enter deposit amount: "))
balance = Balance + Deposit
Withdrawal = float(input("Enter withdrawal amount: "))
 
if balance - Withdrawal >= 2000:
    balance = balance - Withdrawal
    print("Withdrawal successful.")
else:
    print("Withdrawal failed. Minimum balance of 2000 must be maintained.")    

print("Customer Name:", Name)
print("Updated Balance:", balance)