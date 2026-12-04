CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    price INT NOT NULL
);

INSERT INTO products (name, price)
VALUES
    ('TV', 200),
    ('DVD Players', 80),
    ('remote', 10),
    ('microphone', 30),
    ('Car', 40);

ALTER TABLE products ADD COLUMN in_sale BOOLEAN DEFAULT False;
ALTER TABLE products ADD COLUMN created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL;

INSERT INTO products (name, price)
VALUES ('pencil', 200);

ALTER TABLE products ADD COLUMN is_sale BOOLEAN DEFAULT False;
ALTER TABLE products ADD COLUMN inventory INT DEFAULT 0 NOT NULL;

INSERT INTO products (name, price, is_sale)
VALUES ('pencil sharpener', 4, True);

INSERT INTO products (name, price, inventory)
VALUES ('keyboard', 28, 50);

INSERT INTO products (name, price, inventory)
VALUES
    ('soda', 2, 10),
    ('pizza', 13, 22),
    ('toothbrush', 2, 8),
    ('toilet paper', 4, 100),
    ('xbox', 380, 45);

INSERT INTO products (name, price)
VALUES
    ('TV BLUE', 100),
    ('TV RED', 200),
    ('TV YELLOW', 50);

INSERT INTO products (name, price, inventory)
VALUES
    ('chicken', 40, 10),
    ('chicken', 40, 10),
    ('tortilla', 4, 1000);

INSERT INTO products (name, price, inventory)
VALUES ('car', 10000, 1000) RETURNING *;

INSERT INTO products (name, price, inventory)
VALUES ('car', 10000, 1000) RETURNING id, created_at, price;

UPDATE products SET price = 2 WHERE name = 'pencil';
ALTER TABLE products RENAME COLUMN in_sale TO is_sale;

SELECT name, id, price FROM products;
SELECT id AS products_id FROM products;
SELECT * FROM products WHERE id = 10;
SELECT * FROM products WHERE id = 3;
SELECT * FROM products WHERE inventory = 0;
SELECT * FROM products WHERE name = 'TV';
SELECT * FROM products WHERE price >= 80;
SELECT * FROM products WHERE inventory != 0;
SELECT * FROM products WHERE inventory <> 0;
SELECT * FROM products WHERE inventory > 0 AND price > 20;
SELECT * FROM products WHERE price > 100 OR price < 20;
SELECT * FROM products WHERE id IN (1,2,3);
SELECT * FROM products WHERE name LIKE 'TV%';
SELECT * FROM products WHERE name LIKE '%en%';
SELECT * FROM products WHERE name NOT LIKE '%e';
SELECT * FROM products ORDER BY price;
SELECT * FROM products ORDER BY price DESC;
SELECT * FROM products ORDER BY price ASC;
SELECT * FROM products ORDER BY inventory DESC, price ASC;
SELECT * FROM products LIMIT 5;
SELECT * FROM products LIMIT 5 OFFSET 2;

DELETE FROM products WHERE id = 10;
DELETE FROM products WHERE id = 11 RETURNING *;

UPDATE products SET name = 'flour tortilla', price = 40 WHERE id = 19;
UPDATE products SET is_sale = True WHERE id = 21 RETURNING *;


CREATE TABLE posts (
    id SERIAL PRIMARY KEY NOT NULL,
    title VARCHAR NOT NULL,
    content VARCHAR NOT NULL,
    publish BOOLEAN NOT NULL DEFAULT True,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO posts (title, content)
VALUES 
    ('post 1', 'first post'),
    ('post 2', 'second post');
