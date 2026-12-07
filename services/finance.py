import pandas as pd
from models.transaction import Transaction
from config import JSON_PATH, CSV_PATH
from utils.file_handler import load_data, save_data
from ui.input_helpers import types_of_transaction, types_of_category, types_of_payment_method
from ui.display import display_records
data = load_data()


def show_all_records():
    df = pd.read_json(JSON_PATH)

    df = df[
        [
            "date",
            "title",
            "type_of_transaction",
            "category",
            "amount",
            "payment_method"
        ]
    ]

    df["date"] = pd.to_datetime(
        df["date"],
        format="%d-%m-%Y",
        errors="coerce"
    ).dt.strftime("%d-%m-%Y")

    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.reset_index(drop=True)

    df.to_csv(CSV_PATH, index=False)

    display_records(df)





class Finance(Transaction):
    def type_of_transaction(self):
        return"income"
    def register_record(self):
        while True:
            date = input("Enter date (DD-MM-YYYY) Format:")
            if not Transaction.validate_date(date):
                print("Invalid Date please enter date in Correct format")
            else:
                break
        while True:
            title= input("Please add Title:- ")
            if title.strip() == "":
                print("response can't  be blank ")
            else:
                break
        print("please enter type of transaction ")
        transaction_type = types_of_transaction()
        category= types_of_category()
        while True:
            try:
                amount= int(input("please add Amount:- "))
                if not Transaction.validate_amount(amount):
                    print("please enter valid amount ")
                else:
                    break
                    
            except ValueError:
                print("Amount must be a number")
            
        payment_method= types_of_payment_method()


        data.append({
            "date": date,
            "title":title,
            "type_of_transaction":transaction_type,
            "category":category,
            "amount":amount,
            "payment_method":payment_method


        })
        save_data(data)
        print(f"{title} with amount of {amount} is saved")

    def show_records(self):
        show_all_records()