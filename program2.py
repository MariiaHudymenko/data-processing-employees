import pandas as pd
from datetime import datetime

try:
    df = pd.read_csv("employees.csv")

    df["Дата народження"] = pd.to_datetime(df["Дата народження"])

    today = datetime.now()

    df["Вік"] = df["Дата народження"].apply(
        lambda x: today.year - x.year - ((today.month, today.day) < (x.month, x.day))
    )

    def prepare_sheet(data):
        result = data[[
            "Прізвище",
            "Ім’я",
            "По батькові",
            "Дата народження",
            "Вік"
        ]].copy()

        result.insert(0, "№", range(1, len(result) + 1))
        return result

    younger_18 = prepare_sheet(df[df["Вік"] < 18])
    age_18_45 = prepare_sheet(df[(df["Вік"] >= 18) & (df["Вік"] <= 45)])
    age_45_70 = prepare_sheet(df[(df["Вік"] > 45) & (df["Вік"] <= 70)])
    older_70 = prepare_sheet(df[df["Вік"] > 70])

    with pd.ExcelWriter("employees.xlsx") as writer:
        df.to_excel(writer, sheet_name="all", index=False)

        younger_18.to_excel(writer, sheet_name="younger_18", index=False)
        age_18_45.to_excel(writer, sheet_name="18-45", index=False)
        age_45_70.to_excel(writer, sheet_name="45-70", index=False)
        older_70.to_excel(writer, sheet_name="older_70", index=False)

    print("Ok")

except FileNotFoundError:
    print("Помилка: CSV файл не знайдено")

except Exception:
    print("Помилка: неможливо створити XLSX файл")