import matplotlib.pyplot as plt
import pandas as pd


def visualize_financial_summary(financial_summary_data):
    labels = list(financial_summary_data.keys())
    values = list(financial_summary_data.values())
    balance_color = "green" if financial_summary_data["Balance"] >= 0 else "red"

    plt.figure(figsize=(10, 6))
    bars= plt.bar(labels, values, color=["green", "red", "orange", balance_color])
    
    plt.axhline(y=0, color="black", linewidth=0.8)
    plt.grid(axis="y", linestyle="--", alpha=0.3)
    plt.gca().set_axisbelow(True)
    plt.bar_label(bars, fmt="₹{:,.0f}", padding=5)
    plt.title("Financial Summary")
    plt.xlabel("Transaction Type")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.show()





def visualize_expense_analysis(expense_analysis_data):
    
    labels = ["Lowest", "Average", "Highest"]

    values = [
    expense_analysis_data["Lowest_Expense"],
    expense_analysis_data["Average_Expense"],
    expense_analysis_data["Highest_Expense"]
            ]

    total_expenses = expense_analysis_data["Total_Expenses"]
    transaction_count = expense_analysis_data["Number_of_Expenses"]

    plt.figure(figsize=(10, 6))
    plt.suptitle("Expense Analysis", fontsize=16, fontweight="bold")

    bars= plt.barh(labels, values, color=["green", "orange", "red"])
    plt.bar_label(bars, fmt="₹{:,.2f}", padding=5)
    plt.grid(axis="x", linestyle="--", alpha=0.3)
    plt.gca().set_axisbelow(True)
    plt.margins(x=0.20)
    plt.title(
    f"Total Expenses: ₹{total_expenses:,.2f} | Transactions: {transaction_count}",
    fontsize=10
)
    plt.xlabel("Amount (₹)")
    plt.ylabel("expense")
    plt.tight_layout()
    plt.show()






def visualize_income_analysis(income_analysis_data):
    labels = ["Lowest", "Average", "Highest"]
    
    values = [
        income_analysis_data["Lowest_Income"],
        income_analysis_data["Average_Income"],
        income_analysis_data["Highest_Income"]
                ]

    total_income = income_analysis_data["Total_Income"]
    transaction_count = income_analysis_data["Number_of_Income"]

    plt.figure(figsize=(10, 6))
    plt.suptitle("Income Analysis", fontsize=16, fontweight="bold")
    
    bars= plt.barh(labels, values, color=["lightgreen", "limegreen", "darkgreen"])
    plt.bar_label(bars, fmt="₹{:,.2f}", padding=5)
    plt.grid(axis="x", linestyle="--", alpha=0.3)
    plt.gca().set_axisbelow(True)
    plt.margins(x=0.20)
    plt.title(
    f"Total Income: ₹{total_income:,.2f} | Transactions: {transaction_count}",
    fontsize=10
    )
    plt.xlabel("Amount (₹)")
    plt.ylabel("Income Statistics")
    plt.tight_layout()
    plt.show()


def visualize_savings_analysis(savings_analysis_data,savings_timeline_data):
    dates = savings_timeline_data.index
    daily_savings = savings_timeline_data["Daily_Savings"]
    cumulative_savings = savings_timeline_data["Cumulative_Savings"]

    total_savings = savings_analysis_data["Total_Savings"]
    transaction_count = savings_analysis_data["Number_of_Savings"]

    fig, (ax1, ax2) = plt.subplots(
        2, 1,
        figsize=(12, 8),
        sharex=True
    )

    fig.suptitle(
    "Savings Analysis",
    fontsize=16,
    fontweight="bold"
)

    fig.text(
    0.5, 0.93,
    f"Total Savings: ₹{total_savings:,.2f} | Transactions: {transaction_count}",
    ha="center",
    fontsize=10
)

   
    ax1.bar(dates, daily_savings, color="steelblue")
    ax1.set_title("Daily Savings Activity")
    ax1.set_ylabel("Amount (₹)")
    ax1.grid(axis="y", linestyle="--", alpha=0.3)
    ax1.set_axisbelow(True)
    ax2.step(dates, cumulative_savings, where="post", color="forestgreen")
    ax2.set_title("Cumulative Savings Growth")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Total Savings (₹)")
    ax2.grid(axis="y", linestyle="--", alpha=0.3)
    ax2.set_axisbelow(True)
    plt.tight_layout(rect=[0, 0, 1, 0.90])
    plt.show()





def visualize_category_analysis(category_analysis_data):
    colors = [
    "#2563EB",  # Blue
    "#F59E0B",  # Orange
    "#16A34A",  # Green
    "#8B5CF6",  # Purple
    "#0891B2",  # Cyan
    "#DB2777",  # Pink
    "#94A3B8"   # Grey
]
    category_analysis_data = category_analysis_data.sort_values(
        by="Amount",
        ascending=False
    )
    percentages = category_analysis_data["Percentage"].tolist()
    transaction_count = category_analysis_data["Transactions"].sum()
    labels = list(category_analysis_data.index)
    values = list(category_analysis_data["Amount"])
    total_expenses = sum(values)
    fig = plt.figure(figsize=(12, 7), facecolor="#1C1C1C")
    wedges, _ = plt.pie(
        values,
        colors=colors,
        counterclock=False,
        startangle=90,
        
        wedgeprops={"width": 0.38, "edgecolor": "#1C1C1C", "linewidth": 2}
    )    

    legend_labels = [
    f"{label}   {percentage:.1f}%"
    for label, percentage in zip(labels, percentages)
]

    plt.legend(
        wedges,
        legend_labels,
        loc="center left",
        bbox_to_anchor=(1, 0.5),
        frameon=False,
        fontsize=12,
        labelspacing=1.5,
        labelcolor="#EEEEEE"
)

    plt.text(
    0, 0.08,
    "Total Expenses",
    ha="center",
    fontsize=12,
    color="white"
)

    plt.text(
        0, -0.12,
        f"₹{total_expenses:,.0f}",
        ha="center",
        fontsize=22,
        fontweight="bold",
        color="white"
    )
    fig.suptitle(
    "Category Analysis",
    fontsize=16,
    fontweight="bold",
    color="white"
)

    fig.text(
    0.5, 0.93,
    f"Total Expenses: ₹{total_expenses:,.0f} | Transactions: {transaction_count}",
    ha="center",
    fontsize=10,
    color="#EEEEEE"
)
    
    plt.tight_layout(rect=[0, 0, 1, 0.90])
    plt.show()

def visualize_monthly_analysis(monthly_analysis_data):
    ax = monthly_analysis_data.plot(
        kind="bar",
        figsize=(12, 7),
        color=["forestgreen", "firebrick", "orange"],
        width=0.75
    )

    for container in ax.containers:
        ax.bar_label(container, fmt="₹{:,.0f}", padding=3)

    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)
    ax.margins(y=0.20)
    ax.legend(["Income", "Expense", "Savings"])

    plt.title("Monthly Analysis", fontsize=16, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()
