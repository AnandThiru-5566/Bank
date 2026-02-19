class Account:
    def __init__(self, account_number, holder_name, balance, account_type):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
        self.account_type = account_type

    def display_details(self):
        print("\n" + "="*30)
        print("      ACCOUNT DETAILS")
        print("="*30)
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.holder_name}")
        print(f"Account Type   : {self.account_type}")
        print(f"Current Balance: ${self.balance:,.2f}")
        print("="*30)

def main():
    # Pre-loading some data for demonstration
    database = {
        "101": Account("101", "John Doe", 5000.00, "Savings"),
        "102": Account("102", "Jane Smith", 12500.50, "Current")
    }

    while True:
        print("\n1. View Account Details")
        print("2. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            acc_num = input("Enter Account Number to lookup: ")
            if acc_num in database:
                database[acc_num].display_details()
            else:
                print("Error: Account number not found.")
        
        elif choice == '2':
            print("Exiting system...")
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()