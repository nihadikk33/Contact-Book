import sys
import json
import time
from models.contact import Contact
from storage.json_storage import JsonStorage
from services.contact_service import ContactService


def show_menu():
    print(
"""
    ==============================
       📒 Contact Book        
    ==============================
    1. Добавить контакт
    2. Показать все контакты
    3. Найти контакт
    4. Удалить контакт
    0. Выход
    ==============================
    Выберите действие:
""")
    
def main():
    storage = JsonStorage("contacts.json")
    service = ContactService(storage)
    
    while True:
        show_menu()
        choose = input()
        if choose == "1":
            name = input("Впиши имя: ")
            phone = input("Впиши номер телефона: ")
            email = input("Впини почту: ")
            service.add_contact(name=name, phone=phone, email=email)
        if choose == "2":
            result = service.show_all()
            print(result)
            
        if choose == "3":
            name = input("Впиши имя контакта:")
            result = service.find_by_name(name)
            if result:
                print(result)
            else:
                print("Контакт не найден")
                
        if choose == "4":
            name = input("Впиши имя контакта: ")
            service.delete_by_name(name)
            print("Контакт удалён")        
        
        if choose == "0":
            sys.exit()   

if __name__ == "__main__":
    main()