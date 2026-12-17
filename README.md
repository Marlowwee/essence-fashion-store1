# CHRONOVA — My Online Watch Shop

**Student code:** Add your student code here.  
**My shop sells:** Watches — classic, modern and sport timepieces.

## 1. My files

| File | Part | What it does |
|---|---|---|
| `index.html` | Frontend | Shop homepage and product catalogue. |
| `css/style.css` | Frontend | Page layout, colours, typography and mobile design. |
| `js/shop-api.js` | Frontend | Calls the API and manages search, filters and shopping bag. |
| `register.html` | Frontend | Registration form that sends customer data to the backend. |
| `server.py` | Backend | Python HTTP server with product and registration API endpoints. |
| `database.sql` | Database | Creates products, users and orders and inserts six watches. |
| `shop.db` | Database | SQLite database file created when the server starts. |
| `images/diagram.png` | Diagram | Frontend → Backend → Database flow. |
| `images/database.png` | Database design | Visual schema of the three database tables. |

## 2. Diagram

**My diagram in words:** The customer opens `index.html`. JavaScript in `js/shop-api.js` sends an HTTP request to `server.py`. The backend runs an SQL query in `shop.db`, receives rows, and returns JSON. The browser displays the products. Registration uses a POST request and inserts a new user row.

## 3. Database

The database has three tables:
- **products** stores my six watches. My own columns include `category`, `image_url`, `description`, `tag` and `stock`.
- **users** stores customer names, unique email addresses and password hashes.
- **orders** records which customer bought which product, the quantity and order date.

**What is a primary key? Example from your tables.** A primary key is a unique value that identifies one row. For example, `products.id` identifies each watch and `users.id` identifies each customer.

**How does orders connect users and products?** The `orders` table contains `user_id` and `product_id` foreign keys. They point to `users.id` and `products.id`, so each order links a customer with a product and quantity.

## 4. SQL queries

| Task | SQL query |
|---|---|
| Show all products | `SELECT * FROM products;` |
| Show products cheaper than $350 | `SELECT * FROM products WHERE price < 350;` |
| Show products from cheap to expensive | `SELECT * FROM products ORDER BY price ASC;` |
| Add a new user | `INSERT INTO users(name,email,password_hash) VALUES('Alex','alex@example.com','replace-with-a-hash');` |
| Show all orders of user 1 | `SELECT * FROM orders WHERE user_id = 1;` |

## 5. In my words

1. **What does the frontend do?** It is the part customers see. It displays the watches and lets people search, filter and add products to a shopping bag.
2. **What does the backend do?** The Python backend receives requests, reads products from the database, checks registration details and saves new users.
3. **Why does the shop need a database?** It stores product and customer information in an organised way so the data is still available after the server restarts.
4. **What happens when a user clicks Register?** The browser checks the form. JavaScript sends the details to `/api/register`. Python validates them, hashes the password and inserts a new row into `users`. Then it returns a success or error message.
5. **What was the most difficult part? How did I solve it?** Connecting the frontend to the backend was the most difficult part. I solved it by creating an API route in Python and using JavaScript `fetch()` to request products and send registration data.

## Run the project

1. Install Python 3.
2. Open a terminal in the repository folder.
3. Run `python server.py`.
4. Open `https://essence-fashion-store1-1.onrender.com/`. The server creates `shop.db` and loads the watches from `database.sql`.

**Important:** This is a school demonstration. Checkout does not process payments. The sample registration endpoint uses SHA-256 to demonstrate hashing; a production shop should use Argon2 or bcrypt, HTTPS, secure sessions and stronger validation.
