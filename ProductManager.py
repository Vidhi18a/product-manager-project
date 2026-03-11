class ProductManager:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def displayProduct(self):
        print(self.name, self.price)
    # Calculates product discount based on percentage
    # This method calculates the discount price
    # This method calculates the discount price
    def calculateDiscount(self, discount):
        return self.price - (self.price * discount / 100)