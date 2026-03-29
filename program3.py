import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

try:
    df = pd.read_csv("employees.csv")
    print("Ok")

    current_year = datetime.now().year

    df["Вік"] = df["Дата народження"].apply(
        lambda x: current_year - int(str(x).split("-")[0])
    )

    gender_counts = df["Стать"].value_counts()
    print("Стать:")
    print(gender_counts)

    gender_counts.plot(kind="bar", title="Кількість за статтю")
    plt.show()

    categories = {
        "younger_18": df[df["Вік"] < 18],
        "18-45": df[(df["Вік"] >= 18) & (df["Вік"] <= 45)],
        "45-70": df[(df["Вік"] > 45) & (df["Вік"] <= 70)],
        "older_70": df[df["Вік"] > 70]
    }

    counts = {k: len(v) for k, v in categories.items()}
    print("Вікові категорії:")
    print(counts)

    plt.bar(counts.keys(), counts.values())
    plt.title("Вікові категорії")
    plt.show()

except FileNotFoundError:
    print("Файл CSV не знайдено")