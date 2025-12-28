import json
import uuid
from datetime import datetime
import os


class Transaction:
    def __init__(self, transaction_type: str, amount: float, related_account: str = None, timestamp: datetime = None):
        self.transaction_type = transaction_type  # deposit, withdrawal, transfer_in, transfer_out
        self.amount = amount
        self.related_account_number = related_account  # string or None
        self.timestamp = timestamp if timestamp else datetime.now()

    def to_dict(self) -> dict:
        return {
            'timestamp': self.timestamp.isoformat(),
            'transaction_type': self.transaction_type,
            'amount': self.amount,
            'related_account_number': self.related_account_number
        }

    @staticmethod
    def from_dict(data: dict):
        timestamp = datetime.fromisoformat(data['timestamp'])
        return Transaction(
            transaction_type=data['transaction_type'],
            amount=data['amount'],
            related_account=data.get('related_account_number'),
            timestamp=timestamp
        )


class BankAccount:
    def __init__(self, name: str, initial_deposit: float, account_number: str = None, creation_date: datetime = None, balance: float = None, transactions: list = None):
        self.account_holder_name = name
        self.account_number = account_number if account_number else self._generate_account_number()
        self.balance = balance if balance is not None else initial_deposit
        self.creation_date = creation_date if creation_date else datetime.now()
        self.transactions = transactions if transactions else []

        if not transactions:
            # Initial deposit transaction if initial deposit > 0
            if initial_deposit > 0:
                self.transactions.append(Transaction("deposit", initial_deposit))

    @staticmethod
    def _generate_account_number():
        # Generate a unique account number using UUID4 (simple approach)
        return str(uuid.uuid4()).replace('-', '').upper()[:12]

    def deposit(self, amount: float) -> None:
        self.balance += amount
        tr = Transaction("deposit", amount)
        self.transactions.append(tr)

    def withdraw(self, amount: float) -> bool:
        if self.balance >= amount:
            self.balance -= amount
            tr = Transaction("withdrawal", amount)
            self.transactions.append(tr)
            return True
        else:
            return False

    def add_transaction(self, transaction: Transaction) -> None:
        # Used for transfers (transfer_in, transfer_out)
        self.transactions.append(transaction)
        # Adjust balance accordingly
        if transaction.transaction_type == "transfer_in":
            self.balance += transaction.amount
        elif transaction.transaction_type == "transfer_out":
            self.balance -= transaction.amount

    def get_balance(self) -> float:
        return self.balance

    def get_transaction_history(self) -> list:
        # Returns list of Transaction objects sorted by timestamp
        return sorted(self.transactions, key=lambda t: t.timestamp)

    def generate_statement(self) -> str:
        lines = []
        lines.append(f"Statement for Account: {self.account_number}")
        lines.append(f"Account Holder: {self.account_holder_name}")
        lines.append(f"Creation Date: {self.creation_date.strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"Current Balance: ${self.balance:.2f}")
        lines.append("Transactions:")
        lines.append("Date & Time		Type		Amount		Related Account")
        for t in self.get_transaction_history():
            dt = t.timestamp.strftime('%Y-%m-%d %H:%M:%S')
            typ = t.transaction_type
            amt = f"${t.amount:.2f}"
            related = t.related_account_number if t.related_account_number else "-"
            lines.append(f"{dt}	{typ}	{amt}	{related}")
        return '\n'.join(lines)

    def to_dict(self) -> dict:
        return {
            'account_number': self.account_number,
            'account_holder_name': self.account_holder_name,
            'balance': self.balance,
            'creation_date': self.creation_date.isoformat(),
            'transactions': [t.to_dict() for t in self.transactions]
        }

    @staticmethod
    def from_dict(data: dict):
        creation_date = datetime.fromisoformat(data['creation_date'])
        transactions = [Transaction.from_dict(t) for t in data.get('transactions', [])]
        return BankAccount(
            name=data['account_holder_name'],
            initial_deposit=0.0,
            account_number=data['account_number'],
            creation_date=creation_date,
            balance=data['balance'],
            transactions=transactions
        )


class Bank:
    def __init__(self):
        self.accounts = {}  # key: account_number, value: BankAccount

    def open_account(self, name: str, initial_deposit: float) -> BankAccount:
        new_account = BankAccount(name, initial_deposit)
        while new_account.account_number in self.accounts:
            new_account.account_number = BankAccount._generate_account_number()  # regenerate if duplicate
        self.accounts[new_account.account_number] = new_account
        return new_account

    def close_account(self, account_number: str) -> bool:
        if account_number in self.accounts:
            del self.accounts[account_number]
            return True
        return False

    def get_account(self, account_number: str) -> BankAccount or None:
        return self.accounts.get(account_number)

    def deposit(self, account_number: str, amount: float) -> bool:
        account = self.get_account(account_number)
        if account and amount > 0:
            account.deposit(amount)
            return True
        return False

    def withdraw(self, account_number: str, amount: float) -> bool:
        account = self.get_account(account_number)
        if account and amount > 0:
            return account.withdraw(amount)
        return False

    def transfer(self, from_account: str, to_account: str, amount: float) -> bool:
        if amount <= 0:
            return False
        sender = self.get_account(from_account)
        receiver = self.get_account(to_account)
        if sender is None or receiver is None or sender.account_number == receiver.account_number:
            return False
        if sender.get_balance() < amount:
            return False

        # Perform withdrawal from sender
        sender.withdraw(amount)
        # Record transfer_out transaction with related_account
        transfer_out_tr = Transaction("transfer_out", amount, related_account=to_account)
        sender.add_transaction(transfer_out_tr)

        # Perform deposit to receiver
        transfer_in_tr = Transaction("transfer_in", amount, related_account=from_account)
        receiver.add_transaction(transfer_in_tr)

        return True

    def get_balance(self, account_number: str) -> float or None:
        account = self.get_account(account_number)
        if account:
            return account.get_balance()
        return None

    def save_data(self, filepath: str) -> None:
        # Save all accounts with transactions in one JSON file
        data = {
            'accounts': [acc.to_dict() for acc in self.accounts.values()]
        }
        try:
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_data(self, filepath: str) -> None:
        if not os.path.exists(filepath):
            return
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            accounts_list = data.get('accounts', [])
            for acc_dict in accounts_list:
                account = BankAccount.from_dict(acc_dict)
                self.accounts[account.account_number] = account
        except Exception as e:
            print(f"Error loading data: {e}")


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def input_float(prompt):
    while True:
        inp = input(prompt).strip()
        try:
            value = float(inp)
            if value <= 0:
                print("Amount must be greater than zero. Try again.")
                continue
            return value
        except ValueError:
            print("Invalid number. Try again.")


def input_account_number(prompt, bank: Bank):
    while True:
        acc_num = input(prompt).strip()
        if acc_num == '':
            print("Account number cannot be empty.")
            continue
        if bank.get_account(acc_num) is None:
            print("Account not found. Try again.")
            continue
        return acc_num


def main():
    DATA_FILE = 'accounts.json'
    bank = Bank()
    bank.load_data(DATA_FILE)

    while True:
        print("\n=== Simple Banking System ===")
        print("1. Open Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Check Balance")
        print("6. View Transaction History")
        print("7. Generate Statement")
        print("8. Exit")

        choice = input("Choose an option (1-8): ").strip()

        if choice == '1':
            name = input("Enter account holder name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            initial_deposit = input_float("Enter initial deposit amount: $")
            account = bank.open_account(name, initial_deposit)
            bank.save_data(DATA_FILE)
            print(f"Account created successfully! Your account number is: {account.account_number}")

        elif choice == '2':
            acc_num = input_account_number("Enter account number to deposit to: ", bank)
            amount = input_float("Enter amount to deposit: $")
            success = bank.deposit(acc_num, amount)
            if success:
                bank.save_data(DATA_FILE)
                print(f"Deposited ${amount:.2f} successfully.")
            else:
                print("Deposit failed.")

        elif choice == '3':
            acc_num = input_account_number("Enter account number to withdraw from: ", bank)
            amount = input_float("Enter amount to withdraw: $")
            success = bank.withdraw(acc_num, amount)
            if success:
                bank.save_data(DATA_FILE)
                print(f"Withdrew ${amount:.2f} successfully.")
            else:
                print("Withdrawal failed. Check your balance.")

        elif choice == '4':
            print("Transfer Funds")
            from_acc = input_account_number("From account number: ", bank)
            to_acc = input_account_number("To account number: ", bank)
            if from_acc == to_acc:
                print("Cannot transfer to the same account.")
                continue
            amount = input_float("Enter amount to transfer: $")
            success = bank.transfer(from_acc, to_acc, amount)
            if success:
                bank.save_data(DATA_FILE)
                print(f"Transferred ${amount:.2f} successfully from {from_acc} to {to_acc}.")
            else:
                print("Transfer failed. Check accounts and balance.")

        elif choice == '5':
            acc_num = input_account_number("Enter account number to check balance: ", bank)
            balance = bank.get_balance(acc_num)
            print(f"Current balance for account {acc_num}: ${balance:.2f}")

        elif choice == '6':
            acc_num = input_account_number("Enter account number to view transactions: ", bank)
            account = bank.get_account(acc_num)
            transactions = account.get_transaction_history()
            if not transactions:
                print("No transactions found for this account.")
            else:
                print(f"Transactions for account {acc_num}:")
                print("Date & Time		Type		Amount		Related Account")
                for t in transactions:
                    dt = t.timestamp.strftime('%Y-%m-%d %H:%M:%S')
                    typ = t.transaction_type
                    amt = f"${t.amount:.2f}"
                    related = t.related_account_number if t.related_account_number else "-"
                    print(f"{dt}	{typ}	{amt}	{related}")

        elif choice == '7':
            acc_num = input_account_number("Enter account number to generate statement: ", bank)
            account = bank.get_account(acc_num)
            statement = account.generate_statement()
            print(statement)

        elif choice == '8':
            bank.save_data(DATA_FILE)
            print("Thank you for using Simple Banking System. Goodbye!")
            break

        else:
            print("Invalid option. Please enter a number between 1 and 8.")


if __name__ == '__main__':
    main()
