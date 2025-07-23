class Space():
    def __init__(self, id, name, description, price_per_night, user_id):
        self.id = id
        self.name = name 
        self.description = description
        self.price_per_night = price_per_night
        self.user_id = user_id

    # def __eq__(self, other):
    #     return self.__dict__ == other.__dict__

    # I know the below looks needlessly complex! But the normal __eq__ funcion above
    # doesn't like floats, and we need them for currency

    def __eq__(self, other):
        if not isinstance(other, Space):
            return False
        return (
            self.id == other.id and
            self.name == other.name and
            self.description == other.description and
            float(self.price_per_night) == float(other.price_per_night) and
            self.user_id == other.user_id
        )
    
    def __repr__(self):
        return f"Space({self.id}, {self.name}, {self.description}, {self.price_per_night:.2f}, {self.user_id})"
