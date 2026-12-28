try:
    a = float(input("عدد اول را وارد کنید: "))
    b = float(input("عدد دوم را وارد کنید: "))

    print(f"نتیجه تقسیم: {a / b}")

except ValueError:
    print("خطا: مقدار عددی وارد کنید.")

except ZeroDivisionError:
    print("خطا: تقسیم بر صفر مجاز نیست.")
