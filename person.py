class Person:
    def __init__(self, first_name, last_name, role, gender):
        self.first_name = first_name
        self.last_name = last_name
        self.role = role
        self.gender = gender

    def __repr__(self):
        return f"{self.first_name} {self.last_name} ({self.role}, {self.gender})"