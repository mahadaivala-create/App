
from flask import Flask, jsonify
import os

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 35},
]

cart = []
orders = []

# Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to Grocery Store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/place_order">Place Order</a><br><br>
    <a href="/orders">View Orders</a>
    """

# View products
@app.route("/products")
def view_products():
    return jsonify(products)

# Add rice to cart
@app.route("/cart")
def add_cart():
    rice = products[0].copy()
    cart.append(rice)

    return jsonify({
        "message": "Rice added to cart",
        "cart": cart
    })

# View cart
@app.route("/view_cart")
def view_cart():
    total = sum(item["price"] for item in cart)

    return jsonify({
        "cart": cart,
        "total": total
    })

# Place order
@app.route("/place_order", methods=["GET", "POST"])
def place_order():

    if not cart:
        return jsonify({
            "message": "Cart is empty. Add products first."
        }), 400

    total = sum(
        float(item["price"]) for item in cart
    )

    order = {
        "order_id": len(orders) + 1,
        "items": cart.copy(),
        "total": total,
        "status": "Order Confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify({
        "message": "Order placed successfully!",
        "order": order
    })

# View orders
@app.route("/orders")
def view_orders():
    return jsonify(orders)

# Run application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
