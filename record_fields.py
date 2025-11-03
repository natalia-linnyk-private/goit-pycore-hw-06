MAX_LEN_PHONE_NUMBER = 10

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        super().__init__(value)

class Phone(Field):
    def __init__(self, value):
        if not self.is_phone_number_valid(value):
            raise ValueError(f"Phone number must be {MAX_LEN_PHONE_NUMBER} digits")
        super().__init__(value)
    
    def is_phone_number_valid(self, phone_number):
        return phone_number.isdigit() and len(phone_number) == MAX_LEN_PHONE_NUMBER
        
    def __eq__(self, value):
        return self.value == value