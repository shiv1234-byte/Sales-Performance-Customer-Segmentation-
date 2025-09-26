-- customers table
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    region TEXT,
    join_date DATE
);

-- orders table
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    product_id INTEGER,
    quantity INTEGER,
    price REAL,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
);

-- products table
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT
);
INSERT INTO customers (customer_id,name,region,join_date) VALUES
(1,'Alice','North','2023-01-01'),
(2,'Bob','South','2023-02-15'),
(3,'Charlie','East','2023-03-20');

INSERT INTO products (product_id,product_name,category) VALUES
(101,'Laptop','Electronics'),
(102,'Shoes','Apparel'),
(103,'Headphones','Electronics');

INSERT INTO orders (order_id,customer_id,order_date,product_id,quantity,price) VALUES
(1001,1,'2023-08-01',101,1,800),
(1002,2,'2023-08-02',102,2,50),
(1003,1,'2023-09-05',103,1,100),
(1004,3,'2023-09-07',101,1,900);
