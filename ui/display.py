from tabulate import tabulate


def display_records(df):
    print(
        tabulate(
            df,
            headers="keys",
            tablefmt="grid",
            showindex=False
        )
    )


def display_monthly_analysis(monthly_analysis_table):
    print(
        tabulate(
            monthly_analysis_table,
            headers="keys",
            tablefmt="grid"
        )
    )


def display_category_analysis(category_analysis_report):
    print(category_analysis_report)