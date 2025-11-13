# Predefined credentials
username = "Thabang"
password = "12345"
attempts = 3
while attempts > 0:
    user_input_username = input("enter username:")
    user_input_password = input("enter password:")
    if user_input_username == username and user_input_password:
        print("access granted!")
        break
    else:
        attempts _= 1
        print(f"incorrect credentials. {attempts} attempts left.") 
else
    print:
    print("access deneid. max attempts reached.")