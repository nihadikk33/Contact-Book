
class Contact:
    
    def __init__(self, name: str, phone: str, email: str) -> None:
        self.name = name
        self.phone = phone
        self.email = email
            
        
    def to_dict(self) -> dict:
        res_dict = {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }
        
        return res_dict   
        
    
    @property
    def email(self) -> str:
        return self._email
    
    @email.setter
    def email(self, email: str) -> None:
        if "@" not in email:
            raise ValueError("Wrong email!")
        self._email = email
    
    @property
    def phone(self) -> str:
        return self._phone
    
    @phone.setter
    def phone(self, phone: str) -> None:
        if not phone.startswith("+994") or not phone[4:].isdigit():
            raise ValueError("Wrong phone number!")
        self._phone = phone
        
    @classmethod
    def from_dict(cls, data) -> Contact:
        return cls(name=data["name"], phone=data["phone"], email=data["email"])