import random
from datetime import datetime, timedelta
from faker import Faker
import pandas as pd
from sqlalchemy import create_engine, text

# Initialize Faker (using standard locale with custom SA localizations)
fake = Faker()
Faker.seed(42)  # Ensures reproducible data generation
random.seed(42)

# Database Connection Configuration
DB_USER = "postgres"
DB_PASSWORD = r"%1D*&7*@c@24XQ%Shr%hSJ171*Rg*8&Nl9tQ3l^"  # Exact raw password
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "retail_analytics_db"

# Pass credentials safely via connect_args to prevent URL-encoding corruption of '%' signs
connection_string = f"postgresql+psycopg2://@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(
    connection_string,
    connect_args={
        "user": DB_USER,
        "password": DB_PASSWORD
    }
)

print("🔌 Connected to PostgreSQL database successfully.")

def create_tables_and_etl():
    with engine.begin() as connection:
        print("🛠️ Creating enterprise database schema (6 relational tables)...")
        
        # 1. Drop existing tables in correct order of dependency
        connection.execute(text("DROP TABLE IF EXISTS audit_logs CASCADE;"))
        connection.execute(text("DROP TABLE IF EXISTS order_items CASCADE;"))
        connection.execute(text("DROP TABLE IF EXISTS orders CASCADE;"))
        connection.execute(text("DROP TABLE IF EXISTS products CASCADE;"))
        connection.execute(text("DROP TABLE IF EXISTS stores CASCADE;"))
        connection.execute(text("DROP TABLE IF EXISTS customers CASCADE;"))

        # 2. Create Schema DDL
        connection.execute(text("""
            CREATE TABLE customers (
                customer_id INT PRIMARY KEY,
                first_name VARCHAR(50),
                last_name VARCHAR(50),
                email VARCHAR(100),
                signup_date DATE,
                city VARCHAR(50),
                province VARCHAR(50)
            );

            CREATE TABLE stores (
                store_id INT PRIMARY KEY,
                store_name VARCHAR(100),
                city VARCHAR(50),
                province VARCHAR(50),
                manager_name VARCHAR(100)
            );

            CREATE TABLE products (
                product_id INT PRIMARY KEY,
                product_name VARCHAR(100),
                category VARCHAR(50),
                unit_price DECIMAL(10, 2)
            );

            CREATE TABLE orders (
                order_id INT PRIMARY KEY,
                customer_id INT REFERENCES customers(customer_id),
                store_id INT REFERENCES stores(store_id),
                order_date DATE,
                store_channel VARCHAR(50)
            );

            CREATE TABLE order_items (
                order_item_id INT PRIMARY KEY,
                order_id INT REFERENCES orders(order_id),
                product_id INT REFERENCES products(product_id),
                quantity INT,
                discount_amount DECIMAL(10, 2)
            );

            CREATE TABLE audit_logs (
                log_id SERIAL PRIMARY KEY,
                event_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                table_name VARCHAR(50),
                action_type VARCHAR(20),
                record_id INT,
                details TEXT
            );
        """))
        print("✅ Schema created successfully.")

    # 3. Generate Mock Data via Python & Pandas
    print("📊 Generating South African retail mock data...")

    # -- Customers (50 records) --
    sa_locations = [
        {"city": "Cape Town", "province": "Western Cape"},
        {"city": "Stellenbosch", "province": "Western Cape"},
        {"city": "Johannesburg", "province": "Gauteng"},
        {"city": "Pretoria", "province": "Gauteng"},
        {"city": "Durban", "province": "KwaZulu-Natal"},
        {"city": "Gqeberha", "province": "Eastern Cape"},
        {"city": "Bloemfontein", "province": "Free State"}
    ]
    
    customers_data = []
    # Use concrete datetime.date objects for robust date boundaries
    cust_start_date = datetime.now().date() - timedelta(days=730)  # 2 years ago
    cust_end_date = datetime.now().date() - timedelta(days=180)    # 6 months ago

    for i in range(1, 51):
        loc = random.choice(sa_locations)
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = f"{first_name.lower()}.{last_name.lower()}{random.randint(10,99)}@email.co.za"
        signup_date = fake.date_between(start_date=cust_start_date, end_date=cust_end_date)
        customers_data.append({
            "customer_id": 100 + i,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "signup_date": signup_date,
            "city": loc["city"],
            "province": loc["province"]
        })
    df_customers = pd.DataFrame(customers_data)

    # -- Stores (6 records) --
    stores_data = [
        {"store_id": 1, "store_name": "V&A Waterfront Flagship", "city": "Cape Town", "province": "Western Cape", "manager_name": "Sipho Dlamini"},
        {"store_id": 2, "store_name": "Sandton City Hub", "city": "Johannesburg", "province": "Gauteng", "manager_name": "Anika Van Der Merwe"},
        {"store_id": 3, "store_name": "Gateway Theatre of Shopping", "city": "Durban", "province": "KwaZulu-Natal", "manager_name": "Thabo Mokoena"},
        {"store_id": 4, "store_name": "Menlyn Park Store", "city": "Pretoria", "province": "Gauteng", "manager_name": "Fatima Patel"},
        {"store_id": 5, "store_name": "Stellenbosch Square", "city": "Stellenbosch", "province": "Western Cape", "manager_name": "Liam Smith"},
        {"store_id": 6, "store_name": "Online Digital Storefront", "city": "Cape Town", "province": "Western Cape", "manager_name": "System Automated"}
    ]
    df_stores = pd.DataFrame(stores_data)

    # -- Products (10 records) --
    products_data = [
        {"product_id": 201, "product_name": "Wireless Ergonomic Mouse", "category": "Electronics", "unit_price": 450.00},
        {"product_id": 202, "product_name": "4K Monitor 27-inch", "category": "Electronics", "unit_price": 4800.00},
        {"product_id": 203, "product_name": "Ergonomic Mesh Chair", "category": "Furniture", "unit_price": 2900.00},
        {"product_id": 204, "product_name": "Standing Desk Converter", "category": "Furniture", "unit_price": 3500.00},
        {"product_id": 205, "product_name": "USB-C Multi-Port Hub", "category": "Accessories", "unit_price": 650.00},
        {"product_id": 206, "product_name": "Mechanical Gaming Keyboard", "category": "Electronics", "unit_price": 1400.00},
        {"product_id": 207, "product_name": "Noise-Cancelling Headphones", "category": "Electronics", "unit_price": 2500.00},
        {"product_id": 208, "product_name": "Executive Leather Desk Mat", "category": "Accessories", "unit_price": 350.00},
        {"product_id": 209, "product_name": "Dual Monitor Arm Mount", "category": "Accessories", "unit_price": 1200.00},
        {"product_id": 210, "product_name": "LED Desk Lamp with Qi Charger", "category": "Furniture", "unit_price": 850.00}
    ]
    df_products = pd.DataFrame(products_data)

    # -- Orders (150 records) --
    orders_data = []
    order_items_data = []
    item_id_counter = 1

    order_start_date = datetime(2024, 1, 1).date()
    order_end_date = datetime(2026, 3, 1).date()

    for order_idx in range(1, 151):
        order_id = 1000 + order_idx
        customer_id = random.choice(df_customers["customer_id"].tolist())
        store = random.choice(stores_data)
        store_id = store["store_id"]
        store_channel = "Online" if store_id == 6 else "In-Store"
        order_date = fake.date_between(start_date=order_start_date, end_date=order_end_date)

        orders_data.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "store_id": store_id,
            "order_date": order_date,
            "store_channel": store_channel
        })

        # Generate 1 to 4 items per order
        num_items = random.randint(1, 4)
        chosen_products = random.sample(products_data, num_items)
        for prod in chosen_products:
            quantity = random.randint(1, 3)
            discount = round(random.choice([0.00, 50.00, 100.00, 150.00, 200.00]), 2) if random.random() < 0.25 else 0.00
            
            order_items_data.append({
                "order_item_id": item_id_counter,
                "order_id": order_id,
                "product_id": prod["product_id"],
                "quantity": quantity,
                "discount_amount": discount
            })
            item_id_counter += 1

    df_orders = pd.DataFrame(orders_data)
    df_order_items = pd.DataFrame(order_items_data)

    # -- Audit Logs --
    audit_logs_data = [
        {"table_name": "customers", "action_type": "BULK_INSERT", "record_id": 50, "details": "Imported 50 initial SA retail customers."},
        {"table_name": "stores", "action_type": "BULK_INSERT", "record_id": 6, "details": "Initialized 6 regional storefronts & online channel."},
        {"table_name": "products", "action_type": "BULK_INSERT", "record_id": 10, "details": "Loaded product catalog categories."},
        {"table_name": "orders", "action_type": "BULK_INSERT", "record_id": 150, "details": "Generated 150 historical transactions."},
        {"table_name": "order_items", "action_type": "BULK_INSERT", "record_id": len(df_order_items), "details": "Mapped all order line items with discounts."}
    ]
    df_audit_logs = pd.DataFrame(audit_logs_data)

    # 4. Load Data into PostgreSQL using Pandas to_sql
    print("📥 Loading data into PostgreSQL tables...")
    df_customers.to_sql("customers", engine, if_exists="append", index=False)
    df_stores.to_sql("stores", engine, if_exists="append", index=False)
    df_products.to_sql("products", engine, if_exists="append", index=False)
    df_orders.to_sql("orders", engine, if_exists="append", index=False)
    df_order_items.to_sql("order_items", engine, if_exists="append", index=False)
    df_audit_logs.to_sql("audit_logs", engine, if_exists="append", index=False)

    print("🚀 ETL Pipeline Executed Successfully! All 6 tables populated with rich analytics data.")

if __name__ == "__main__":
    create_tables_and_etl()