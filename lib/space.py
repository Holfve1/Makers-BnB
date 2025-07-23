class Space():
    def __init__(self, id, name, description, price_per_night):
        self.id = id
        self.name = name 
        self.description = description
        self.price_per_night = price_per_night

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"Space({self.id}, {self.name}, {self.description}, {self.price_per_night:.2f})"
    
    #     # --- Validation Methods ---
    # @staticmethod
    # def name_suitable(name):
    #     """
    #     Validates if the space name is suitable (e.g., between 3 and 100 characters).
    #     """
    #     return 3 <= len(name) <= 100

    # @staticmethod
    # def description_suitable(description):
    #     """
    #     Validates if the space description is suitable (e.g., between 10 and 500 characters).
    #     """
    #     return 10 <= len(description) <= 500

    # @staticmethod
    # def price_per_night_suitable(price_per_night):
    #     """
    #     Validates if the price_per_night is a positive number.
    #     Accepts string input for easier form processing.
    #     """
    #     try:
    #         price_float = float(price_per_night)
    #         return price_float > 0
    #     except ValueError:
    #         return False
