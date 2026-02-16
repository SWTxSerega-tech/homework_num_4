from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass
	

class Phone(Field):
    def __init__(self, value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError('Phone number must have 10 digits')
        super().__init__(value)
        
        
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number: str):
        phone = Phone(phone_number)
        self.phones.append(phone)
        
    def remove_phone(self, phone_number: str):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)
        else:
            raise ValueError('Phone number not found')
        
    def edit_phone(self, phone_old: str, phone_new: str):
        phone = self.find_phone(phone_old)
        if not phone:
            raise ValueError('Old phone not found')
        
        new_phone = Phone(phone_new)
        phone.value = new_phone.value
        
    def find_phone(self, phone_num: str):
        for phone in self.phones:
            if phone.value == phone_num:
                return phone
            return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record
    
    def find(self, name: str):
        return self.data.get(name)
    
    def delete(self, name): 
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError('Record not found')
        
    def __str__(self):
        if not self.data: 
            return 'Address book is empty'
        
        return '\n'.join(str(record) for record in self.data.values())
    
    
book = AddressBook()

john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")
book.add_record(john_record)

jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

print(book)

john = book.find("John")
john.edit_phone("1234567890", "1112223333")
print(john)

found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")

book.delete("Jane")
