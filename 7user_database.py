import csv
import os
from datetime import datetime

from logger import write_log

USERS_FILE = "registered_users.csv"
HEADER = ["ID", "Name", "Email"]


def register_user(name, email):
    user_id = int(datetime.now().timestamp())
    # اگر فایل جدید یا خالی است، اول سرستون‌ها نوشته شوند
    is_new = not os.path.exists(USERS_FILE) or os.path.getsize(USERS_FILE) == 0

    with open(USERS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(HEADER)
        writer.writerow([user_id, name, email])

    write_log(f"New user registered: {email}")


def show_users():
    if not os.path.exists(USERS_FILE):
        print("هنوز کاربری ثبت نشده است.")
        return

    with open(USERS_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            print(f"{row['ID']} | {row['Name']} | {row['Email']}")
