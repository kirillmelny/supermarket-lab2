class Customer:
    def __init__(self, name, phone, city, street, money):
        self.name = name
        self.phone = phone
        self.city = city
        self.street = street
        self.money = money
        self.cart = {}

    def add_product(self, product, amount):
        if amount <= 0:
            print("Кількість повинна бути більшою за нуль!")
            return

        current_amount = self.cart.get(product.code, [product, 0])[1]

        if current_amount + amount > product.quantity:
            print("На складі недостатньо товару!")
            return

        if product.code in self.cart:
            self.cart[product.code][1] += amount
        else:
            self.cart[product.code] = [product, amount]

        print("Товар додано до кошика!")

    def calculate_total(self):
        total = 0

        for product, amount in self.cart.values():
            total += product.price * amount

        return total
