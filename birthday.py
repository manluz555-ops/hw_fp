#for main.py
def birthday_for_contact():
    first = input("Ім’я: ").strip()
    last = input("Прізвище: ").strip()
    record = book.get_record(first, last)
    if record:
        if record.birthday:
            days = record.days_to_birthday()
            print(Fore.CYAN + f"🎂 До дня народження {first} {last} залишилось {days} днів.")
        else:
            print(Fore.YELLOW + "⚠️ День народження не вказано для цього контакта.")
    else:
        print(Fore.RED + "❌ Контакт не знайдено.")


elif command == "birthday":
    birthday_for_contact()



#for record.py

def days_to_birthday(self):
    if not self.birthday:
        return None
    today = date.today()
    next_birthday = self.birthday.replace(year=today.year)
    if next_birthday < today:
        next_birthday = next_birthday.replace(year=today.year + 1)
    return (next_birthday - today).days
