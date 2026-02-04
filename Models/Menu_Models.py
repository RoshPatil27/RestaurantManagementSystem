class Menu:
    def __init__(self, menu_id, menu_name, menu_price, menu_description):
        self.menu_id = menu_id
        self.menu_name = menu_name
        self.menu_price = menu_price
        self.menu_description = menu_description

    def to_dict(self):
        return {
            'menu_id': self.menu_id,
            'menu_name': self.menu_name,
            'menu_price': self.menu_price,
            'menu_description': self.menu_description
        }