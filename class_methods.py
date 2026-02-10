# Class Methods and Properties

from datetime import date

# @classmethod and @staticmethod
print("=== Date Profile ===")

class DateProfile:
    count = 0

    def __init__(self, name, birth_year):
        self.name = name
        self.birth_year = birth_year
        DateProfile.count += 1


    @classmethod
    def from_age(cls, name, age):
        return cls(name, date.today().year - age)

    @classmethod
    def get_count(cls):
        return cls.count

    @staticmethod
    def is_valid_year(year):
        return 1900 <= year <= date.today().year

    @property
    def age(self):
        return date.today().year - self.birth_year

    @property
    def is_adult(self):
        return self.age >= 18


p1 = DateProfile("Alice", 1995)
p2 = DateProfile.from_age("Bob", 25)
print(f"  {p1.name}: born {p1.birth_year}, age {p1.age}")
print(f"  {p2.name}: born {p2.birth_year}, age {p2.age}")
print(f"  Total profiles: {DateProfile.get_count()}")
print(f"  Valid year 2000: {DateProfile.is_valid_year(2000)}")
print(f"  Valid year 1800: {DateProfile.is_valid_year(1800)}")
print(f"  Alice is adult: {p1.is_adult}")


# Property with setter
print()
print("=== Temperature ===")

class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

t = Temperature(100)
print(f"  {t.celsius}C = {t.fahrenheit}F")
t.celsius = 0
print(f"  {t.celsius}C = {t.fahrenheit}F")

try:
    t.celsius = -300
except ValueError as e:
    print(f"  Error: {e}")
