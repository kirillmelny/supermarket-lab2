class Supermarket:
    def __init__(self, name, address)_:
        self.name = name
        self.address = address
        self.products = []
        self.customers = []
        self.orders = []

    def add_product(self, product):
        self.products.append(product)

    def show_products(self):
        print(f"\n===== {self.name} =====")
        print("Адреса:", self.address)
        print("\nСписок товарів:")

        for product in self.products:
            product.show_info()
