DROP TABLE IF EXISTS listings;
DROP SEQUENCE IF EXISTS listings_id_seq;

CREATE SEQUENCE listings_id_seq;
CREATE TABLE listings (
    id SERIAL PRIMARY KEY,
    person VARCHAR(255),
    location VARCHAR(255),
    type VARCHAR(100),
    start_date DATE,
    end_date DATE,
    price_per_night DECIMAL(10, 2)
);

INSERT INTO listings (person, location, type, start_date, end_date, price_per_night)
VALUES 
('Dave', 'London', 'Flat', '2025-07-24', '2026-12-31', 150.00),
('Karen', 'Manchester', 'Terraced', '2025-07-24', '2026-11-30', 90.00),
('Scott', 'Bristol', 'Detached', '2025-07-24', '2026-10-31', 180.00),
('John', 'Leeds', 'Apartment', '2025-07-24', '2026-09-30', 110.00);
