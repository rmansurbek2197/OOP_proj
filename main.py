# 1
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_info(self):
        print(f"Kitob: {self.title}")
        print(f"Muallif: {self.author}")
        print(f"Narx: {self.price} so'm")


# 2
class Car:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price

    def show_info(self):
        print(f"Brend: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Yil: {self.year}")
        print(f"Narx: {self.price} so'm")

    def update_price(self, new_price):
        self.price = new_price


# 3
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Pul qo'shildi. Yangi balans:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Pul yechildi. Yangi balans:", self.balance)
        else:
            print("Xatolik: yetarli mablag’ yo’q")
