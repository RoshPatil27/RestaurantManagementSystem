from flask import Flask
from Controllers.Menu_conntrollers import (
    add_menu,
    update_menu,
    delete_menu,
    show_all_menu
)
from Controllers.Order_controllers import (
    place_order,
    view_orders,
    cancel_order,
    update_order_status,
    cancel_item,
    bill_order
)
from Controllers.Customer_controllers import create_customer, get_all_customers

app = Flask(__name__)

def main():
    while True:
        print("\n--------- RESTAURANT MANAGEMENT SYSTEM ---------")
        print("1. Create Menu")
        print("2. Update Menu")
        print("3. Delete Menu")
        print("4. Show All Menu")
        print("5. Place Order")
        print("6. View Orders")
        print("7. Cancel Order")
        print("8. Update Order Status")
        print("9. Cancel Item")
        print("10. Bill Order")
        print("11. Create Customer")
        print("12. Get All Customers")
        print("13. Exit")
        print("-----------------------------------------------")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Create Menu")
            add_menu()
        elif choice == "2":
            print("Update Menu")
            update_menu()
        elif choice == "3":
            print("Delete Menu")
            delete_menu()
        elif choice == "4":
            print("Show All Menu")
            show_all_menu()
        elif choice == "5":
            print("Place Order")
            place_order()
        elif choice == "6":
            print("View Orders")
            view_orders()
        elif choice == "7":
            print("Cancel Order")
            cancel_order()
        elif choice == "8":
            print("Update Order Status")
            update_order_status()
        elif choice == "9":
            print("Cancel Item")
            cancel_item()
        elif choice == "10":
            print("Bill Order")
            bill_order()
        elif choice == "11":
            print("Create Customer")
            create_customer()
        elif choice == "12":
            print("Get All Customers")
            get_all_customers()
        elif choice == "13":
            break
        else:
            print("Invalid choice. Please try again.")

    print("Goodbye!")

if __name__ == "__main__":
    main()

