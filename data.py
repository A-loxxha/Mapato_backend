"""Saving to and loading from data.json"""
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
    """Return three lists: customers, products, orders."""
    customers = []
    products = []
    orders = []

    try:
        with open(FILE) as file:
            data = json.load(file)
    except FileNotFoundError:
        return customers, products, orders        # first run: nothing saved yet

    for d in data["customers"]:
        customers.append(Customer(d["id"], d["name"], d["phone"]))
    for d in data["products"]:
        products.append(Product(d["id"], d["name"], d["price"], d["stock"]))

    # Orders only saved ids, so we look the real objects up again
    customer_by_id = {}
    for customer in customers:
        customer_by_id[customer.id] = customer
    product_by_id = {}
    for product in products:
        product_by_id[product.id] = product

    for d in data["orders"]:
        order = Order(d["id"], customer_by_id[d["customer_id"]], d["date"])
        for item in d["items"]:
            product = product_by_id[item["product_id"]]
            order.items.append(OrderItem(product, item["quantity"], item["price"]))
        orders.append(order)

    return customers, products, orders
