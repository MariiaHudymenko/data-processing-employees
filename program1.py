import csv
import random
from faker import Faker
from patronymics import male_patronymics, female_patronymics
from datetime import date

fake = Faker(locale='uk_UA')

with open("employees.csv", "w", newline='', encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Прізвище",
        "Ім’я",
        "По батькові",
        "Стать",
        "Дата народження",
        "Посада",
        "Місто проживання",
        "Адреса проживання",
        "Телефон",
        "Email"
    ])

    for _ in range(500):
        gender = random.choices(["Чоловік", "Жінка"], weights=[60, 40])[0]

        if gender == "Чоловік":
            first_name = fake.first_name_male()
            patronymic = random.choice(male_patronymics)
        else:
            first_name = fake.first_name_female()
            patronymic = random.choice(female_patronymics)

        last_name = fake.last_name()

        birth_date = fake.date_between(
            start_date=date(1938, 1, 1),
            end_date=date(2008, 12, 31)
        )

        position = fake.job()  
        city = fake.city()
        address = fake.address().replace("\n", " ")
        phone = fake.phone_number()
        email = fake.email()

        writer.writerow([
            last_name,
            first_name,
            patronymic,
            gender,
            birth_date,
            position,
            city,
            address,
            phone,
            email
        ])

print("CSV файл з 500 співробітників створено")