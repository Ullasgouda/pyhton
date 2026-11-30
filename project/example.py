SALESDATA = [
    ('Txn_001', '2025-11-01', 'CUST_001', 'Projector', 5, 40625),
    ('Txn_002', '2025-11-01', 'CUST_002', 'Smartphone', 1, 20345.45),
    ('Txn_003', '2025-11-02', 'CUST_001', 'Projector', 3, 24375),
    ('Txn_004', '2025-11-02', 'CUST_003', 'Laptop', 2, 92350),
    ('Txn_005', '2025-11-03', 'CUST_004', 'Projector', 2, 16250),
    ('Txn_006', '2025-11-03', 'CUST_002', 'Laptop', 1, 46175.00),
    ('Txn_007', '2025-11-04', 'CUST_005', 'Smartphone', 2, 40690.90),
    ('Txn_008', '2025-11-04', 'CUST_006', 'Laptop', 1, 46175.00),
    ('Txn_009', '2025-11-04', 'CUST_001', 'Laptop', 2, 92350),
    ('Txn_010', '2025-11-05', 'CUST_007', 'Projector', 1, 8125),
]

while True:
    print("""
    1. Show the dataset (tuple)
    2. Display the total number of sales data
    3. Search for a specific sales data
    4. Calculate the total sales & quantity per product
    5. Display the daily sales time series data
    6. Top n-products by revenue
    7. Daily sales per product
    8. Identify the duplicate transaction
    9. 3-day moving average of daily sales
    10. Convert a specific row to list, mutate and convert it back again
    11. Exit
    """)

    choice = int(input("Enter your choice: "))

    # 1️ Show dataset
    if choice == 1:
        for row in SALESDATA:
            print(row)

    # 2️ Total number of sales data
    elif choice == 2:
        print(f"Total number of sales records: {len(SALESDATA)}")

    # 3️ Search for a specific transaction ID

    elif choice == 3:
        txn = input("Enter Transaction ID (e.g., Txn_003): ")
        found = False
        for record in SALESDATA:
            if record[0] == txn:
                print(record)
                found = True
        if not found:
            print("Transaction not found!")

    # 4️ Total sales and quantity per product
    elif choice == 4:
        product_summary = {}
        for _, _, _, product, qty, sales in SALESDATA:
            if product in product_summary:
                product_summary[product]['qty'] += qty
                product_summary[product]['sales'] += sales
            else:
                product_summary[product] = {'qty': qty, 'sales': sales}
        print("Product Summary:")
        for p, v in product_summary.items():
            print(f"{p}: Quantity={v['qty']}, Total Sales={v['sales']:.2f}")

    # 5️ Daily sales (time series)
    elif choice == 5:
        daily_sales = {}
        for _, date, _, _, _, sales in SALESDATA:
            daily_sales[date] = daily_sales.get(date, 0) + sales
        print("Daily Sales Report:")
        for date, total in sorted(daily_sales.items()):
            print(f"{date} : {total:.2f}")

    # 6 Top n-products by revenue
    elif choice == 6:
        n = int(input("Enter number of top products: "))
        product_sales = {}
        for _, _, _, product, _, sales in SALESDATA:
            product_sales[product] = product_sales.get(product, 0) + sales
        sorted_products = sorted(
            product_sales.items(), key=lambda x: x[1], reverse=True)
        print(f"Top {n} Products by Revenue:")
        for product, total in sorted_products[:n]:
            print(f"{product} : {total:.2f}")

    # 7️ Daily sales per product
    elif choice == 7:
        daily_product = {}
        for _, date, _, product, _, sales in SALESDATA:
            if date not in daily_product:
                daily_product[date] = {}
            daily_product[date][product] = daily_product[date].get(
                product, 0) + sales
        print("Daily Sales per Product:")
        for date, products in sorted(daily_product.items()):
            print(f"{date}: {products}")

    # 8️ Identify duplicate transactions
    elif choice == 8:
        txn_ids = [t[0] for t in SALESDATA]
        duplicates = [t for t in txn_ids if txn_ids.count(t) > 1]
        if duplicates:
            print("Duplicate Transactions Found:", set(duplicates))
        else:
            print("No duplicate transactions found.")

    # 9️ 3-day moving average of daily sales
    elif choice == 9:
        from collections import deque
        daily_saleSALESDATA = [
            ('Txn_001', '2025-11-01', 'CUST_001', 'Projector', 5, 40625),
            ('Txn_002', '2025-11-01', 'CUST_002', 'Smartphone', 1, 20345.45),
            ('Txn_003', '2025-11-02', 'CUST_001', 'Projector', 3, 24375),
            ('Txn_004', '2025-11-02', 'CUST_003', 'Laptop', 2, 92350),
            ('Txn_005', '2025-11-03', 'CUST_004', 'Projector', 2, 16250),
            ('Txn_006', '2025-11-03', 'CUST_002', 'Laptop', 1, 46175.00),
            ('Txn_007', '2025-11-04', 'CUST_005', 'Smartphone', 2, 40690.90),
            ('Txn_008', '2025-11-04', 'CUST_006', 'Laptop', 1, 46175.00),
            ('Txn_009', '2025-11-04', 'CUST_001', 'Laptop', 2, 92350),
            ('Txn_010', '2025-11-05', 'CUST_007', 'Projector', 1, 8125),
        ]

while True:
    print("""
    1. Show the dataset (tuple)
    2. Display the total number of sales data
    3. Search for a specific sales data
    4. Calculate the total sales & quantity per product
    5. Display the daily sales time series data
    6. Top n-products by revenue
    7. Daily sales per product
    8. Identify the duplicate transaction
    9. 3-day moving average of daily sales
    10. Convert a specific row to list, mutate and convert it back again
    11. Exit
    """)

    choice = int(input("Enter your choice: "))

    # 1️ Show dataset
    if choice == 1:
        for row in SALESDATA:
            print(row)

    # 2️ Total number of sales data
    elif choice == 2:
        print(f"Total number of sales records: {len(SALESDATA)}")

    # 3️ Search for a specific transaction ID

    elif choice == 3:
        txn = input("Enter Transaction ID (e.g., Txn_003): ")
        found = False
        for record in SALESDATA:
            if record[0] == txn:
                print(record)
                found = True
        if not found:
            print("Transaction not found!")

    # 4️ Total sales and quantity per product
    elif choice == 4:
        product_summary = {}
        for _, _, _, product, qty, sales in SALESDATA:
            if product in product_summary:
                product_summary[product]['qty'] += qty
                product_summary[product]['sales'] += sales
            else:
                product_summary[product] = {'qty': qty, 'sales': sales}
        print("Product Summary:")
        for p, v in product_summary.items():
            print(f"{p}: Quantity={v['qty']}, Total Sales={v['sales']:.2f}")

    # 5️ Daily sales (time series)
    elif choice == 5:
        daily_sales = {}
        for _, date, _, _, _, sales in SALESDATA:
            daily_sales[date] = daily_sales.get(date, 0) + sales
        print("Daily Sales Report:")
        for date, total in sorted(daily_sales.items()):
            print(f"{date} : {total:.2f}")

    # 6 Top n-products by revenue
    elif choice == 6:
        n = int(input("Enter number of top products: "))
        product_sales = {}
        for _, _, _, product, _, sales in SALESDATA:
            product_sales[product] = product_sales.get(product, 0) + sales
        sorted_products = sorted(
            product_sales.items(), key=lambda x: x[1], reverse=True)
        print(f"Top {n} Products by Revenue:")
        for product, total in sorted_products[:n]:
            print(f"{product} : {total:.2f}")

    # 7️ Daily sales per product
    elif choice == 7:
        daily_product = {}
        for _, date, _, product, _, sales in SALESDATA:
            if date not in daily_product:
                daily_product[date] = {}
            daily_product[date][product] = daily_product[date].get(
                product, 0) + sales
        print("Daily Sales per Product:")
        for date, products in sorted(daily_product.items()):
            print(f"{date}: {products}")

    # 8️ Identify duplicate transactions
    elif choice == 8:
        txn_ids = [t[0] for t in SALESDATA]
        duplicates = [t for t in txn_ids if txn_ids.count(t) > 1]
        if duplicates:
            print("Duplicate Transactions Found:", set(duplicates))
        else:
            print("No duplicate transactions found.")

    # 9️ 3-day moving average of daily sales
    elif choice == 9:
        from collections import deque
        daily_sale
