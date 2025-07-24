from lib.space import Space
class SpaceRepository():
    
    def __init__(self, connection):
        self.connection = connection

    def all(self):
        rows = self.connection.execute('SELECT * FROM spaces')
        spaces = []
        for row in rows:
            item = Space(row['id'], row['name'], row['description'], row['price_per_night'], row['user_id'])
            spaces.append(item)
        return spaces
    
    def find(self, id):
        rows = self.connection.execute('SELECT * FROM spaces WHERE id = %s', [id])
        row = rows[0]
        return Space(row['id'], row['name'], row['description'], row['price_per_night'], row['user_id'])
    
    def find_by_user_id(self, user_id):
        rows = self.connection.execute("SELECT * FROM spaces WHERE user_id = %s", [user_id])
        return [Space(row["id"], row["name"], row["description"], row["price_per_night"], row["user_id"]) for row in rows]
    
    def create(self, space):
        self.connection.execute('INSERT INTO spaces (name, description, price_per_night, user_id) VALUES(%s, %s, %s, %s)', [space.name, space.description, space.price_per_night, space.user_id])
        return None
    
    def delete(self, id):
        self.connection.execute('DELETE FROM spaces WHERE id = %s', [id])
        return None