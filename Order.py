class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.items = {
            code: [product, amount]
            for code, (product, amount) in customer.cart.items()
        }
        self.total = 0
        self.status = "Нове"
        self.created_at = datetime.now().strftime("%d.%m.%Y %H:%M")
        self.discount_code = "Не використано"

    def complete_payment(self, discount=None, user_code=""):
        subtotal = 0

        for product, amount in self.items.values():
            if amount > product.quantity:
                print("Помилка: недостатньо товару на складі!")
                return False

            subtotal += product.price * amount

        self.total = subtotal

        if discount and discount.is_valid(user_code, subtotal):
            self.total = discount.apply(subtotal)
            self.discount_code = discount.code
            print(f"Застосовано знижку {discount.percent}%!")

        if self.customer.money < self.total:
            print("Помилка: недостатньо коштів!")
            return False

        # Зменшення кількості товарів на складі
        for product, amount in self.items.values():
            product.update_stock(-amount)

        self.customer.money -= self.total
        self.status = "Оплачено"

        return True

    def print_receipt(self):
        print("\n========== ЧЕК ==========")
        print("Замовлення №:", self.order_id)
        print("Дата:", self.created_at)
        print("Покупець:", self.customer.name)
        print("Телефон:", self.customer.phone)
        print("Адреса:", self.customer.city, self.customer.street)

        print("\nПридбані товари:")

        for product, amount in self.items.values():
            print(f"{product.name} x {amount} = "
                  f"{product.price * amount} грн")

        print("\nПромокод:", self.discount_code)
        print("До сплати:", round(self.total, 2), "грн")
        print("Статус:", self.status)
        print("=========================")
        print("Залишок коштів:",
              round(self.customer.money, 2), "грн")
