class ProductManager:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def displayProduct(self):
        print(self.name, self.price)