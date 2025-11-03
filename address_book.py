from collections import UserDict
from address_book_record import Record

class AddressBook(UserDict):
    def __init__(self):
        self.data = {}
    
    def add_record(self, record):
        if not isinstance(record, Record):
            raise ValueError("Only Record objects can be added to address book")
        
        self.data[record.name.value] = record
        return f"Record for {record.name} added to address book."
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return f"Record for {name} deleted from address book."
        else:
            return f"Record for {name} not found in address book."
    
    def find(self, name):
        return self.data.get(name, f"Record for {name} not found in address book.")
        
    def __str__(self):
        if not self.data:
            return "Address book is empty"
        
        result = ["Address Book:"]
        for record in self.data.values():
            result.append(str(record))
        return '\n'.join(result)