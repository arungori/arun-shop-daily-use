# 🏪 Arun Daily Need Products - Inventory & Sales Management System

A complete Streamlit-based inventory and sales management system for your daily needs shop!

## ✨ Features

### 🏠 Dashboard
- Real-time statistics: Total Products, Total Quantity, Sold Out Items, Total Sales Amount
- Overview of purchase value and remaining stock value
- Beautiful metric cards with custom styling

### 📦 Inventory Management
- Add new products with:
  - Product ID & Name
  - Category (Groceries, Snacks, Beverages, Household, Stationery, Other)
  - Quantity
  - Purchase Price & Selling Price
  - Purchase Date
- Delete products from inventory
- View complete inventory in a table

### 💰 Sales Management
- Record sales with stock validation
- Automatically updates inventory quantities
- View sales history
- Track sale date and total amount

### 📊 Reports & Downloads
- Download Inventory Report as Excel file
- Download Sales Report as Excel file
- Download Combined Report (Inventory + Sales) as Excel
- All reports auto-date stamped

## 🛠️ Technologies Used

- **Python** - Programming language
- **Streamlit** - Web framework for data applications
- **Pandas** - Data manipulation and analysis
- **JSON** - Data storage
- **XlsxWriter** - Excel file generation

## 📦 Installation

1. Make sure you have Python installed on your system
2. Navigate to the project folder
3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Running the Application

```bash
streamlit run arun_daily_need.py
```

Or on Windows:
```bash
py -m streamlit run arun_daily_need.py
```

## 📁 Project Files

```
appwars_stemleds/
├── arun_daily_need.py   # Main Arun Shop application
├── app.py               # Original Appwars Management System (for reference)
├── requirements.txt     # Dependencies
├── inventory_data.json  # Inventory & Sales data (auto-generated)
├── employees.json       # Employee data (from Appwars)
├── README.md            # Appwars README
└── README_ArunShop.md   # This file
```

## 🎨 Design Highlights

- Green theme for shop vibe 🌿
- Clean and modern UI
- Metric cards with shadows
- Hover effects on buttons
- Emojis and icons for better UX
- Wide layout for better readability

---
Made with ❤️ for Arun Daily Need Products
