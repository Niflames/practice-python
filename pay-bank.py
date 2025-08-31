
class BankAccount:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited ${amount}. Your new balance is ${self.balance}.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew ${amount}. Your new balance is ${self.balance}.")

    def view_balance(self):
        print(f"Your balance is ${self.balance}.")

def main():
    account = BankAccount()
    while True:
        print("Hello! Welcome to Pay Bank😊.")
        print("What would you like to do?")
        print("1. Deposit💷")
        print("2. Withdraw💵")
        print("3. View Balance🤗")
        print("4. Cancel❌")

        choice = input("Enter your choice (1/2/3/4): ")

        if choice == '1':
            amount = float(input("Enter the amount to deposit: "))
            account.deposit(amount)
        elif choice == '2':
            amount = float(input("Enter the amount to withdraw: "))
            account.withdraw(amount)
        elif choice == '3':
            account.view_balance()
        elif choice == '4':
            print("Thank you for banking with AJo Bank. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

# const beneficiaries = [{name: "John", acct: 1234332}, {name: "John", acct: 1234332}]
    
# class Bank:
#     def __init__(self):
#         self.balance = 500

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited ${amount}. Your new balance is ${self.balance}.")

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient funds.")
#         else:
#             self.balance -= amount
#             print(f"Withdrew ${amount}. Your new balance is ${self.balance}.")

#     def view_balance(self):
#         print(f"Your balance is ${self.balance}.")

#     def transfer(self, recipient, amount):
#         if amount > self.balance:
#             print("Insufficient funds for transfer.")
#         else:
#             self.balance -= amount
#             recipient.balance += amount
#             print(f"Transferred ${amount} to {recipient.name}. Your new balance is ${self.balance}.")


# class BankAccount:
#     def __init__(self, name):
#         self.name = name
#         self.bank = Bank()

#     def menu(self):
#         while True:
#             print("<<<<<<<Hello! Welcome to Ajo Bank😊>>>>>>>.")
#             print("What would you like to do?")
#             print("1. Deposit")
#             print("2. Withdraw")
#             print("3. View Balance")
#             print("4. Transfer")
#             print("5. Cancel")

#             choice = input("Enter your choice from 1-5:")

#             if choice == '1':
#                 amount = float(input("Enter the amount to deposit: "))
#                 self.bank.deposit(amount)
#             elif choice == '2':
#                 amount = float(input("Enter the amount to withdraw: "))
#                 self.bank.withdraw(amount)
#             elif choice == '3':
#                 self.bank.view_balance()
#             elif choice == '4':
#                 recipient_name = input("Enter the recipient's name: ")
#                 amount = float(input("Enter the amount to transfer: "))
#                 recipient = BankAccount(recipient_name)
#                 # self.bank.transfer(recipient.bank, amount)
#             elif choice == '5':
#                 print("Thank you for banking with us. Goodbye!")
#                 break
#             else:
#                 print("Invalid choice. Please try again.")
#         else: 
#             print("Invalid choice. Please try again")




# def main():
#     user_account = BankAccount("User")
#     user_account.menu()


# if __name__ == "__main__":
#    main()




