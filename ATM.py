balance = 10000
pin = "12345"
attempts = 0 

while attempts < 3:
    user_pin = input("Enter PIN: ")
    if user_pin == pin:
        break
    else:
        attempts += 1
        print(f"Incorrect pin. {3-attempts}attempts left.")
else:
    print("Account locked.")
    exit()

    while True:
        print("\n1. Chech balance\n2. Deposit\n3 Withdraw\n4. Exit")
        choice = input("Choose option: ")
        if choice ==