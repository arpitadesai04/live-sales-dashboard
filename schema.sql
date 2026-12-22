DROP TABLE IF EXISTS order_items, orders, products;

CREATE TABLE products (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  price INT NOT NULL,
  stock INT NOT NULL
);
CREATE TABLE orders (
  id SERIAL PRIMARY KEY,
  total INT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE order_items (
  order_id INT REFERENCES orders(id),
  product_id INT REFERENCES products(id),
  quantity INT NOT NULL,
  price INT NOT NULL
);

INSERT INTO products (name, price, stock) VALUES
  ('Wireless mouse', 599, 40), ('Keyboard', 1199, 30), ('Headphones', 1999, 25),
  ('USB cable', 199, 80), ('Laptop stand', 899, 12), ('Webcam', 2499, 8),
  ('Power bank', 1499, 35), ('Desk lamp', 749, 20);
