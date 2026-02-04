from Models.Customer_models import Customer
from database import customer_collection

def create_customer():
    customer = Customer(
        customer_id= input("Enter customer id: "),
        first_name= input("Enter first name: "),
        last_name= input("Enter last name: "),
        email= input("Enter email: "),
        phone_number= input("Enter phone number: ")
    )

    customer_collection.insert_one(customer.to_dict())
    print("Customer created successfully")
    return customer

def get_all_customers():
    customers = []

    # 🔹 Exclude MongoDB _id
    for customer in customer_collection.find({}, {'_id': 0}):
        customers.append(Customer(**customer))

    if not customers:
        print("No customers found")
        return
    
    print("\n--------- List of Customers ---------")
    print("{:<15} {:<15} {:<25} {:<15}".format("First Name", "Last Name", "Email", "Phone"))
    print("-"*70)

    for cus in customers:
        print("{:<15} {:<15} {:<25} {:<15}".format(
            cus.first_name,
            cus.last_name,
            cus.email,
            cus.phone_number
        ))

    return customers




