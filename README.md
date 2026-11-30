
# ProcureIQ
### Supplier Risk, Procurement & Inventory Optimization

ProcureIQ is a web-based application designed to simplify supplier management, procurement operations, and inventory tracking. It provides a centralized platform to manage suppliers, monitor material stock, track purchase orders, record goods receipts, and analyze supplier performance.

Developed as a **DEVL Mini Project** using Python Flask, SQLite, HTML, and CSS.

---

## Project Overview

Procurement and inventory management are essential activities in manufacturing and supply-chain operations. Organizations need to maintain reliable supplier information, ensure material availability, track purchase orders, and monitor delivery and quality performance.

ProcureIQ addresses these requirements through a centralized application that improves operational visibility and helps identify inventory shortages, delayed deliveries, and supplier performance issues.

## Key Features

### 1. Dashboard
- Overview of suppliers, purchase orders, and materials.
- Total inventory value.
- Low-stock material alerts.
- Delayed purchase-order alerts.

### 2. Supplier Management
- Add and maintain supplier information.
- Store supplier contact details.
- Manage supplier email, phone number, and address.

### 3. Materials & Inventory Management
- Maintain material codes and descriptions.
- Track available stock and unit costs.
- Configure reorder levels.
- Identify low-stock materials.

### 4. Purchase Order Management
- Create purchase orders.
- Select suppliers and materials.
- Track order quantities and dates.
- Monitor purchase-order status.

### 5. Goods Receipt & Quality Inspection
- Record received material quantities.
- Track accepted and rejected quantities.
- Maintain inspection notes.
- Automatically update inventory using accepted quantities.

### 6. Production Demand Planning
- Record upcoming material requirements.
- Track required quantities and dates.
- Monitor potential material shortages.

### 7. Supplier Risk & Analytics
- Calculate supplier delivery indicators.
- Analyze material rejection rates.
- Generate supplier performance scores.
- Review projected inventory and shortage risks.

### 8. Reports & Data Export
- Export supplier records to CSV.
- Export inventory information to CSV.
- Export purchase-order records to CSV.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Frontend structure |
| CSS | User interface styling |
| Jinja2 | Dynamic HTML templates |
| CSV | Data export |

---

## Project Structure

```text
ProcureIQ/
│
├── app.py
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── home.html
    ├── suppliers.html
    ├── materials.html
    ├── orders.html
    ├── receipts.html
    ├── demand.html
    └── analytics.html
```

---

## Installation & Setup

### Prerequisites

- Python 3.10 or above
- Visual Studio Code
- Git
- pip package manager

### Step 1: Clone the Repository

```bash
git clone https://github.com/<your-github-username>/ProcureIQ-DEVL-Project.git
```

### Step 2: Open the Project Folder

```bash
cd ProcureIQ-DEVL-Project
```

Open this folder in Visual Studio Code.

### Step 3: Create a Virtual Environment

**Windows:**

```bash
py -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open in Browser

Visit:

http://127.0.0.1:5000

The ProcureIQ application will now be available locally.

---

## Database Information

ProcureIQ uses SQLite for storing application data.

The database is automatically initialized when the application is started directly using `python app.py`.

The database maintains information about:

- Suppliers
- Materials
- Purchase Orders
- Goods Receipts
- Production Demand

Sample demonstration records are inserted when the database is first initialized and contains no supplier records.

---

## CSV Export Endpoints

The application supports exporting data through the following endpoints:

| Export | Endpoint |
|---|---|
| Suppliers | `/export/suppliers` |
| Inventory | `/export/inventory` |
| Purchase Orders | `/export/orders` |

---

## Future Enhancements

- User authentication and role-based access.
- Advanced supplier risk prediction.
- Automated email notifications.
- Supplier document management.
- Cloud-based persistent database.
- Advanced inventory forecasting.
- Detailed audit logs and reporting.

---

## Author

**Saumya Koche**

**Enrollment Number:** ADT24SOCB1061

**Project:** DEVL Mini Project

---

## License

This project is developed for academic and educational purposes.

## Application Link : https://supplier-risk-inventory-application.onrender.com/
