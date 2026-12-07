import matplotlib.pyplot as plt


def visualize_financial_summary(financial_summary_data):
    labels = list(financial_summary_data.keys())
    values = list(financial_summary_data.values())

    plt.bar(labels, values, color=["green", "red", "orange", "blue"])
    plt.title("Financial Summary")
    plt.xlabel("Transaction Type")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.show()