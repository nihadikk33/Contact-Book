from models.contact import Contact
from storage.json_storage import JsonStorage

class ContactService:
    
    def __init__(self, storage: JsonStorage) -> None:
        self.storage = storage
        
    
    def add_contact(self, name: str, phone: str, email: str) -> None:
        contact = Contact(name=name, phone=phone, email=email)
        contacts = self.storage.load()
        contacts.append(contact.to_dict())
        self.storage.save(contacts)
    
    def show_all(self) -> list:
        class_contacts = []
        contacts = self.storage.load()
        for contact in contacts:
            class_contacts.append(Contact.from_dict(contact))
        return class_contacts
    
    def find_by_name(self, name: str) -> dict | None:
        contacts = self.storage.load()
        for contact in contacts:
            if contact["name"] == name:
                return contact
            
    def delete_by_name(self, name: str) -> None:
        contacts = self.storage.load()
        for contact in contacts:
            if contact["name"] == name:
                contacts.remove(contact)
                self.storage.save(contacts)
                break
        