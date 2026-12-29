import json

try:
   with open("create.json","r") as file:
    info = json.load(file)

except FileNotFoundError:
        print("first create the json file")

def save_data():
   with open("create.json","w")as file:
    json.dump(info,file,indent=4)

print("            atm machine")

username=input("enter your username:")
password=int(input("enter your password:"))

for user in info:
 if user["username"]==username and user["password"]==password:

    print("\nLogin successful!")
    print("welcome",username)
    break

 else:

    print("\nInvalid username or password")
    create = input("Do you want to create a new account? (yes/no):")

    if create.lower() == "yes":
        username=input("enter your username:")
        password=int(input("enter your password:"))
        balance = int(input("Enter your initial balance: "))
         
        new_user = {
            "id": len(info) + 1,
            "username": username,
            "password": password,
            "balance": balance
        }

        info.append(new_user)

        save_data()

        print("\nUser created successfully!")
        print("Please run the program again and login.")
        break

    else:
        print("Thank you!")
        break

class Atm:

    def check_balance(self):
       print(f"balance:  ₹{user["balance"]}")

    def deposit(self,amount):
        user["balance"]+=amount
        print(f"Deposited ₹{amount} successful!")
        print(f"remaining balance:₹{user["balance"]}")

    def withdraw(self,amount):
        if amount > user["balance"]:
             print("insufficient balance")
        else:
             user["balance"]-=amount
             print("withdrawal succesful!")
             print("remaining balance:",user["balance"])


s1=Atm()

if user["username"]==username and user["password"]==password:

    print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
                s1.check_balance()
    elif choice == 2:
                s = int(input("Enter amount: "))
                s1.deposit(s)
                save_data()
    elif choice == 3:
                s = int(input("Enter amount: "))
                s1.withdraw(s)
                save_data()
    elif choice == 4:
            print("Thank you!")
        
    else:
            print("\n Invalid choice.\n Please select 1-5.")
            print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit")
            choice = int(input("Enter choice: "))
            
            if choice == 1:
                        s = s1.check_balance()
            elif choice == 2:
                        s = int(input("Enter amount: "))
                        s1.deposit(s)
                        save_data()
            elif choice == 3:
                        s = int(input("Enter amount: "))
                        s1.withdraw(s)
                        save_data()
            elif choice == 4:
                    print("Thank you!")


            
