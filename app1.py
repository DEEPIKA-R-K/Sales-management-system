# %%
# -*- coding: utf-8 -*-
# filepath: untitled:Untitled-1

# ...existing code...
# %%
import mysql.connector

connection = mysql.connector.connect(
  host = "localhost",
  port = 3306,
  user = "root",
  password = "Deepi@2001",
)
print(connection)
mycursor = connection.cursor(buffered=True)


# %%
mycursor.execute('create DATABASE if not exists Deepika')

# %%

mycursor.execute("""Create table IF NOT EXISTS Deepika.branches(
    branch_id INT primary key AUTO_INCREMENT,
    branch_name VARCHAR(100),
    branch_admin_name VARCHAR(100) )""")

mycursor.execute("""CREATE TABLE if not exists Deepika.customer_sales (
    sale_id INT PRIMARY KEY AUTO_INCREMENT,
    branch_id INT,
    date DATE,
    name VARCHAR(100),
    mobile_number VARCHAR(15),
    product_name VARCHAR(30),
    gross_sales DECIMAL(12,2),
    received_amount DECIMAL(12,2) DEFAULT 0,
    pending_amount DECIMAL(12,2) 
        GENERATED ALWAYS AS (gross_sales - received_amount) STORED,
    status ENUM('Open','Close'),
    FOREIGN KEY (branch_id) REFERENCES branches(branch_id)
);""")

# %%

mycursor.execute("""CREATE TABLE if not exists Deepika.payment_splits (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    sale_id INT NOT NULL,
    payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    amount_paid DECIMAL(12,2) NOT NULL CHECK (amount_paid > 0),
    payment_method ENUM('Cash', 'UPI', 'Card', 'Net Banking') NOT NULL,
    transaction_ref VARCHAR(100), 
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (sale_id) REFERENCES customer_sales(sale_id)
                 ON DELETE CASCADE
);""")

# %%

# %%
import streamlit as st

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.branch_id = None

def login():
    st.markdown("""
<style>

/* Background with overlay */
.stApp {
    background: linear-gradient(rgba(0,0,0,0.65), rgba(0,0,0,0.65)),
                url("https://images.unsplash.com/photo-1522202176988-66273c2fd55f");
    background-size: cover;
    background-position: center;
}

/* Title */
h1 {
    color: white !important;
    font-size: 42px;
    font-weight: bold;
}

/* Labels */
label {
    color: white !important;
    font-size: 16px !important;
}

/* Input fields */
.stTextInput > div > div > input {
    background-color: rgba(255,255,255,0.9) !important;
    color: black !important;
    border-radius: 10px;
    padding: 10px;
}

/* Password field */
.stTextInput input[type="password"] {
    background-color: rgba(255,255,255,0.9) !important;
}

/* Button */
.stButton > button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    border: none;
}

/* Button hover */
.stButton > button:hover {
    background-color: #45a049;
}

/* Center card */
.block-container {
    padding-top: 5%;
    max-width: 400px;
}

</style>
""", unsafe_allow_html=True)
    
    
    st.title("🔐 Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
        

    if st.button("Login"):
        query = "SELECT user_id, role, branch_id, password FROM Deepika.users WHERE email=%s"
        mycursor.execute(query, (email,))
        user = mycursor.fetchone()

        if user and password == user[3]:  # simple check (you can hash later)
            st.session_state.logged_in = True
            st.session_state.role = user[1]
            st.session_state.branch_id = user[2]
            st.success("Login Successful ✅")
            st.rerun()
        else:
            st.error("Invalid Credentials ❌")
            
def logout():
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

if not st.session_state.logged_in:
    login()
    st.stop()

st.title("📊 Sales Management System")

# Sidebar Menu
role = st.session_state.role

if role == "Super Admin":
    menu = st.sidebar.selectbox("Menu", [
        "View Reports", "Add Branch", "Add Sale", "Add User", "Add Payment", "Dashboard","SQL Queries"
    ])
else:
    menu = st.sidebar.selectbox("Menu", [
        "View Reports", "Add Sale", "Add Payment","Dashboard", "SQL Queries"
    ])

# ------------------ ADD BRANCH ------------------
if menu == "Add Branch":
    st.header("➕ Add Branch")

    branch_name = st.text_input("Branch Name")
    admin_name = st.text_input("Branch Admin Name")

    if st.button("Add Branch"):
        query = "INSERT INTO Deepika.branches (branch_name, branch_admin_name) VALUES (%s, %s)"
        mycursor.execute(query, (branch_name, admin_name))
        connection.commit()
        st.success("Branch Added Successfully ✅")

# ------------------ ADD SALE ------------------
elif menu == "Add Sale":
    st.header("🧾 Add Customer Sale")

    if role == "Admin":
      branch_id = st.session_state.branch_id
      st.write(f"Branch ID: {branch_id}")
    else:
      branch_id = st.number_input("Branch ID", min_value=1)

    
    date = st.date_input("Date")
    name = st.text_input("Customer Name")
    mobile = st.text_input("Mobile Number")
    product = st.text_input("Product Name")
    gross = st.number_input("Gross Sales", min_value=0.0)
    received = st.number_input("Received Amount", min_value=0.0)
    status = st.selectbox("Status", ["Open", "Close"])

    if st.button("Add Sale"):
        query = """INSERT INTO Deepika.customer_sales 
                   (branch_id, date, name, mobile_number, product_name, gross_sales, received_amount, status)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"""
        mycursor.execute(query, (branch_id, date, name, mobile, product, gross, received, status))
        connection.commit()
        st.success("Sale Added ✅")

# ------------------ ADD USER ------------------
elif menu == "Add User":
    st.header("👤 Add User")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    branch_id = st.number_input("Branch ID", min_value=1)
    role = st.selectbox("Role", ["Admin", "Super Admin"])
    email = st.text_input("Email")

    if st.button("Create User"):
        query = """INSERT INTO Deepika.users 
                   (username, password, branch_id, role, email)
                   VALUES (%s,%s,%s,%s,%s)"""
        mycursor.execute(query, (username, password, branch_id, role, email))
        connection.commit()
        st.success("User Created ✅")
# ------------------ ADD PAYMENT ------------------
elif menu == "Add Payment":
    st.header("💳 Add Payment")

    # ✅ ADMIN → only their branch sales
    if st.session_state.role == "Admin":
        mycursor.execute("""
            SELECT sale_id, name 
            FROM Deepika.customer_sales 
            WHERE branch_id = %s
        """, (st.session_state.branch_id,))
        
    # ✅ SUPER ADMIN → all sales
    else:
        mycursor.execute("""
            SELECT sale_id, name 
            FROM Deepika.customer_sales
        """)

    sales = mycursor.fetchall()

    # Create dropdown with name + id
    sale_dict = {f"{row[0]} - {row[1]}": row[0] for row in sales}

    selected = st.selectbox("Select Sale", list(sale_dict.keys()))
    sale_id = sale_dict[selected]

    # Payment inputs
    amount = st.number_input("Amount Paid", min_value=1.0)
    method = st.selectbox("Payment Method", ["Cash", "UPI", "Card", "Net Banking"])
    ref = st.text_input("Transaction Reference (Optional)")

    if st.button("Add Payment"):
        query = """INSERT INTO Deepika.payment_splits 
                   (sale_id, amount_paid, payment_method, transaction_ref)
                   VALUES (%s,%s,%s,%s)"""
        mycursor.execute(query, (sale_id, amount, method, ref))
        connection.commit()

        st.success("Payment Added ✅")

if menu == "Dashboard":
    st.header("📊 Dashboard")

    if role == "Admin":
        mycursor.execute("""
            SELECT 
                SUM(gross_sales), 
                SUM(received_amount), 
                SUM(pending_amount)
            FROM Deepika.customer_sales
            WHERE branch_id=%s
        """, (st.session_state.branch_id,))
    else:
        mycursor.execute("""
            SELECT 
                SUM(gross_sales), 
                SUM(received_amount), 
                SUM(pending_amount)
            FROM Deepika.customer_sales
        """)

    data = mycursor.fetchone()

    st.metric("Total Sales", data[0] or 0)
    st.metric("Received Amount", data[1] or 0)
    st.metric("Pending Amount", data[2] or 0)

if menu == "View Reports":
    st.header("📈 Sales Report")

    role = st.session_state.role

    # ---------------- FILTERS ----------------
    col1, col2, col3 = st.columns(3)

    # Branch Filter
    if role == "Super Admin":
        mycursor.execute("SELECT branch_id, branch_name FROM Deepika.branches")
        branch_data = mycursor.fetchall()
        branch_dict = {row[1]: row[0] for row in branch_data}
        selected_branch_name = col1.selectbox("Branch", ["All"] + list(branch_dict.keys()))
    else:
        selected_branch = st.session_state.branch_id
        col1.write(f"Branch: {selected_branch}")
   
    # Date Filter
    import datetime

    start_date = col2.date_input(
          "Start Date",
        value=datetime.date(2024, 1, 1)
      )

    end_date = col3.date_input("End Date")
    # ---------------- MORE FILTERS ----------------
    col4, col5, col6 = st.columns(3)

    # Product Filter
    mycursor.execute("SELECT DISTINCT product_name FROM Deepika.customer_sales")
    products = [row[0] for row in mycursor.fetchall()]
    selected_product = col4.selectbox("Product", ["All"] + products)

    # Status Filter
    selected_status = col5.selectbox("Status", ["All", "Open", "Close"])

    # Payment Method Filter
    selected_payment = col6.selectbox("Payment Method", ["All", "Cash", "UPI", "Card", "Net Banking"])

    # ---------------- QUERY BUILD ----------------
    query = """
    SELECT cs.sale_id, cs.branch_id, cs.date, cs.name, cs.product_name,
           cs.gross_sales, cs.received_amount, cs.pending_amount, cs.status
    FROM Deepika.customer_sales cs
    WHERE 1=1
    """

    params = []

    # Role restriction
    if role == "Admin":
        query += " AND cs.branch_id = %s"
        params.append(st.session_state.branch_id)

    elif selected_branch_name != "All":
        query += " AND cs.branch_id = %s"
        params.append(branch_dict[selected_branch_name])

    # Date filter
    if start_date and end_date:
        query += " AND cs.date BETWEEN %s AND %s"
        params.extend([start_date, end_date])

    # Product filter
    if selected_product != "All":
        query += " AND cs.product_name = %s"
        params.append(selected_product)

    # Status filter
    if selected_status != "All":
        query += " AND cs.status = %s"
        params.append(selected_status)

    # Execute query
    mycursor.execute(query, tuple(params))
    sales_data = mycursor.fetchall()

    # ---------------- DISPLAY SALES ----------------
    st.subheader("📊 Sales Data")
    import pandas as pd

    columns = [
    "Sale ID", "Branch ID", "Date", "Customer Name",
    "Product", "Gross Sales", "Received", "Pending", "Status"
     ]

    df = pd.DataFrame(sales_data, columns=columns)

    st.dataframe(df)

    # ---------------- KPI METRICS ----------------
    total_sales = sum([row[5] or 0 for row in sales_data])
    received = sum([row[6] or 0 for row in sales_data])
    pending = sum([row[7] or 0 for row in sales_data])

    colA, colB, colC = st.columns(3)
    colA.metric("💰 Total Sales", total_sales)
    colB.metric("✅ Received", received)
    colC.metric("⏳ Pending", pending)

elif menu == "SQL Queries":
    st.header("🧠Sales Analysis with Predifined Questions")

    import pandas as pd

    question = st.selectbox("Select Question", [
        "All customer sales",
        "All branches",
        "All payment splits",
        "Open sales",
        "Sales in Mumbai branch",
        "Total gross sales",
        "Total received amount",
        "Total pending amount",
        "Sales count per branch",
        "Average gross sales",
        "Sales with branch name",
        "Sales with total payment",
        "Branch-wise total gross sales",
        "Sales with payment method",
        "Sales with branch admin",
        "Pending > 5000",
        "Top 3 highest sales",
        "Branch with highest sales",
        "Monthly sales summary",
        "Payment method-wise collection"
    ])

    # ---------------- QUERY MAPPING ----------------
    if question == "All customer sales":
        query = "SELECT * FROM Deepika.customer_sales"

    elif question == "All branches":
        query = "SELECT * FROM Deepika.branches"

    elif question == "All payment splits":
        query = "SELECT * FROM Deepika.payment_splits"

    elif question == "Open sales":
        query = "SELECT * FROM Deepika.customer_sales WHERE status='Open'"

    elif question == "Sales in Mumbai branch":
        query = """
        SELECT cs.*
        FROM Deepika.customer_sales cs
        JOIN Deepika.branches b ON cs.branch_id = b.branch_id
        WHERE b.branch_name = 'Mumbai'
        """

    elif question == "Total gross sales":
        query = "SELECT SUM(gross_sales) AS total_gross FROM Deepika.customer_sales"

    elif question == "Total received amount":
        query = "SELECT SUM(received_amount) AS total_received FROM Deepika.customer_sales"

    elif question == "Total pending amount":
        query = "SELECT SUM(pending_amount) AS total_pending FROM Deepika.customer_sales"

    elif question == "Sales count per branch":
        query = """
        SELECT branch_id, COUNT(*) AS total_sales
        FROM Deepika.customer_sales
        GROUP BY branch_id
        """

    elif question == "Average gross sales":
        query = "SELECT AVG(gross_sales) AS avg_sales FROM Deepika.customer_sales"

    elif question == "Sales with branch name":
        query = """
        SELECT cs.*, b.branch_name
        FROM Deepika.customer_sales cs
        JOIN Deepika.branches b ON cs.branch_id = b.branch_id
        """

    elif question == "Sales with total payment":
        query = """
        SELECT cs.sale_id, cs.name,
               SUM(ps.amount_paid) AS total_paid
        FROM Deepika.customer_sales cs
        LEFT JOIN Deepika.payment_splits ps 
        ON cs.sale_id = ps.sale_id
        GROUP BY cs.sale_id, cs.name
        """

    elif question == "Branch-wise total gross sales":
        query = """
        SELECT b.branch_name, SUM(cs.gross_sales) AS total_sales
        FROM Deepika.customer_sales cs
        JOIN Deepika.branches b ON cs.branch_id = b.branch_id
        GROUP BY b.branch_name
        """

    elif question == "Sales with payment method":
        query = """
        SELECT cs.sale_id, cs.name, ps.payment_method
        FROM Deepika.customer_sales cs
        JOIN Deepika.payment_splits ps 
        ON cs.sale_id = ps.sale_id
        """

    elif question == "Sales with branch admin":
        query = """
        SELECT cs.*, b.branch_admin_name
        FROM Deepika.customer_sales cs
        JOIN Deepika.branches b ON cs.branch_id = b.branch_id
        """

    elif question == "Pending > 5000":
        query = "SELECT * FROM Deepika.customer_sales WHERE pending_amount > 5000"

    elif question == "Top 3 highest sales":
        query = """
        SELECT * FROM Deepika.customer_sales
        ORDER BY gross_sales DESC
        LIMIT 3
        """

    elif question == "Branch with highest sales":
        query = """
        SELECT b.branch_name, SUM(cs.gross_sales) AS total_sales
        FROM Deepika.customer_sales cs
        JOIN Deepika.branches b ON cs.branch_id = b.branch_id
        GROUP BY b.branch_name
        ORDER BY total_sales DESC
        LIMIT 1
        """

    elif question == "Monthly sales summary":
        query = """
        SELECT YEAR(date) AS year, MONTH(date) AS month,
               SUM(gross_sales) AS total_sales
        FROM Deepika.customer_sales
        GROUP BY YEAR(date), MONTH(date)
        """

    elif question == "Payment method-wise collection":
        query = """
        SELECT payment_method, SUM(amount_paid) AS total
        FROM Deepika.payment_splits
        GROUP BY payment_method
        """

    # ---------------- EXECUTE ----------------
    if query:
        mycursor.execute(query)
        data = mycursor.fetchall()

        columns = [col[0] for col in mycursor.description]

        df = pd.DataFrame(data, columns=columns)

        st.dataframe(df)
# %%
mycursor.execute("USE Deepika")
mycursor.execute("""
DROP TRIGGER IF EXISTS after_payment_update;
CREATE TRIGGER after_payment_update
AFTER INSERT ON payment_splits
FOR EACH ROW
BEGIN
    DECLARE total_paid DECIMAL(12,2);

    SELECT SUM(amount_paid)
    INTO total_paid
    FROM payment_splits
    WHERE sale_id = NEW.sale_id
    group by sale_id;

    UPDATE customer_sales
    SET received_amount = total_paid
    WHERE sale_id = NEW.sale_id;
END;

""")

logout()
# %%
