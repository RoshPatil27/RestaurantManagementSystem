from database import menu_collection
from Models.Menu_Models import Menu

def add_menu():
    menu = Menu(
        menu_id= input("Enter menu id: "),
        menu_name= input("Enter menu name: "),
        menu_price= input("Enter menu price: "),
        menu_description= input("Enter menu description: ")
    )

    menu_collection.insert_one(menu.to_dict())
    print("Menu added successfully")

    return menu

def update_menu():
    menu_id = input("Enter menu id: ")
    field = input("Enter field to update (menu_name, menu_price, menu_description): ")
    value = input("Enter new value: ")

    result = menu_collection.update_one({"menu_id": menu_id}, {"$set": {field: value}})

    if result.modified_count > 0:
        print("Menu updated successfully")
    else:
        print("Menu not found")

    return

def delete_menu():
    menu_id = input("Enter menu id: ")

    result = menu_collection.delete_one({"menu_id": menu_id})

    if result.deleted_count > 0:
        print("Menu deleted successfully")
    else:
        print("Menu not found")

    return

def show_all_menu():
    menus = []

    # Exclude MongoDB _id only
    for menu in menu_collection.find({}, {'_id': 0}):
        menus.append(Menu(**menu))

    if not menus:
        print("No menus found")
        return

    print("\n--------- RESTAURANT MENU ---------")
    print("{:<10} {:<25} {:<10}".format("Menu ID", "Item Name", "Price"))
    print("-" * 50)

    for menu in menus:
        data = menu.to_dict()
        print("{:<10} {:<25} ₹{:<10}".format(
            data["menu_id"],
            data["menu_name"],
            data["menu_price"]
        ))

    return menus
