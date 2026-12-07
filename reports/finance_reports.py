import pandas as pd
from ui.display import display_monthly_analysis, display_category_analysis
from reports.base_reports import Reports
from config import CSV_PATH
from visualizations.charts import visualize_financial_summary


class Financereports(Reports):

    def __init__(self):
        self.df = pd.read_csv(CSV_PATH)
        self.df["date"] = pd.to_datetime(self.df["date"],format="%d-%m-%Y")

    def summary_menu(self):
        while True:
            print("\n===== SUMMARY MENU =====")
            print("1.  Visualize Report")
            print("2. Export Report")
            print("3. Back to Reports Portal")
            print("4. Back to Main Menu")

            choice = input("Select: ")

            if choice == "1":
                self.visualize_financial_summary()

            if choice == "2":
                return

            if choice == "3":
                return

            elif choice == "4":
                break

            else:
                print("Invalid choice")


    def financial_summary(self):
        
        total_income=self.df[self.df["type_of_transaction"] == "income"]["amount"].sum()
        total_expence=self.df[self.df["type_of_transaction"] == "expense"]["amount"].sum()
        total_savings= self.df[self.df["type_of_transaction"] == "saving"]["amount"].sum()
        total_balance= total_income - total_expence - total_savings
        total_records=self.df.shape[0]

        print(f'''
        
        ===== FINANCIAL SUMMARY =====
            Total Records Found: {total_records}
            Total Income   : ₹{total_income}
            Total Expense  : ₹{total_expence}
            Total Savings  : ₹{total_savings}
            -------------------------
            Balance        : {total_balance}''')
        return {
            "Income": total_income,
            "Expense": total_expence,
            "Savings": total_savings,
            "Balance": total_balance
                }

    def expense_analysis(self):
        total_expence=self.df[self.df["type_of_transaction"] == "expense"]["amount"].sum()
        total_expenses=self.df[self.df["type_of_transaction"]== "expense"].shape[0]
        avg_expenses=self.df[self.df["type_of_transaction"]== "expense"]["amount"].mean()
        higest_expenses=self.df[self.df["type_of_transaction"]== "expense"]["amount"].max()
        lowest_expense=self.df[self.df["type_of_transaction"]== "expense"]["amount"].min()

        print(f"""
        ===== EXPENSE ANALYSIS =====
            Total Expenses       : ₹{total_expence}
            Number of Expenses   : {total_expenses}
            Average Expense      : ₹{avg_expenses:.2f}
            Highest Expense      : ₹{higest_expenses}
            Lowest Expense       : ₹{lowest_expense}
        """)





    def income_analysis(self):

        total_income=self.df[self.df["type_of_transaction"] == "income"]["amount"].sum()
        total_incomes=self.df[self.df["type_of_transaction"]== "income"].shape[0]
        avg_income=self.df[self.df["type_of_transaction"]== "income"]["amount"].mean()
        higest_income=self.df[self.df["type_of_transaction"]== "income"]["amount"].max()
        lowest_income=self.df[self.df["type_of_transaction"]== "income"]["amount"].min()
        
        print(f"""
        ===== INCOME ANALYSIS =====
            Total Income       : ₹{total_income}
            Number of Income   : {total_incomes}
            Average Income      : ₹{avg_income:.2f}
            Highest Income      : ₹{higest_income}
            Lowest Income       : ₹{lowest_income}
        """)
        

    def savings_analysis(self):
        total_saving=self.df[self.df["type_of_transaction"] == "saving"]["amount"].sum()
        total_savings=self.df[self.df["type_of_transaction"]== "saving"].shape[0]
        avg_savings=self.df[self.df["type_of_transaction"]== "saving"]["amount"].mean()
        higest_savings=self.df[self.df["type_of_transaction"]== "saving"]["amount"].max()
        lowest_savings=self.df[self.df["type_of_transaction"]== "saving"]["amount"].min()
                
        print(f"""
        ===== SAVINGS ANALYSIS =====
            Total savings       : ₹{total_saving}
            Number of savings   : {total_savings}
            Average savings      : ₹{avg_savings:.2f}
            Highest savings      : ₹{higest_savings}
            Lowest savings       : ₹{lowest_savings}
        """)

    def category_analysis(self):
        total_expence=self.df[self.df["type_of_transaction"] == "expense"]["amount"].sum()
        expence_only=self.df[self.df["type_of_transaction"] == "expense"]
        category_amount=expence_only.groupby("category")["amount"].sum()
        transaction_count=expence_only.groupby("category").size()
        percentage= (category_amount/total_expence*100).round(2)
        category_analysis_report = pd.DataFrame({
                "Amount": category_amount,
                "Transactions": transaction_count,
                "Percentage": percentage
                    })
        display_category_analysis(category_analysis_report)

    def monthly_analysis(self):
        date_extraction= self.df["date"].dt.strftime("%b %Y")
        self.df["month"] = date_extraction
        monthly_analysis_table= pd.pivot_table(
            self.df,
            index= "month",
            columns= "type_of_transaction",
            values= "amount",
            aggfunc="sum"
        )
        display_monthly_analysis(monthly_analysis_table)

    def visualize_financial_summary(self):
       
        financial_summary_data = self.financial_summary()
        visualize_financial_summary(financial_summary_data)

        
    def visualize_expense_analysis(self):
        pass 

    def visualize_income_analysis(self):
        pass

    def visualize_savings_analysis(self):
        pass

    def visualize_category_analysis(self):
        pass


        
    def reports_portal(self):
            while True:
                print("\n===== REPORTS =====")
                print("1. Financial Summary")
                print("2. Expense Analysis")
                print("3. Income Analysis")
                print("4. Savings Analysis")
                print("5. Category Analysis")
                print("6. Monthly Analysis")
                print("7. Back To Main Menu")
        
                try:
                    choice = int(input("Select: "))
        
                    if choice == 1:
                        self.financial_summary()
                        self.summary_menu()
                    elif choice == 2:
                        self.expense_analysis()
                        self.summary_menu()
                    elif choice == 3:
                        self.income_analysis()
                        self.summary_menu()
                    elif choice == 4:
                        self.savings_analysis()
                        self.summary_menu()
                    elif choice == 5:
                        self.category_analysis()
                        self.summary_menu()
                    elif choice == 6:
                        self.monthly_analysis()
                        self.summary_menu()
                    elif choice == 7:
                        break
                    else:
                        print("Invalid choice. Try again.")
                except ValueError:
                    print("Please enter a number between 1 and 7.")
            
           