from abc import ABC, abstractmethod
from datetime import datetime

class Transaction(ABC): 
    @abstractmethod
    def type_of_transaction(self):
        pass

    @abstractmethod
    def register_record(self):
        pass

    @abstractmethod
    def show_records(self):
        pass

    @staticmethod
    def validate_amount(amount):
            return amount > 0

    @staticmethod
    def validate_date(date):
        try:
            datetime.strptime(date , "%d-%m-%Y")
            return True
        except ValueError:
            return False
