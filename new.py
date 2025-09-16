class ATM:

    def __init__(self, pin, initial_balance):
        self.__balance = initial_balance
        self.__pin = pin
        self.__wrong_pin_attempts = 0

    def _authenticate(self, entered_pin):

        if self.__wrong_pin_attempts >= 3:
            print("Your account is temporarily blocked due to too many failed PIN attempts.")
            return False
            
        if entered_pin == self.__pin:
            self.__wrong_pin_attempts = 0  # Reset attempts on successful login
            return True
        else:
            self.__wrong_pin_attempts += 1
            print("Incorrect PIN. Please try again.")
            return False

    
    
    def check_balance(self, pin):

        if self._authenticate(pin):
            print(f"Your current balance is: ${self.__balance:.2f}")

    def deposit(self, amount, pin):

        if self._authenticate(pin):
            if amount > 0:
                self.__balance += amount
                print(f"Successfully deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")
            else:
                print("Deposit amount must be a positive value.")

    def withdraw(self, amount, pin):

        if self._authenticate(pin):
            if amount > 0:
               if amount > self.__balance:
                print("Insufficient balance.")
               else:
                self.__balance -= amount
                print(f"✅ Successfully withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")

def main():

    print("Welcome to the ATM.")
    
    # Get user input for the initial setup.
    try:
        user_pin = input("Please set your 4-digit PIN: ")
        if not user_pin.isdigit() or len(user_pin) != 4:
            print("Invalid PIN. Please enter a 4-digit number.")
            return
            
        initial_balance_str = input("Please enter your starting balance: $")
        initial_balance = float(initial_balance_str)
        
        # Create an instance of the ATM class with the user's input.
        atm = ATM(user_pin, initial_balance)
        print("\nATM setup complete. You can now perform transactions.")
        
    except ValueError:
        print("Invalid input for balance. Please enter a valid number.")
        return

    while True:
        print("\n--- ATM Menu ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            pin_input = input("Enter your PIN: ")
            atm.check_balance(pin_input)
            
        elif choice == '2':
            pin_input = input("Enter your PIN: ")
            try:
                amount_input = float(input("Enter deposit amount: $"))
                atm.deposit(amount_input, pin_input)
            except ValueError:
                print("Invalid amount. Please enter a number.")
                
        elif choice == '3':
            pin_input = input("Enter your PIN: ")
            try:
                amount_input = float(input("Enter withdrawal amount: $"))
                atm.withdraw(amount_input, pin_input)
            except ValueError:
                print("Invalid amount. Please enter a number.")
                
        elif choice == '4':
            print("Thank you for using the ATM. Goodbye!👋")
            break
            
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
