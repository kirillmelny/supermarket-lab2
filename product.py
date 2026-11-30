class Product:
    def __init__(self, code, name, category, price, quantity, description):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.description = description

    def show_info(self):
        print(
            f"{self.code}. {self.name} | "
            f"Категорія: {self.category} | "
            f"Ціна: {self.price} грн | "
            f"Кількість: {self.quantity} шт."
        )

    def update_stock(self, amount):
        if self.quantity + amount >= 0:
            self.quantity += amount
            return True
        return False
