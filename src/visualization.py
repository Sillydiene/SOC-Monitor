import matplotlib.pyplot as plt
import os


def generate_login_chart(stats):

    os.makedirs("reports", exist_ok=True)

    labels = ["Successful logins", "Failed logins"]

    values = [
        stats["successful_logins"],
        stats["failed_logins"]
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(labels, values)

    plt.title("SOC Monitor - Login Statistics")
    plt.xlabel("Login Status")
    plt.ylabel("Number of Events")

    plt.tight_layout()

    plt.savefig("reports/login_statistics.png")

    plt.close()

    print("Login statistics chart generated successfully.")