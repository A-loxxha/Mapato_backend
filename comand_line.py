from customer import Customer
from data import load_data, save_data
from order import Order
from product import Product

customers, products, orders = load_data()

def save():
    save_data(customers,products, orders)

def ask_number(prompt, option=int):
            return option(input(prompt))

def find(item, item_id):
        for item in items:
                if item.id ==item_id:
                    return item
                else:
                    print("Not Found")

def add_customer():
    try:
        customers.append(Customer(len(customers) + 1, input("Name: "), input("Phone: ")))
        save()
    except ValueError as error:
        print("  Invalid:", error)


def view_customers():
    for c in customers:
        print(f"  {c.id}. {c.name} | {c.phone} | orders: {len(c.orders)} | spent: Ksh {c.total_spent():.2f}")


def update_customer():
    view_customers()
    customer = find(customers, ask_number("Customer ID to update: "))
    if customer is not None:
        old_name, old_phone = customer.name, customer.phone
        try:
            customer.name = input("New name: ")
            customer.phone = input("New phone: ")
            save()
        except ValueError as error:
            customer.name, customer.phone = old_name, old_phone     # undo
            print("  Invalid:", error)


def add_product():
    try:
        products.append(Product(len(products) + 1, input("Product name: "),
                                ask_number("Price: ", float), ask_number("Stock: ")))
        save()
    except ValueError as error:
        print("  Invalid:", error)


def view_products():
    for p in products:
        print(f"  {p.id}. {p.name} | Ksh {p.price:.2f} | stock: {p.stock}")


def create_order():
    view_customers()
    customer = find(customers, ask_number("Customer ID: "))
    if customer is not None:
        order = Order(len(orders) + 1, customer)
        while True:
            view_products()
            product_id = ask_number("Product ID (0 to finish): ")
            if product_id == 0:
                break
            product = find(products, product_id)
            if product is not None:
                try:
                    order.add_item(product, ask_number("Quantity: "))
                except ValueError as error:
                    print("  Invalid:", error)
        if len(order.items) == 0:
            customer.orders.remove(order)               # nothing added, drop it
            print("  Order cancelled")
        else:
            orders.append(order)
            save()
            print(f"  Order {order.id} created: Ksh {order.total():.2f}")


def view_orders():
    for o in orders:
        print(f"  Order {o.id} | {o.date} | {o.customer.name} | Ksh {o.total():.2f}")
        for item in o.items:
            print(f"      {item.quantity} x {item.product.name} @ Ksh {item.price:.2f}")


MENU = {
    "1": ("Add customer", add_customer),
    "2": ("View customers", view_customers),
    "3": ("Update customer", update_customer),
    "4": ("Add product", add_product),
    "5": ("View products", view_products),
    "6": ("Create order", create_order),
    "7": ("View orders", view_orders),
}


def run():
    while True:
        print("\n--- MENU ---")
        for key in MENU:
            print(key + ". " + MENU[key][0])
        choice = input("Choose (0 to exit): ")
        if choice == "0":
            break
        elif choice in MENU:
            MENU[choice][1]()
        else:
            print("  Invalid choice")