class Simulation:
    def __init__(self):
        self.market = Supermarket("АТБ", "м. Вінниця")
        self.discount = Discount(
            "SUPER2026", 10, 500, True, "Знижка 10%"
        )
        self.customer = None
        self.current_order = None
        self.next_order_id = 1

    def load_products(self):
        self.market.add_product(
            Product(1, "Молоко", "Молочні продукти",
                    45, 50, "Молоко 1 літр")
        )

        self.market.add_product(
            Product(2, "М'ясо", "М'ясні вироби",
                    250, 30, "Свіже м'ясо")
        )

        self.market.add_product(
            Product(3, "Хліб", "Випічка",
                    30, 100, "Білий хліб")
        )

        self.market.add_product(
            Product(4, "Сир", "Молочні продукти",
                    120, 25, "Твердий сир")
        )

        self.market.add_product(
            Product(5, "Сік", "Напої",
                    65, 40, "Фруктовий сік")
        )

    def run(self):
        print("================================")
        print("   ВІТАЄМО У СУПЕРМАРКЕТІ!")
        print("================================")

        # Реєстрація покупця
        name = input("Введіть ім'я: ")
        phone = input("Введіть номер телефону: ")
        city = input("Введіть місто: ")
        street = input("Введіть вулицю: ")

        while True:
            try:
                money = float(input("Введіть суму коштів: "))
                if money < 0:
                    print("Сума не може бути від'ємною!")
                    continue
                break
            except ValueError:
                print("Введіть правильне число!")

        self.customer = Customer(
            name, phone, city, street, money
        )

        self.market.customers.append(self.customer)

        # Головне меню
        while True:
            print("\n========== МЕНЮ ==========")
            print("1. Переглянути товари")
            print("2. Додати товар до кошика")
            print("3. Переглянути кошик")
            print("4. Оформити замовлення")
            print("5. Переглянути баланс")
            print("0. Вийти з програми")

            choice = input("Ваш вибір: ")

            if choice == "1":
                self.market.show_products()

            elif choice == "2":
                self.market.show_products()

                try:
                    code = int(input("\nВведіть код товару: "))
                    amount = int(input("Введіть кількість: "))

                    product = next(
                        (p for p in self.market.products
                         if p.code == code), None
                    )

                    if product:
                        self.customer.add_product(product, amount)
                    else:
                        print("Товар не знайдено!")

                except ValueError:
                    print("Помилка введення даних!")

            elif choice == "3":
                print("\n========== КОШИК ==========")

                if not self.customer.cart:
                    print("Кошик порожній!")
                else:
                    for product, amount in self.customer.cart.values():
                        print(
                            product.name,
                            "x", amount,
                            "=", product.price * amount, "грн"
                        )

                    print("Загальна сума:",
                          self.customer.calculate_total(), "грн")

            elif choice == "4":
                if not self.customer.cart:
                    print("Ваш кошик порожній!")
                    continue

                code = input(
                    "Введіть промокод (або Enter без нього): "
                )

                self.current_order = Order(
                    self.next_order_id,
                    self.customer
                )

                if self.current_order.complete_payment(
                    self.discount, code
                ):
                    self.market.orders.append(self.current_order)
                    self.current_order.print_receipt()

                    self.customer.cart.clear()
                    self.next_order_id += 1

                else:
                    print("Замовлення не оплачено.")

            elif choice == "5":
                print("Ваш баланс:",
                      self.customer.money, "грн")

            elif choice == "0":
                print("Дякуємо за покупку! До побачення!")
                break

            else:
                print("Невірний пункт меню!")
