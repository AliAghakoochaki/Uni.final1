class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.sales_history = []

    def sell(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            self.sales_history.append(quantity)
        else:
            print("موجودی کافی نیست.")

    def total_sold(self):
        return sum(self.sales_history)

    def __str__(self):
        return (f"نام محصول: {self.name}، قیمت: {self.price}، "
                f"موجودی: {self.stock}، مجموع فروش: {self.total_sold()}")

    def __add__(self, other):
        return self.stock + other.stock


product1 = Product("دفتر", 50000, 20)
product2 = Product("خودکار", 15000, 50)

product1.sell(5)
product1.sell(3)
product2.sell(10)
product2.sell(7)

print(product1)
print(product2)

print(product1 + product2)
