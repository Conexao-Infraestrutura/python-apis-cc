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

ALTER TABLE posts ADD COLUMN user_id INTEGER NOT NULL;
ALTER TABLE posts
ADD CONSTRAINT posts_users_fkey
FOREIGN KEY (user_id)
REFERENCES users (id)
ON DELETE CASCADE;

INSERT INTO users (email, password) 
VALUES ('master@hotmail.com', '$2b$12$GMwSCyIhIz9aPtqhAfW6COkOO6pZ7XaMHLViLVvus3bsmAAk5AoeW');
INSERT INTO users (email, password) 
VALUES ('gumball@hotmail.com', '$2b$12$jPMYni3JgLEJgNetocM6kenXynBbslwl7w1Mjy.kcR1wDfDJN1RN.');
INSERT INTO users (email, password)
VALUES ('nicole@hotmail.com', '$2b$12$XdUhBurzdVeh/J2N.1Weju6YCOhRtHIrPcjG709hbKVOCPa8vgZqO');

INSERT INTO posts (title, content, owner_id)
VALUES 
    ('post 1', 'first post', 2),
    ('post 2', 'second post', 3);

CREATE TABLE votes (
    post_id INT,
    user_id INT,
    PRIMARY KEY (post_id, user_id)
);

ALTER TABLE votes
ADD CONSTRAINT votes_posts_fk
FOREIGN KEY (post_id)
REFERENCES posts (id)
ON DELETE CASCADE;

ALTER TABLE votes
ADD CONSTRAINT votes_users_fk
FOREIGN KEY (user_id)
REFERENCES users (id)
ON DELETE CASCADE;

INSERT INTO votes (post_id, user_id)
VALUES 
    ('5', '2'),
    ('5', '3');

SELECT users.id, users.email
FROM posts
LEFT JOIN users ON users.id = posts.owner_id;

SELECT users.id
FROM posts
LEFT JOIN users ON posts.owner_id = users.id GROUP BY users.id;

SELECT users.id, COUNT(posts.id)
FROM posts
RIGHT JOIN users ON posts.owner_id = users.id GROUP BY users.id;