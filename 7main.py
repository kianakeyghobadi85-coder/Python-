from logger import write_log
from user_database import register_user, show_users


def main():
    write_log("Program started")

    while True:
        print("\n1) ثبت کاربر  2) نمایش کاربران  3) خروج")
        choice = input("انتخاب: ").strip()

        if choice == "1":
            name = input("نام: ").strip()
            email = input("ایمیل: ").strip()
            if name and "@" in email:
                register_user(name, email)
                print("کاربر ثبت شد.")
            else:
                print("نام یا ایمیل نامعتبر است.")
                write_log("Invalid registration attempt")
        elif choice == "2":
            show_users()
        elif choice == "3":
            write_log("Program closed")
            break
        else:
            print("گزینه نامعتبر است.")


if __name__ == "__main__":
    main()
