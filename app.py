
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import date, datetime

# -------------------------------
# 1. PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="OpsPilot",
    page_icon="🏢",
    layout="wide"
)

DB = "opspilot.db"


# -------------------------------
# 2. DATABASE CONNECTION
# -------------------------------

def get_connection():
    return sqlite3.connect(DB)


def execute(query, values=()):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    conn.close()


def read_data(query):
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def log_activity(message):
    execute(
        "INSERT INTO activity (message, created_at) VALUES (?, ?)",
        (message, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )


# -------------------------------
# 3. CREATE DATABASE TABLES
# -------------------------------

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            sku TEXT UNIQUE NOT NULL,
            category TEXT,
            quantity INTEGER NOT NULL,
            min_stock INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            transaction_type TEXT,
            quantity INTEGER,
            created_at TEXT
        );

        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            contact TEXT,
            email TEXT,
            status TEXT,
            notes TEXT
        );

        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT,
            contact TEXT
        );

        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER,
            attendance_date TEXT,
            check_in TEXT,
            check_out TEXT,
            UNIQUE(employee_id, attendance_date)
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier TEXT,
            item TEXT,
            quantity INTEGER,
            expected_date TEXT,
            status TEXT
        );

        CREATE TABLE IF NOT EXISTS activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT,
            created_at TEXT
        );
    """)

    conn.commit()
    conn.close()


initialize_database()



# -------------------------------
# 4. PREMIUM DARK THEME STYLING
# -------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #0B1120;
    color: #E5E7EB;
    font-family: 'Segoe UI', sans-serif;
}

/* Remove top header background */
[data-testid="stHeader"] {
    background: rgba(11, 17, 32, 0.95);
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111C32 0%, #0B1120 100%);
    border-right: 1px solid #26344D;
}

[data-testid="stSidebar"] h1 {
    color: #60A5FA;
    font-size: 30px;
    font-weight: 800;
}

[data-testid="stSidebar"] p {
    color: #94A3B8;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: #172338;
    border: 1px solid #26344D;
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 7px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #243B5C;
}

/* Headings */
h1 {
    color: #F8FAFC !important;
    font-size: 34px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #E2E8F0 !important;
    font-weight: 700 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #192943, #111C32);
    border: 1px solid #304565;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.18);
}

[data-testid="stMetricLabel"] {
    color: #A5B4FC !important;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 30px;
    font-weight: 800;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563EB, #3B82F6);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 9px 20px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #1D4ED8, #2563EB);
    border: none;
    color: white;
    transform: translateY(-1px);
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    background: #172338 !important;
    color: #FFFFFF !important;
    border: 1px solid #344761 !important;
    border-radius: 9px !important;
}

/* Select boxes */
.stSelectbox [data-baseweb="select"] > div {
    background: #172338;
    border-color: #344761;
    border-radius: 9px;
    color: white;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    border-bottom: 1px solid #334155;
}

.stTabs [data-baseweb="tab"] {
    background: #172338;
    border-radius: 8px 8px 0 0;
    color: #CBD5E1;
    padding: 10px 18px;
}

.stTabs [aria-selected="true"] {
    background: #1D4ED8 !important;
    color: white !important;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 12px;
    overflow: hidden;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #26344D;
}

/* Form containers */
[data-testid="stForm"] {
    background: #131F33;
    border: 1px solid #263B59;
    border-radius: 14px;
    padding: 22px;
}

/* Captions */
.stCaption {
    color: #94A3B8 !important;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-thumb {
    background: #334155;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# 5. SIDEBAR NAVIGATION
# -------------------------------

st.sidebar.title("🏢 OpsPilot")
st.sidebar.caption("Industry Operations Management")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Overview",
        "Inventory",
        "Customers",
        "Employees",
        "Supply Chain"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Real-Time Business Management System")
st.sidebar.success("Database Connected")



# -------------------------------
# 6. OVERVIEW DASHBOARD
# -------------------------------

if page == "Overview":

    st.title("🏢 OpsPilot Dashboard")
    st.caption("Real-Time Industry Operations Management")
    
    today = date.today().isoformat()

    # Load database information
    products = read_data("SELECT * FROM products")
    customers = read_data("SELECT * FROM customers")
    employees = read_data("SELECT * FROM employees")
    orders = read_data("SELECT * FROM orders")

    attendance = read_data(
        "SELECT * FROM attendance"
    )

    activities = read_data(
        "SELECT * FROM activity ORDER BY id DESC LIMIT 8"
    )

    # Calculate dashboard values
    total_products = len(products)
    total_customers = len(customers)
    total_employees = len(employees)

    total_stock = int(products["quantity"].sum()) if not products.empty else 0

    low_stock = products[
        products["quantity"] <= products["min_stock"]
    ] if not products.empty else products

    pending_orders = orders[
        orders["status"] != "Delivered"
    ] if not orders.empty else orders

    present_today = attendance[
        (attendance["attendance_date"] == today) &
        attendance["check_in"].notna()
    ] if not attendance.empty else attendance

    delayed_orders = orders[
        (orders["expected_date"] < today) &
        (orders["status"] != "Delivered")
    ] if not orders.empty else orders

    # Dashboard header
    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg,#172554,#1e3a8a);
            padding: 24px;
            border-radius: 14px;
            margin-bottom: 20px;
        ">
            <h2 style="color:white;margin:0;">
                Welcome to OpsPilot
            </h2>
            <p style="color:#bfdbfe;margin:8px 0 0 0;">
                Your business operations, organized in one place.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(f"Today's date: {today}")

    # KPI CARDS
    st.subheader("Business Performance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Products",
        total_products,
        help="Number of registered products"
    )

    c2.metric(
        "Total Stock Units",
        total_stock,
        help="Total available stock"
    )

    c3.metric(
        "Customers",
        total_customers
    )

    c4.metric(
        "Employees Present",
        len(present_today),
        help="Employees checked in today"
    )

    c5, c6, c7, c8 = st.columns(4)

    c5.metric("Total Employees", total_employees)
    c6.metric("Low Stock Items", len(low_stock))
    c7.metric("Pending Orders", len(pending_orders))
    c8.metric("Delayed Orders", len(delayed_orders))

    st.divider()

    # ALERTS
    st.subheader("🚨 Operational Alerts")

    if not low_stock.empty:
        st.warning(
            f"{len(low_stock)} product(s) have reached their minimum stock level."
        )

        st.dataframe(
            low_stock[
                ["name", "sku", "quantity", "min_stock"]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("Inventory is healthy. No low-stock alerts.")

    if not delayed_orders.empty:
        st.error(
            f"{len(delayed_orders)} order(s) are past their expected delivery date."
        )

        st.dataframe(
            delayed_orders[
                ["id", "supplier", "item", "expected_date", "status"]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("No delayed supply-chain orders.")

    st.divider()

    # CHARTS
    st.subheader("📊 Business Analytics")

    left, right = st.columns(2)

    with left:
        st.markdown("#### Inventory Stock Levels")

        if not products.empty:
            fig = px.bar(
                products,
                x="name",
                y="quantity",
                color="quantity",
                template="plotly_dark",
                title="Available Units",
                labels={
                    "name": "Product",
                    "quantity": "Stock Units"
                }
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("Add products to see inventory analytics.")

    with right:
        st.markdown("#### Supply Chain Status")

        if not orders.empty:
            status_data = (
                orders["status"]
                .value_counts()
                .reset_index()
            )

            status_data.columns = ["Status", "Count"]

            fig = px.pie(
                status_data,
                names="Status",
                values="Count",
                hole=0.5,
                template="plotly_dark",
                title="Order Distribution"
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("Create orders to see supply-chain analytics.")

    st.divider()

    # CUSTOMER ANALYTICS
    st.subheader("👥 Customer Overview")

    if not customers.empty:
        customer_status = (
            customers["status"]
            .value_counts()
            .reset_index()
        )

        customer_status.columns = ["Customer Status", "Count"]

        fig = px.bar(
            customer_status,
            x="Customer Status",
            y="Count",
            color="Customer Status",
            template="plotly_dark",
            title="Customer Status Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
    else:
        st.info("Add customers to view customer analytics.")

    st.divider()

    # RECENT ACTIVITY
    st.subheader("🕒 Recent Business Activity")

    if not activities.empty:
        st.dataframe(
            activities[
                ["message", "created_at"]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No recent business activities.")

    st.divider()

    st.caption(
        "OpsPilot | Industry Operations Management System | Version 2.0"
    )

# -------------------------------
# 7. INVENTORY MANAGEMENT
# -------------------------------

elif page == "Inventory":

    st.title("📦 Inventory Management")
    st.caption("Add products, manage stock and track transactions.")

    tab1, tab2, tab3 = st.tabs(
        ["Add Product", "Stock In / Out", "Product List & History"]
    )

    with tab1:
        st.subheader("Add New Product")

        with st.form("add_product_form"):
            name = st.text_input("Product Name")
            sku = st.text_input("SKU")
            category = st.text_input("Category")
            quantity = st.number_input("Initial Quantity", min_value=0, step=1)
            minimum = st.number_input("Minimum Stock Level", min_value=0, step=1)

            submitted = st.form_submit_button("Add Product")

            if submitted:
                if name.strip() and sku.strip():
                    try:
                        execute(
                            """INSERT INTO products
                            (name, sku, category, quantity, min_stock)
                            VALUES (?, ?, ?, ?, ?)""",
                            (name, sku, category, quantity, minimum)
                        )
                        log_activity(f"New product added: {name}")
                        st.success("Product added successfully!")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("This SKU already exists.")
                else:
                    st.warning("Please enter product name and SKU.")

    with tab2:
        st.subheader("Stock Movement")

        products = read_data("SELECT * FROM products")

        if not products.empty:
            product_options = {
                f"{row['name']} ({row['sku']})": row["id"]
                for _, row in products.iterrows()
            }

            with st.form("stock_form"):
                selected = st.selectbox(
                    "Select Product",
                    list(product_options.keys())
                )

                movement = st.selectbox(
                    "Transaction Type",
                    ["Stock In", "Stock Out"]
                )

                amount = st.number_input(
                    "Quantity",
                    min_value=1,
                    step=1
                )

                submitted = st.form_submit_button("Update Stock")

                if submitted:
                    product_id = product_options[selected]

                    current = read_data(
                        f"SELECT * FROM products WHERE id = {product_id}"
                    ).iloc[0]

                    if movement == "Stock Out" and amount > current["quantity"]:
                        st.error("Not enough stock available.")
                    else:
                        if movement == "Stock In":
                            new_quantity = int(current["quantity"] + amount)
                        else:
                            new_quantity = int(current["quantity"] - amount)

                        execute(
                            "UPDATE products SET quantity = ? WHERE id = ?",
                            (new_quantity, product_id)
                        )

                        execute(
                            """INSERT INTO transactions
                            (product_name, transaction_type, quantity, created_at)
                            VALUES (?, ?, ?, ?)""",
                            (
                                current["name"],
                                movement,
                                amount,
                                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            )
                        )

                        log_activity(
                            f"{movement}: {amount} units of {current['name']}"
                        )

                        st.success("Stock updated successfully!")
                        st.rerun()
        else:
            st.info("Add a product before updating stock.")

    with tab3:
        st.subheader("All Products")

        products = read_data("SELECT * FROM products")

        if not products.empty:
            st.dataframe(products, use_container_width=True, hide_index=True)
        else:
            st.info("No products available.")

        st.subheader("Transaction History")

        history = read_data(
            "SELECT * FROM transactions ORDER BY id DESC"
        )

        if not history.empty:
            st.dataframe(history, use_container_width=True, hide_index=True)
        else:
            st.info("No stock transactions recorded yet.")


# -------------------------------
# 8. CUSTOMER MANAGEMENT
# -------------------------------

elif page == "Customers":

    st.title("👥 Customer Management")
    st.caption("Manage customer information and follow-ups.")

    with st.form("customer_form"):
        name = st.text_input("Customer Name")
        contact = st.text_input("Contact Number")
        email = st.text_input("Email Address")
        status = st.selectbox(
            "Customer Status",
            ["Lead", "Interested", "Active", "Completed"]
        )
        notes = st.text_area("Interaction Notes")

        submitted = st.form_submit_button("Add Customer")

        if submitted:
            if name.strip():
                execute(
                    """INSERT INTO customers
                    (name, contact, email, status, notes)
                    VALUES (?, ?, ?, ?, ?)""",
                    (name, contact, email, status, notes)
                )
                log_activity(f"Customer added: {name}")
                st.success("Customer added successfully!")
                st.rerun()
            else:
                st.warning("Enter the customer name.")

    st.divider()
    st.subheader("Customer Records")

    customers = read_data("SELECT * FROM customers")

    if not customers.empty:
        search = st.text_input("Search Customer")

        if search:
            customers = customers[
                customers["name"].str.contains(
                    search, case=False, na=False
                )
            ]

        st.dataframe(customers, use_container_width=True, hide_index=True)
    else:
        st.info("No customer records available.")


# -------------------------------
# 9. EMPLOYEE MANAGEMENT
# -------------------------------

elif page == "Employees":

    st.title("🧑‍💼 Employee Management")
    st.caption("Register employees and manage daily attendance.")

    tab1, tab2, tab3 = st.tabs(
        ["Register Employee", "Attendance", "Employee Records"]
    )

    with tab1:
        with st.form("employee_form"):
            name = st.text_input("Employee Name")
            department = st.text_input("Department")
            contact = st.text_input("Contact Number")

            submitted = st.form_submit_button("Register Employee")

            if submitted:
                if name.strip():
                    execute(
                        """INSERT INTO employees
                        (name, department, contact)
                        VALUES (?, ?, ?)""",
                        (name, department, contact)
                    )
                    log_activity(f"Employee registered: {name}")
                    st.success("Employee registered!")
                    st.rerun()
                else:
                    st.warning("Enter employee name.")

    with tab2:
        employees = read_data("SELECT * FROM employees")

        if not employees.empty:
            employee_options = {
                f"{row['name']} - {row['department']} (ID {row['id']})":
                row["id"]
                for _, row in employees.iterrows()
            }

            selected = st.selectbox(
                "Select Employee",
                list(employee_options.keys())
            )

            employee_id = employee_options[selected]
            today = date.today().isoformat()

            attendance = read_data(
                f"""SELECT * FROM attendance
                WHERE employee_id = {employee_id}
                AND attendance_date = '{today}'"""
            )

            if attendance.empty:
                if st.button("🟢 Check In"):
                    execute(
                        """INSERT INTO attendance
                        (employee_id, attendance_date, check_in)
                        VALUES (?, ?, ?)""",
                        (
                            employee_id,
                            today,
                            datetime.now().strftime("%H:%M:%S")
                        )
                    )
                    log_activity(f"Employee checked in: {selected}")
                    st.success("Check-in recorded!")
                    st.rerun()

            elif pd.isna(attendance.iloc[0]["check_out"]):
                st.info(
                    "Check-in time: " + attendance.iloc[0]["check_in"]
                )

                if st.button("🔴 Check Out"):
                    execute(
                        """UPDATE attendance SET check_out = ?
                        WHERE employee_id = ? AND attendance_date = ?""",
                        (
                            datetime.now().strftime("%H:%M:%S"),
                            employee_id,
                            today
                        )
                    )
                    log_activity(f"Employee checked out: {selected}")
                    st.success("Check-out recorded!")
                    st.rerun()
            else:
                st.success("Attendance completed for today.")

        else:
            st.info("Register employees before taking attendance.")

    with tab3:
        employees = read_data("SELECT * FROM employees")
        attendance = read_data(
            "SELECT * FROM attendance ORDER BY id DESC"
        )

        st.subheader("Employee List")
        st.dataframe(employees, use_container_width=True, hide_index=True)

        st.subheader("Attendance History")
        st.dataframe(attendance, use_container_width=True, hide_index=True)


# -------------------------------
# 10. SUPPLY CHAIN MANAGEMENT
# -------------------------------

elif page == "Supply Chain":

    st.title("🚚 Supply Chain Management")
    st.caption("Track suppliers, orders and delivery progress.")

    st.subheader("Create New Order")

    with st.form("order_form"):
        supplier = st.text_input("Supplier Name")
        item = st.text_input("Product / Item")
        quantity = st.number_input("Order Quantity", min_value=1, step=1)
        expected_date = st.date_input("Expected Delivery Date")
        status = st.selectbox(
            "Order Status",
            ["Placed", "Processing", "Dispatched", "In Transit", "Delivered"]
        )

        submitted = st.form_submit_button("Create Order")

        if submitted:
            if supplier.strip() and item.strip():
                execute(
                    """INSERT INTO orders
                    (supplier, item, quantity, expected_date, status)
                    VALUES (?, ?, ?, ?, ?)""",
                    (
                        supplier,
                        item,
                        quantity,
                        expected_date.isoformat(),
                        status
                    )
                )
                log_activity(f"New order created: {item}")
                st.success("Order created successfully!")
                st.rerun()
            else:
                st.warning("Enter supplier name and item.")

    st.divider()
    st.subheader("Update Order Status")

    orders = read_data("SELECT * FROM orders")

    if not orders.empty:
        order_options = {
            f"Order #{row['id']} - {row['item']} ({row['supplier']})":
            row["id"]
            for _, row in orders.iterrows()
        }

        selected = st.selectbox(
            "Select Order",
            list(order_options.keys())
        )

        new_status = st.selectbox(
            "New Status",
            ["Placed", "Processing", "Dispatched", "In Transit", "Delivered"]
        )

        if st.button("Update Order"):
            order_id = order_options[selected]

            execute(
                "UPDATE orders SET status = ? WHERE id = ?",
                (new_status, order_id)
            )

            log_activity(f"Order #{order_id} status changed to {new_status}")
            st.success("Order status updated!")
            st.rerun()

        st.subheader("All Orders")
        st.dataframe(orders, use_container_width=True, hide_index=True)

    else:
        st.info("No orders available yet.")


# -------------------------------
# 11. FOOTER
# -------------------------------

st.sidebar.divider()
st.sidebar.caption("OpsPilot | Version 1.0")
st.sidebar.caption("Industry Operations Management")
