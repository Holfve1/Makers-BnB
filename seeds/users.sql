DROP TABLE IF EXISTS users;
DROP SEQUENCE IF EXISTS users_id_seq;

CREATE SEQUENCE IF NOT EXISTS users_id_seq;
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255),
    password VARCHAR(255),
    email VARCHAR(255),
    phone_number VARCHAR(11)
);

INSERT INTO users (username, password, email, phone_number) VALUES ('Dave', 'HelloWorld1!', 'dave@dave.com', '07123456789');
INSERT INTO users (username, password, email, phone_number) VALUES ('Karen', 'HelloWorld2!', 'karen@dave.com', '07987654321');
INSERT INTO users (username, password, email, phone_number) VALUES ('Scott', 'HelloWorld3!', 'scott@dave.com', '07067543278');
INSERT INTO users (username, password, email, phone_number) VALUES ('John', 'HelloWorld4!', 'john@dave.com', '07984386385');