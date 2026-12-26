import csv
import os
from datetime import date

GRADES_FILE = "grades.csv"
REPORT_FILE = "report.txt"


# مأموریت ۱: دریافت و ذخیره نام و نمره
def add_students():
    is_new = not os.path.exists(GRADES_FILE) or os.path.getsize(GRADES_FILE) == 0

    with open(GRADES_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(["Name", "Grade"])

        while True:
            name = input("نام دانشجو (Enter برای پایان): ").strip()
            if not name:
                break

            try:
                grade = float(input("نمره (0 تا 20): "))
            except ValueError:
                print("نمره باید عدد باشد.")
                continue

            if not 0 <= grade <= 20:
                print("نمره باید بین 0 و 20 باشد.")
                continue

            writer.writerow([name, grade])


# مأموریت ۲: محاسبه میانگین کلاس
def calculate_average():
    with open(GRADES_FILE, "r", newline="", encoding="utf-8") as file:
        grades = [float(row["Grade"]) for row in csv.DictReader(file)]

    if not grades:
        return None
    return sum(grades) / len(grades)


# مأموریت ۳: ثبت میانگین و تاریخ در گزارش
def save_report(average):
    with open(REPORT_FILE, "a", encoding="utf-8") as file:
        file.write(f"Date: {date.today()} | Class average: {average:.2f}\n")


def main():
    add_students()
    average = calculate_average()

    if average is None:
        print("هیچ نمره‌ای ثبت نشده است.")
    else:
        print(f"میانگین کلاس: {average:.2f}")
        save_report(average)


if __name__ == "__main__":
    main()
