import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="kkkkkkk",
    user="postgres",
    password="123"
)
cursor = conn.cursor()

# Jadval yaratish
cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    surname VARCHAR(50) NOT NULL,
    tel VARCHAR(20) NOT NULL,
    email VARCHAR(100) NOT NULL
)
""")
conn.commit()


def add_contact(name, surname, tel, email):
    cursor.execute(
        "INSERT INTO contacts (name, surname, tel, email) VALUES (%s, %s, %s, %s)",
        (name, surname, tel, email)
    )
    conn.commit()
    print(" Kontakt qo‘shildi!")


def show_contacts():
    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()
    if rows:
        print("\n--- Kontaktlar ro‘yxati ---")
        for row in rows:
            print(f"ID: {row[0]} | Ism: {row[1]} | Familiya: {row[2]} | Tel: {row[3]} | Email: {row[4]}")
    else:
        print(" Kontaktlar topilmadi.")


def delete_contact(contact_id):
    cursor.execute("DELETE FROM contacts WHERE id = %s", (contact_id,))
    conn.commit()
    print(" Kontakt o‘chirildi!")


def main():
    while True:
        print("\n===== Kontaktlar dasturi =====")
        print("1. Kontakt qo‘shish")
        print("2. Kontaktlarni ko‘rish")
        print("3. Kontaktni o‘chirish")
        print("0. Chiqish")

        choice = input("Tanlang: ")

        if choice == "1":
            name = input("Ism: ")
            surname = input("Familiya: ")
            tel = input("Tel: ")
            email = input("Email: ")
            add_contact(name, surname, tel, email)

        elif choice == "2":
            show_contacts()

        elif choice == "3":
            contact_id = int(input("O‘chirish uchun ID kiriting: "))
            delete_contact(contact_id)

        elif choice == "0":
            print("👋 Dasturdan chiqildi.")
            break

        else:
            print(" Noto‘g‘ri tanlov!")


if __name__ == "__main__":
    main()

    # Ulashni yopish
    cursor.close()
    conn.close()
