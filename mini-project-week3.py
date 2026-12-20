
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total(self):
        return self.price * self.quantity


class Bill:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_subtotal(self):
        total = 0
        for product in self.products:
            total += product.get_total()
        return total

    def calculate_tax(self):
        subtotal = self.calculate_subtotal()
        tax = subtotal * (5 / 100)
        return tax

    def calculate_grand_total(self):
        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax()
        grand_total = subtotal + tax
        return grand_total

    def display_bill(self):
        print("========== BILL ==========")
        print(f"{'Product':<12}{'Price':<10}{'Qty':<8}{'Amount':<10}")

        for product in self.products:
            amount = product.get_total()
            print(
                f"{product.name:<12}"
                f"{product.price:<10}"
                f"{product.quantity:<8}"
                f"{amount:<10}"
            )

        print("-" * 40)

        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax()
        grand_total = self.calculate_grand_total()

        print(f"{'Subtotal:':<30}{subtotal}")
        print(f"{'Tax (5%):':<30}{tax}")
        print(f"{'Grand Total:':<30}{grand_total}")
        print("=" * 40)


# Create product objects
laptop = Product("Laptop", 50000, 2)
mouse = Product("Mouse", 500, 3)

# Create a bill
bill = Bill()

# Add products
bill.add_product(laptop)
bill.add_product(mouse)

# Display final bill
bill.display_bill()


