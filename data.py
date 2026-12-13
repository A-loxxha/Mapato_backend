import json

from customer import Customer
from order import Order
from order_item import OrderItem
from product import Product

FILE = "data.json"


def save_data(customers, products, orders):
    data = {"customers": [], "products": [], "orders": []}
    for customer in customers:
        data["customers"].append(customer.to_dictionary())
    for product in products:
        data["products"].append(product.to_dictionary())
    for order in orders:
        data["orders"].append(order.to_dictionary())

    with open(FILE, "w") as file:
        json.dump(data, file, indent=2)


def load_data():
    customers = []
    products = []
    orders = []

    try:
        with open(FILE) as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return customers, products, orders

    for info in data["customers"]:
        customers.append(Customer(info["id"], info["name"], info["phone"]))
    for info in data["products"]:
        products.append(Product(info["id"], info["name"], info["price"], info["stock"]))

    customer_by_id = {}
    for customer in customers:
        customer_by_id[customer.id] = customer
    product_by_id = {}
    for product in products:
        product_by_id[product.id] = product

    for info in data["orders"]:
        order = Order(info["id"], customer_by_id[info["customer_id"]], info["date"])
        for item in info["items"]:
            product = product_by_id[item["product_id"]]
            order.items.append(OrderItem(product, item["quantity"], item["price"]))
        orders.append(order)

    return customers, products, orders
