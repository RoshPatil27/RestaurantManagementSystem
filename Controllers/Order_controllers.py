from datetime import datetime
from database import order_collection, menu_collection
from Models.Order_Models import Order
import uuid


def place_order():
    customer_id = input("Enter Customer ID: ")

    items = []
    total_price = 0

    while True:
        menu_id = input("Enter Menu ID to order (or 'done'): ")
        if menu_id.lower() == "done":
            break

        menu = menu_collection.find_one({"menu_id": menu_id})
        if not menu:
            print("Menu item not found.")
            continue

        # 🔹 Convert price to integer
        price = int(menu["menu_price"])

        item = {
            "menu_id": menu_id,
            "name": menu["menu_name"],
            "price": price,
            "description": menu.get("menu_description", "N/A")
        }

        items.append(item)
        total_price += price

        print(f"Added {menu['menu_name']} - ₹{price} to the order.")

    if not items:
        print("No items selected.")
        return

    order_id = str(uuid.uuid4())[:8]
    today_date = datetime.now().strftime("%Y-%m-%d")

    order = Order(
        customer_id=customer_id,
        order_id=order_id,
        items=items,
        order_status="Ordered",
        date=today_date,
        total_price=total_price
    )

    order_collection.insert_one(order.to_dict())

    print("\nOrder placed successfully!")
    print(f"Order ID: {order_id}")
    print(f"Total Bill: ₹{total_price}")
    print(f"Date: {today_date}")

    return

def view_orders():
    orders = list(order_collection.find({}, {'_id': 0}))

    if not orders:
        print("No orders found")
        return

    print("\n--------- List of Orders ---------")
    for order in orders:
        print(f"\nOrder ID: {order['order_id']}")
        print(f"Customer: {order['customer_id']}")
        print(f"Date: {order['date']}")
        print("Items:")
        for item in order["items"]:
            print(f" - {item['name']} | ₹{item['price']}")
        print(f"Total: ₹{order['total_price']}")

    return

def cancel_item():
    order_id = input("Enter Order ID: ")
    menu_id = input("Enter Menu ID to remove: ")

    order = order_collection.find_one({"order_id": order_id})

    if not order:
        print("Order not found.")
        return

    items = order.get("items", [])

    new_items = [item for item in items if item["menu_id"] != menu_id]

    if len(items) == len(new_items):
        print("Item not found in this order.")
        return

    new_total = sum(item["price"] for item in new_items)

    order_collection.update_one(
        {"order_id": order_id},
        {"$set": {"items": new_items, "total_price": new_total}}
    )

    print("Item canceled successfully!")
    print(f"Updated Total: ₹{new_total}")

    return

def cancel_order():
    order_id = input("Enter Order ID: ")

    order = order_collection.find_one({"order_id": order_id})

    if not order:
        print("Order not found.")
        return

    order_collection.delete_one({"order_id": order_id})

    print("Order canceled successfully.")

    return

def update_order_status():
    order_id = input("Enter Order ID: ")
    new_status = input("Enter new status: ")

    order = order_collection.find_one({"order_id": order_id})

    if not order:
        print("Order not found.")
        return

    order_collection.update_one(
        {"order_id": order_id},
        {"$set": {"order_status": new_status}}
    )

    print("Order status updated successfully.")

    return

def bill_order():
    order_id = input("Enter Order ID: ")

    order = order_collection.find_one({"order_id": order_id})

    if not order:
        print("Order not found.")
        return

    print("\n--------- Bill ---------")
    print(f"Order ID: {order['order_id']}")
    print(f"Date: {order['date']}")
    print("Items:")
    for item in order["items"]:
        print(f" - {item['name']} | ₹{item['price']}")
    print(f"Total: ₹{order['total_price']}")
    print("------------------------")

    return