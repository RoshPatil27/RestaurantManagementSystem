class Order:
    def __init__(self, customer_id, order_id, items, order_status, date, total_price):
        self.customer_id = customer_id
        self.order_id = order_id
        self.items = items              # list of menu items
        self.order_status = order_status
        self.date = date
        self.total_price = total_price

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "order_id": self.order_id,
            "items": self.items,
            "order_status": self.order_status,
            "date": self.date,
            "total_price": self.total_price
        }
