
import pytest
import os
import json
from datetime import datetime, timedelta
from bank_system import Transaction, BankAccount, Bank


class TestTransaction:
    def test_transaction_creation_and_attributes(self):
        now = datetime.now()
        tr = Transaction('deposit', 100.0, '1234567890', now)
        assert tr.transaction_type == 'deposit'
        assert tr.amount == 100.0
        assert tr.related_account_number == '1234567890'
        assert tr.timestamp == now

    def test_to_dict_and_from_dict(self):
        tr = Transaction('withdrawal', 50.5, '0987654321')
        d = tr.to_dict()
        assert 'timestamp' in d
        assert d['transaction_type'] == 'withdrawal'
        assert d['amount'] == 50.5
        assert d['related_account_number'] == '0987654321'

        tr2 = Transaction.from_dict(d)
        assert tr2.transaction_type == tr.transaction_type
        assert tr2.amount == tr.amount
        assert tr2.related_account_number == tr.related_account_number
        assert isinstance(tr2.timestamp, datetime)


class TestBankAccount:
    def test_account_creation_with_initial_deposit(self):
        acc = BankAccount('Alice', 200.0)
        assert acc.account_holder_name == 'Alice'
        assert isinstance(acc.account_number, str)
        assert acc.balance == 200.0
        assert len(acc.transactions) == 1
        assert acc.transactions[0].transaction_type == 'deposit'
        assert acc.transactions[0].amount == 200.0

    def test_account_creation_no_initial_deposit(self):
        acc = BankAccount('Bob', 0.0)
        assert acc.balance == 0.0
        assert len(acc.transactions) == 0

    def test_deposit_increases_balance_and_records_transaction(self):
        acc = BankAccount('Carol', 100.0)
        acc.deposit(50.0)
        assert acc.balance == 150.0
        last_tr = acc.transactions[-1]
        assert last_tr.transaction_type == 'deposit'
        assert last_tr.amount == 50.0

    def test_withdraw_decreases_balance_and_records_transaction(self):
        acc = BankAccount('Dave', 150.0)
        success = acc.withdraw(75.0)
        assert success is True
        assert acc.balance == 75.0
        last_tr = acc.transactions[-1]
        assert last_tr.transaction_type == 'withdrawal'
        assert last_tr.amount == 75.0

    def test_withdraw_fails_if_insufficient_funds(self):
        acc = BankAccount('Eve', 50.0)
        success = acc.withdraw(51.0)
        assert success is False
        assert acc.balance == 50.0

    def test_add_transaction_transfer_increases_balance(self):
        acc = BankAccount('Frank', 100.0)
        tr = Transaction('transfer_in', 30.0, related_account='X123')
        acc.add_transaction(tr)
        assert acc.balance == 130.0
        assert acc.transactions[-1] == tr

    def test_add_transaction_transfer_out_decreases_balance(self):
        acc = BankAccount('Grace', 100.0)
        tr = Transaction('transfer_out', 40.0, related_account='Y456')
        acc.add_transaction(tr)
        assert acc.balance == 60.0
        assert acc.transactions[-1] == tr

    def test_get_balance_returns_correct_value(self):
        acc = BankAccount('Hank', 500.0)
        assert acc.get_balance() == 500.0
        acc.deposit(100)
        assert acc.get_balance() == 600.0

    def test_get_transaction_history_sorted_by_timestamp(self):
        now = datetime.now()
        t1 = Transaction('deposit', 100, timestamp=now - timedelta(days=2))
        t2 = Transaction('withdrawal', 50, timestamp=now - timedelta(days=1))
        t3 = Transaction('deposit', 25, timestamp=now)
        acc = BankAccount('Ivy', 0.0, transactions=[t3, t1, t2])
        hist = acc.get_transaction_history()
        assert hist == [t1, t2, t3]

    def test_generate_statement_contains_expected_info(self):
        acc = BankAccount('Jack', 100.0)
        acc.deposit(50.0)
        acc.withdraw(25.0)
        stmt = acc.generate_statement()
        assert acc.account_holder_name in stmt
        assert acc.account_number in stmt
        assert "Current Balance" in stmt
        assert "Transactions:" in stmt
        # Check deposit and withdrawal in statement
        assert "deposit" in stmt.lower()
        assert "withdrawal" in stmt.lower()

    def test_to_dict_and_from_dict(self):
        acc1 = BankAccount('Kim', 150.0)
        acc1.deposit(50.0)
        d = acc1.to_dict()
        assert d['account_holder_name'] == 'Kim'
        assert isinstance(d['creation_date'], str)
        assert 'transactions' in d

        acc2 = BankAccount.from_dict(d)
        assert acc2.account_holder_name == acc1.account_holder_name
        assert acc2.account_number == acc1.account_number
        assert abs(acc2.balance - acc1.balance) < 0.001
        assert len(acc2.transactions) == len(acc1.transactions)


class TestBank:
    def setup_method(self):
        self.bank = Bank()

    def test_open_account_creates_unique_account(self):
        acc1 = self.bank.open_account('Liam', 100.0)
        acc2 = self.bank.open_account('Liam', 200.0)
        assert acc1.account_number != acc2.account_number
        assert acc1.account_holder_name == 'Liam'

    def test_close_account_removes_account(self):
        acc = self.bank.open_account('Mia', 100.0)
        acc_num = acc.account_number
        assert acc_num in self.bank.accounts
        result = self.bank.close_account(acc_num)
        assert result is True
        assert acc_num not in self.bank.accounts

    def test_close_account_nonexistent_returns_false(self):
        result = self.bank.close_account('fakeaccountnum')
        assert result is False

    def test_get_account_returns_correct_account_or_none(self):
        acc = self.bank.open_account('Noah', 100)
        found = self.bank.get_account(acc.account_number)
        assert found == acc
        not_found = self.bank.get_account('doesnotexist')
        assert not_found is None

    def test_deposit_success_and_failures(self):
        acc = self.bank.open_account('Olivia', 50)
        result = self.bank.deposit(acc.account_number, 25)
        assert result is True
        assert acc.balance == 75
        result = self.bank.deposit(acc.account_number, 0)
        assert result is False
        result = self.bank.deposit('invalid', 10)
        assert result is False

    def test_withdraw_success_and_failures(self):
        acc = self.bank.open_account('Paul', 100)
        result = self.bank.withdraw(acc.account_number, 40)
        assert result is True
        assert acc.balance == 60

        # Withdraw more than balance
        result = self.bank.withdraw(acc.account_number, 70)
        assert result is False

        result = self.bank.withdraw(acc.account_number, 0)
        assert result is False

        result = self.bank.withdraw('invalid', 10)
        assert result is False

    def test_transfer_success_and_failures(self):
        acc1 = self.bank.open_account('Quinn', 200)
        acc2 = self.bank.open_account('Rae', 50)

        # Successful transfer
        result = self.bank.transfer(acc1.account_number, acc2.account_number, 100)
        assert result is True
        assert acc1.balance == 100
        assert acc2.balance == 150

        # Transfer with insufficient funds
        result2 = self.bank.transfer(acc1.account_number, acc2.account_number, 200)
        assert result2 is False

        # Transfer zero or negative amount
        result3 = self.bank.transfer(acc1.account_number, acc2.account_number, 0)
        assert result3 is False

        result4 = self.bank.transfer(acc1.account_number, acc2.account_number, -10)
        assert result4 is False

        # Transfer to same account
        result5 = self.bank.transfer(acc1.account_number, acc1.account_number, 50)
        assert result5 is False

        # Transfer with invalid accounts
        result6 = self.bank.transfer('invalid', acc2.account_number, 10)
        assert result6 is False

        result7 = self.bank.transfer(acc1.account_number, 'invalid', 10)
        assert result7 is False

    def test_get_balance_returns_amount_or_none(self):
        acc = self.bank.open_account('Sam', 300)
        bal = self.bank.get_balance(acc.account_number)
        assert bal == 300
        bal_none = self.bank.get_balance('fake')
        assert bal_none is None

    def test_save_and_load_data_creates_persistance(self, tmp_path):
        acc1 = self.bank.open_account('Tina', 100)
        acc2 = self.bank.open_account('Uma', 200)
        filepath = tmp_path / "test_bank_data.json"
        self.bank.save_data(str(filepath))

        # Check that file was created and content looks correct
        assert os.path.exists(filepath)
        with open(filepath, 'r') as f:
            data = json.load(f)
        assert 'accounts' in data
        assert any(acc['account_holder_name'] == 'Tina' for acc in data['accounts'])

        # Create new bank and load data
        new_bank = Bank()
        new_bank.load_data(str(filepath))
        assert len(new_bank.accounts) == 2
        assert acc1.account_number in new_bank.accounts
        assert acc2.account_number in new_bank.accounts

    def test_load_data_handles_missing_file_gracefully(self, tmp_path):
        fake_file = tmp_path / "nofile.json"
        assert not os.path.exists(fake_file)
        # Should not raise
        self.bank.load_data(str(fake_file))

    def test_load_data_handles_corrupted_file(self, tmp_path):
        file = tmp_path / "corrupt.json"
        with open(file, 'w') as f:
            f.write('not a json')
        # Should print error but not raise
        self.bank.load_data(str(file))
