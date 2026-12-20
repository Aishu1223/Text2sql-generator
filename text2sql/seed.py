"""Creates a sample e-commerce SQLite database. Replace with your own DB via DB_PATH."""
import random, sqlite3, datetime as dt

SCHEMA = """
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT, city TEXT, country TEXT, created_at DATE);
CREATE TABLE products  (id INTEGER PRIMARY KEY, name TEXT NOT NULL, category TEXT, price REAL, stock INTEGER);
CREATE TABLE orders    (id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id), order_date DATE, status TEXT, total_amount REAL);
CREATE TABLE order_items (id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders(id), product_id INTEGER REFERENCES products(id), quantity INTEGER, unit_price REAL);
"""

def main(path="sample.db"):
    random.seed(42)
    con = sqlite3.connect(path)
    con.executescript(SCHEMA)
    cities = [("London", "UK"), ("Paris", "France"), ("Berlin", "Germany"), ("Mumbai", "India"), ("Hyderabad", "India"), ("New York", "USA")]
    first = ["Asha", "Ben", "Chen", "Dana", "Eli", "Fatima", "Gita", "Hugo", "Ines", "Jon", "Kavya", "Liam", "Maya", "Noor", "Omar", "Priya"]
    for i, n in enumerate(first, 1):
        c, k = random.choice(cities)
        con.execute("INSERT INTO customers VALUES (?,?,?,?,?,?)", (i, n, n.lower() + "@example.com", c, k, f"202{random.randint(1,4)}-{random.randint(1,12):02d}-15"))
    cats = {"Electronics": 150, "Books": 20, "Home": 60, "Toys": 30}
    pid = 0
    for cat, base in cats.items():
        for j in range(1, 5):
            pid += 1
            con.execute("INSERT INTO products VALUES (?,?,?,?,?)", (pid, f"{cat} item {j}", cat, round(base * random.uniform(.5, 2), 2), random.randint(0, 200)))
    oid = iid = 0
    for _ in range(80):
        oid += 1
        d = dt.date(2023, 1, 1) + dt.timedelta(days=random.randint(0, 700))
        total = 0
        items = []
        for _ in range(random.randint(1, 4)):
            p = random.randint(1, pid); q = random.randint(1, 5)
            price = con.execute("SELECT price FROM products WHERE id=?", (p,)).fetchone()[0]
            items.append((p, q, price)); total += q * price
        con.execute("INSERT INTO orders VALUES (?,?,?,?,?)", (oid, random.randint(1, 12), d.isoformat(), random.choice(["pending", "shipped", "delivered", "cancelled"]), round(total, 2)))
        for p, q, price in items:
            iid += 1
            con.execute("INSERT INTO order_items VALUES (?,?,?,?,?)", (iid, oid, p, q, price))
    con.commit(); con.close()

if __name__ == "__main__":
    main()
