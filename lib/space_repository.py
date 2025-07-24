from lib.space import Space

class SpaceRepository:
    def __init__(self, connection):
        self.connection = connection

    def all(self):
        rows = self.connection.execute("SELECT * FROM listings")
        return [Space(row["id"], row["person"], row["location"], row["type"], row["start_date"], row["end_date"], row["price_per_night"]) for row in rows]

    def find(self, id):
        rows = self.connection.execute("SELECT * FROM listings WHERE id = %s", [id])
        row = rows[0]
        return Space(row["id"], row["person"], row["location"], row["type"], row["start_date"], row["end_date"], row["price_per_night"])

    def create(self, space):
        self.connection.execute(
            "INSERT INTO listings (person, location, type, start_date, end_date, price_per_night) VALUES (%s, %s, %s, %s, %s, %s)",
            [space.person, space.location, space.type, space.start_date, space.end_date, space.price_per_night]
        )
        return None

    def search(self, location, type, start_date, end_date, price_min, price_max):
        rows = self.connection.execute(
            """
            SELECT * FROM listings
            WHERE location ILIKE %s
            AND type ILIKE %s
            AND start_date <= %s
            AND end_date >= %s
            AND price_per_night BETWEEN %s AND %s
            """,
            [f"%{location}%", f"%{type}%", start_date, end_date, price_min, price_max]
        )
        return [Space(row["id"], row["person"], row["location"], row["type"], row["start_date"], row["end_date"], row["price_per_night"]) for row in rows]
