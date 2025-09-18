import re
class Phone:
    def __init__(self,name,surname,tel,email):
        self.name=name
        self.surname=surname
        self.tel=tel
        self.email=email

    def __str__(self):
        return self.surname
    def k_korish(self):
        print(f"\nname: {self.name} \nsurname: {self.surname} \ntel: {self.tel} \nemail: {self.email}")



data=[]

def hammasi():
    print("\n                =====Xush kelibsiz=====")
    while True:
        kod = input("\n1. Kontakt qo'shish \n2. Kontakt ko'rish \n3. Kontakt o'chirish \n4. Chiqish:")
        if kod == "1":
            while True:
                name = input("name: ")
                while True:
                    re_name = r"^[a-z0-9_-]{3,15}$"
                    if re.match(re_name, name):
                        name = name
                        break
                    else:
                        print("***** name noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
                while True:
                    surname = input("surname: ")
                    re_surname = r"^[A-Z][a-z]{2,14}$"
                    if re.match(re_surname, surname):
                        surname = surname
                        break
                    else:
                        print("***** surname noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
                while True:
                    tel = input("tel: ")
                    re_tel = r"^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$"
                    if re.match(re_tel, tel):
                        tel = tel
                        break
                    else:
                        print("***** tel noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
                while True:
                    email = input("email: ")
                    re_email = r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+"
                    if re.match(re_email, email):
                        email = email
                        break
                    else:
                        print("***** email noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
                d=Phone(name,surname,tel,email)
                data.append(d)
                break
        elif kod == "2":
            for item in data:
                item.k_korish()
        elif kod == "3":
            print(data)
            index = int(input("O'chirmoqchi bo'lgan ma'lumotingizni indexini kiriting: "))
            if 0<=index<=len(data):
                data.pop(index)
                print("\n", index, "chi indexda  joylashgan ma'lumot muvaffaqiyatli o'chirildi")
                print(data)
        elif kod == "4":
            print("\n         =====Xizmatlarimizdan foydalanganingizdan hursandmiz=====")
            break


hammasi()