# 📊 Sales Management System (Multi-Branch)

## 🚀 Project Overview

This project is a **Sales Management System** built using **Python, Streamlit, and MySQL**.
It supports **multi-branch operations**, **role-based access control**, and **payment tracking**.

---

## 🎯 Key Features

### 🔐 Authentication & Security

* Login system using database validation
* Role-Based Access Control (RBAC)
* Session management using Streamlit
* Super Admin & Admin roles supported

---

### 👤 User Roles

#### 👑 Super Admin

* Access all branches
* View complete sales & payment data
* Add branches and users
* View analytics and reports

#### 👤 Admin

* Access only assigned branch
* Add sales for their branch
* Add payment splits
* View branch-specific reports

---

### 💰 Sales & Payment Management

* Add customer sales records
* Handle multiple payments per sale
* Automatic pending amount calculation
* Payment tracking using split payments

---

### ⚙️ Automation (Triggers)

* Auto-update `received_amount` after payment
* Auto-calculate `pending_amount`
* Ensures real-time financial accuracy

---

### 📊 Dashboard & Reports

* KPI Metrics:

  * Total Sales
  * Received Amount
  * Pending Amount
* Branch-wise filtering
* Product & Status filtering
* Date-wise reports
* Payment method analysis

---

### 🧠 Predefined SQL Queries

* Retrieve all sales, branches, and payments
* Branch-wise and monthly reports
* Top sales and pending analysis
* Payment method-wise collection
* Advanced JOIN and GROUP BY queries

---

## 🗂️ Database Schema

### Tables Used:

* `branches`
* `customer_sales`
* `payment_splits`
* `users`

---

## 🛠️ Technologies Used

* Python 🐍
* Streamlit 🎨
* MySQL 🗄️
* SQL (JOIN, GROUP BY, Aggregations)

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash
pip install streamlit mysql-connector-python pandas
```

### 2️⃣ Run the App

```bash
streamlit run app1.py
```

### 3️⃣ Open in Browser

```
http://localhost:8501
```

---

## ⚠️ Important Notes

* MySQL must be running locally
* Database connection configured in `app1.py`
* Triggers should be created in MySQL (not inside Streamlit)

---

## 📌 Project Highlights

* Multi-branch scalable system
* Secure role-based access
* Real-time financial tracking
* Interactive dashboard using Streamlit
* Clean and structured database design

---

## 🎓 Conclusion

This project demonstrates:

* Full-stack development using Python & SQL
* Database design and normalization
* Business logic automation using triggers
* Data visualization and reporting

---

## 👩‍💻 Author

**Deepika R K**

---

## ⭐ Future Enhancements

* Password hashing (security upgrade)
* Cloud database integration
* Deployment on Streamlit Cloud
* Advanced charts and analytics

---

