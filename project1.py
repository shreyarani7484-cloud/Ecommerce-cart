#class 1 -> product
class Product:
    def __init__(self,pid,name,price):
        self.pid=pid
        self.name=name
        self.price=price

#class 2 -> Items added to cart
class CartItem:
    def __init__(self,product,quantity):
        self.product=product
        self.quantity=quantity
    def get_total_price(self):
        return self.product.price * self.quantity
#class 3 -> Shopping cart
class Shoppingcart:
    def __init__(self):
        self.items = []

    def add_item(self,product,quantity):
        self.items.append(CartItem(product,quantity))
        print(f"{quantity}*{product.name}  added to cart.")

    def remove_item(self,pid):
        for item in self.items:
            if item.product.pid == pid:
                self.items.remove(item)
                print("Item removed successfully!")
                return
            print("Item not found in cart.")

    def view_cart(self):
        print("\n----- your cart-----")
        if not self.items:
            print("cart is Empty!")
            return
        for item in self.items:
            print(f"{item.product.name} | quantity:{item.quantity} | price:{item.get_total_price()}")
            print("-----------------\n")
    def get_bill(self):
        total=sum(item.get_total_price() for item in self.items)
        print(f"your Total Bill: {total}")
        return total
    
# Sample Products List

Products=[
    Product(1, "Laptop", 50000),
    Product(2, "Headphones", 1500),
    Product(3, "Smartphone", 25000),
    Product(4, "Keyboard", 1000)
]

#main program 
cart = Shoppingcart()
while True:
    print("1. View Products")
    print("2. Add to cart")
    print("3. Remove from cart")
    print("4. View cart")
    print("5. Generate Bill")
    print("6. Exit")

    choice = int(input("Enter choice:"))
    if choice == 1:
        print("\n--- Product List ---")

        for p in Products:
            print(f"{p.pid}. {p.name}- {p.price}")
        print()

    elif choice == 2:
        pid = int(input("Enter Product ID:"))
        quantity = int(input("Enter quantity:"))
        found = False
        for p in Products:
            if p.pid == pid:
                cart.add_item(p, quantity)
                found = True
                break
        if not found:
            print(" Invalid Product ID!")

    elif choice == 3:
        pid = int(input("Enter Product ID to remove:"))
        cart.remove_item(pid)

    elif choice == 4:
        cart.view_cart()

    elif choice == 5:
        cart.get_bill()

    elif choice == 6:
        print("Thankyou for shopping!")
        break
    else:
        print("Invalid option! Try again.")


