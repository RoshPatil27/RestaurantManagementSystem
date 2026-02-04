class Customer:
    def __init__(self, first_name, last_name, email, phone_number, customer_id):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone_number = phone_number
        self.customer_id = customer_id

    def to_dict(self):
        return {
            'first_name': self.first_name,
            'last_name': self.last_name,
            'email': self.email,
            'phone_number': self.phone_number,
            'customer_id': self.customer_id
        }