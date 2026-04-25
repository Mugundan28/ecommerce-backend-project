import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="ecommerce_db"
)

cursor = conn.cursor()

while True:
    print("\n==== E-Commerce Menu ====")
    print("1. View Users")
    print("2. View Products")
    print("3. View Orders")
    print("4. Place Order")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # ✅ View Users
    if choice == "1":
        cursor.execute("SELECT * FROM users")
        for row in cursor:
            print(row)

    # ✅ View Products
    elif choice == "2":
        cursor.execute("SELECT * FROM products")
        for row in cursor:
            print(row)

    # ✅ View Orders (JOIN)
    elif choice == "3":
        query = """
        SELECT 
        u.name,
        o.order_id,
        p.product_name,
        oi.quantity,
        p.price,
        (p.price * oi.quantity) AS total
        FROM orders o
        JOIN users u ON o.user_id = u.user_id
        JOIN order_items oi ON o.order_id = oi.order_id
        JOIN products p ON oi.product_id = p.product_id
        """
        cursor.execute(query)
        for row in cursor:
            print(row)

    # 🔥 Place Order (ADVANCED)
    elif choice == "4":
        try:
            print("\nAvailable Users:")
            cursor.execute("SELECT * FROM users")
            for row in cursor:
                print(row)

            user_id = int(input("Enter user_id: "))

            print("\nAvailable Products:")
            cursor.execute("SELECT * FROM products")
            for row in cursor:
                print(row)

            product_id = int(input("Enter product_id: "))
            quantity = int(input("Enter quantity: "))

            # 🔍 Check stock
            cursor.execute("SELECT stock FROM products WHERE product_id = %s", (product_id,))
            result = cursor.fetchone()

            if result is None:
                print("❌ Invalid product ID")
                continue

            stock = result[0]

            if quantity > stock:
                print("❌ Not enough stock available!")
                continue

            # 🧾 Insert into orders
            cursor.execute(
                "INSERT INTO orders (user_id, order_date) VALUES (%s, CURDATE())",
                (user_id,)
            )

            order_id = cursor.lastrowid

            # 🛒 Insert into order_items
            cursor.execute(
                "INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s, %s, %s)",
                (order_id, product_id, quantity)
            )

            # 📉 Reduce stock
            cursor.execute(
                "UPDATE products SET stock = stock - %s WHERE product_id = %s",
                (quantity, product_id)
            )

            conn.commit()
            print("✅ Order placed successfully! Order ID:", order_id)

        except Exception as e:
            print("❌ Error:", e)
            conn.rollback()

    # ✅ Exit
    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")