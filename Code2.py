class Product:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

class Store:
    def __init__(self):
        self.__products = []

    def add_product(self, name, quantity):
        new_product = Product(name, quantity)
        self.__products.append(new_product)

    def show_products(self):
        print("--- Products in Store ---")
        for product in self.__products:
            print(f"{product.name} : {product.quantity}")

my_store = Store()
my_store.add_product("Lays", 20)
my_store.add_product("Pocky", 12)
my_store.show_products()