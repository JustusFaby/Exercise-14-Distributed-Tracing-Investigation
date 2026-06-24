from flask import Flask
import time

app = Flask(__name__)

@app.route("/checkout")
def checkout():

    print("checkout-service started")

    print("inventory-service completed in 0.2s")

    print("payment-service started")

    time.sleep(4.2)

    print("payment-service completed in 4.2s")

    return "Order placed"

app.run(host="0.0.0.0", port=5000)