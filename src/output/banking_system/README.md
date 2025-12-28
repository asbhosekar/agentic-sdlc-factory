# Simple Banking System

## Project Overview and Purpose

The Simple Banking System is a command-line banking application implemented in Python that allows users to manage multiple bank accounts with essential banking operations. This system supports account creation, deposits, withdrawals, transfers between accounts, balance queries, transaction history viewing, and generating statements. It also persists account data and transactions to a JSON file for data retention across sessions.

This project demonstrates a clear object-oriented approach with classes for Transactions, BankAccount, and Bank to manage all business logic. The CLI interface makes it user-friendly for terminal use.

## Installation Instructions

1. Ensure you have Python 3.6 or higher installed.
2. Download or clone the repository containing the `bank_system.py` file.
3. No external dependencies are required as the system uses only Python's standard libraries.

To run the application, simply execute the following command in your terminal:

```bash
python bank_system.py
```

## Usage Examples

Once the application is running, you will see a menu with options:

```
=== Simple Banking System ===
1. Open Account
2. Deposit
3. Withdraw
4. Transfer
5. Check Balance
6. View Transaction History
7. Generate Statement
8. Exit
```

### Open Account

```plaintext
Choose an option (1-8): 1
Enter account holder name: John Doe
Enter initial deposit amount: $1000
Account created successfully! Your account number is: XXXXXXXXXXXX
```

### Deposit

```plaintext
Choose an option (1-8): 2
Enter account number to deposit to: XXXXXXXXXXXX
Enter amount to deposit: $500
Deposited $500.00 successfully.
```

### Withdraw

```plaintext
Choose an option (1-8): 3
Enter account number to withdraw from: XXXXXXXXXXXX
Enter amount to withdraw: $200
Withdrew $200.00 successfully.
```

### Transfer

```plaintext
Choose an option (1-8): 4
Transfer Funds
From account number: XXXXXXXXXXXX
To account number: YYYYYYYYYYYY
Enter amount to transfer: $150
Transferred $150.00 successfully from XXXXXXXXXXXX to YYYYYYYYYYYY.
```

### Check Balance

```plaintext
Choose an option (1-8): 5
Enter account number to check balance: XXXXXXXXXXXX
Current balance for account XXXXXXXXXXXX: $1150.00
```

### View Transaction History

```plaintext
Choose an option (1-8): 6
Enter account number to view transactions: XXXXXXXXXXXX
Transactions for account XXXXXXXXXXXX:
Date & Time		Type		Amount		Related Account
2023-06-01 15:00:00	deposit		$1000.00		-
2023-06-02 10:00:00	deposit		$500.00		-
2023-06-03 12:00:00	withdrawal	$200.00		-
2023-06-03 14:00:00	transfer_out	$150.00		YYYYYYYYYYYY
```

### Generate Statement

```plaintext
Choose an option (1-8): 7
Enter account number to generate statement: XXXXXXXXXXXX
Statement for Account: XXXXXXXXXXXX
Account Holder: John Doe
Creation Date: 2023-06-01 13:30:00
Current Balance: $1150.00
Transactions:
Date & Time		Type		Amount		Related Account
2023-06-01 15:00:00	deposit		$1000.00		-
2023-06-02 10:00:00	deposit		$500.00		-
2023-06-03 12:00:00	withdrawal	$200.00		-
2023-06-03 14:00:00	transfer_out	$150.00		YYYYYYYYYYYY
```

## API Reference

### Classes

#### Transaction
- **Attributes:**
  - `transaction_type` (str): Type of transaction (`deposit`, `withdrawal`, `transfer_in`, `transfer_out`)
  - `amount` (float): Transaction amount
  - `related_account_number` (str | None): Related account number for transfers
  - `timestamp` (datetime): Timestamp of transaction

- **Methods:**
  - `to_dict() -> dict`: Serialize transaction to dictionary
  - `from_dict(data: dict) -> Transaction`: Deserialize from dictionary

#### BankAccount
- **Attributes:**
  - `account_holder_name` (str): Name of account holder
  - `account_number` (str): Unique account number
  - `balance` (float): Current balance
  - `creation_date` (datetime): Account creation timestamp
  - `transactions` (list of Transaction): List of transaction records

- **Methods:**
  - `deposit(amount: float) -> None`: Deposit funds
  - `withdraw(amount: float) -> bool`: Withdraw funds if balance sufficient
  - `add_transaction(transaction: Transaction) -> None`: Add a transaction (used internally for transfers)
  - `get_balance() -> float`: Get current balance
  - `get_transaction_history() -> list`: Get sorted list of transactions
  - `generate_statement() -> str`: Generate a formatted account statement
  - `to_dict() -> dict`: Serialize account to dictionary
  - `from_dict(data: dict) -> BankAccount`: Deserialize from dictionary

#### Bank
- **Attributes:**
  - `accounts` (dict): Mapping from account numbers to BankAccount objects

- **Methods:**
  - `open_account(name: str, initial_deposit: float) -> BankAccount`: Create a new account
  - `close_account(account_number: str) -> bool`: Remove an account
  - `get_account(account_number: str) -> BankAccount | None`: Retrieve account
  - `deposit(account_number: str, amount: float) -> bool`: Deposit funds
  - `withdraw(account_number: str, amount: float) -> bool`: Withdraw funds
  - `transfer(from_account: str, to_account: str, amount: float) -> bool`: Transfer funds between accounts
  - `get_balance(account_number: str) -> float | None`: Get account balance
  - `save_data(filepath: str) -> None`: Save all accounts and transactions to JSON
  - `load_data(filepath: str) -> None`: Load accounts and transactions from JSON

## CLI Menu Options Explained

1. **Open Account**: Create a new bank account by providing a holder's name and initial deposit.
2. **Deposit**: Deposit money into an existing account by entering the account number and amount.
3. **Withdraw**: Withdraw money from an account if sufficient balance exists.
4. **Transfer**: Transfer money between two different accounts.
5. **Check Balance**: View current balance of a specified account.
6. **View Transaction History**: Display all transactions performed on an account sorted by date.
7. **Generate Statement**: Print a full account statement including account details, current balance, and all transactions.
8. **Exit**: Save data and exit the banking application.

---

Thank you for using the Simple Banking System!
