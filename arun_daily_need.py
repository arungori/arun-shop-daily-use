import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
from io import BytesIO

DATA_FILE = "inventory_data.json"

# --- Data Management ---
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"products": [], "sales": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# --- Excel Download Function ---
def to_excel(df):
    output = BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')
    return output.getvalue()

def main():
    st.set_page_config(page_title="Arun Daily Need Products", page_icon="🏪", layout="wide")
    
    # Custom CSS
    st.markdown("""
        <style>
        .main {
            background-color: #f5f5f5;
        }
        .stButton>button {
            background-color: #2ECC71;
            color: white;
            border-radius: 8px;
            font-weight: bold;
        }
        .stButton>button:hover {
            background-color: #27AE60;
        }
        .metric-card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.title("🏪 Arun Daily Need Products")
    st.markdown("### Your Complete Inventory & Sales Management System")

    data = load_data()
    products = data["products"]
    sales = data["sales"]

    # Sidebar menu
    menu = ["🏠 Dashboard", "📦 Inventory Management", "💰 Sales Management", "📊 Reports"]
    choice = st.sidebar.selectbox("📋 Menu", menu)

    if choice == "🏠 Dashboard":
        st.header("Welcome to Arun Daily Need Products!")
        
        # Calculate metrics
        total_products = len(products)
        total_quantity = sum([p["quantity"] for p in products]) if products else 0
        sold_out = len([p for p in products if p["quantity"] == 0])
        total_purchase_amount = sum([p["purchase_price"] * p["quantity"] for p in products]) if products else 0
        total_sales_amount = sum([s["total_amount"] for s in sales]) if sales else 0
        remaining_stock_value = sum([p["purchase_price"] * p["quantity"] for p in products]) if products else 0

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Total Products", total_products)
            st.markdown('</div>', unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Total Quantity", total_quantity)
            st.markdown('</div>', unsafe_allow_html=True)
        with col3:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Sold Out Items", sold_out)
            st.markdown('</div>', unsafe_allow_html=True)
        with col4:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Total Sales Amount", f"₹{total_sales_amount:,.2f}")
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("---")
        st.subheader("Quick Overview")
        col5, col6 = st.columns(2)
        with col5:
            st.write("📈 Total Purchase Value: ₹{:,.2f}".format(total_purchase_amount))
        with col6:
            st.write("💰 Remaining Stock Value: ₹{:,.2f}".format(remaining_stock_value))

        st.markdown("---")
        st.subheader("📊 Visualizations")
        
        # Charts Section
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            if products:
                st.subheader("Product Quantities")
                df_quant = pd.DataFrame(products)[["product_name", "quantity"]]
                st.bar_chart(df_quant.set_index("product_name"))
            else:
                st.info("Add products to see chart")
        
        with col_chart2:
            if products:
                st.subheader("Product Categories")
                df_cat = pd.DataFrame(products).groupby("category").size().reset_index(name="count")
                st.bar_chart(df_cat.set_index("category"))
            else:
                st.info("Add products to see chart")
        
        st.markdown("---")
        
        if sales:
            st.subheader("💰 Sales Trend")
            df_sales = pd.DataFrame(sales)
            df_sales["sale_date"] = pd.to_datetime(df_sales["sale_date"])
            df_sales_grouped = df_sales.groupby("sale_date")["total_amount"].sum().reset_index()
            df_sales_grouped = df_sales_grouped.sort_values("sale_date")
            st.line_chart(df_sales_grouped.set_index("sale_date"))


    elif choice == "📦 Inventory Management":
        st.header("Inventory Management")
        
        tab1, tab2 = st.tabs(["➕ Add Product", "🗑️ Manage Products"])

        with tab1:
            st.subheader("Add New Product")
            col1, col2 = st.columns(2)
            with col1:
                product_id = st.text_input("Product ID", placeholder="e.g., P001")
                product_name = st.text_input("Product Name", placeholder="e.g., Rice")
                category = st.selectbox("Category", ["Groceries", "Snacks", "Beverages", "Household", "Stationery", "Other"])
            with col2:
                quantity = st.number_input("Quantity", min_value=0, step=1)
                purchase_price = st.number_input("Purchase Price (₹)", min_value=0.0, step=0.5)
                selling_price = st.number_input("Selling Price (₹)", min_value=0.0, step=0.5)
                purchase_date = st.date_input("Purchase Date", datetime.now())

            if st.button("Add Product"):
                if product_id and product_name:
                    new_product = {
                        "product_id": product_id,
                        "product_name": product_name,
                        "category": category,
                        "quantity": quantity,
                        "purchase_price": purchase_price,
                        "selling_price": selling_price,
                        "purchase_date": str(purchase_date),
                        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    data["products"].append(new_product)
                    save_data(data)
                    st.success(f"✅ Product '{product_name}' added successfully!")
                    st.balloons()
                else:
                    st.error("❌ Please enter Product ID and Name!")

        with tab2:
            st.subheader("Manage Products")
            if products:
                df_products = pd.DataFrame(products)
                st.dataframe(df_products, use_container_width=True, hide_index=True)
                
                st.markdown("---")
                st.subheader("Delete Product")
                product_to_delete = st.selectbox("Select Product to Delete", 
                                               ["Select..."] + [f"{p['product_id']} - {p['product_name']}" for p in products])
                if product_to_delete != "Select..." and st.button("🗑️ Delete Product"):
                    prod_id = product_to_delete.split(" - ")[0]
                    data["products"] = [p for p in products if p["product_id"] != prod_id]
                    save_data(data)
                    st.success("✅ Product deleted successfully!")
                    st.rerun()
            else:
                st.info("ℹ️ No products in inventory.")

    elif choice == "💰 Sales Management":
        st.header("Sales Management")
        
        tab1, tab2 = st.tabs(["➕ Record Sale", "👁️ View Sales"])

        with tab1:
            st.subheader("Record a Sale")
            if products:
                product_options = [f"{p['product_id']} - {p['product_name']} (₹{p['selling_price']} - Qty: {p['quantity']})" 
                               for p in products if p["quantity"] > 0]
                if product_options:
                    selected_product = st.selectbox("Select Product", product_options)
                    sale_quantity = st.number_input("Sale Quantity", min_value=1, step=1)
                    sale_date = st.date_input("Sale Date", datetime.now())
                    
                    if st.button("Record Sale"):
                        prod_id = selected_product.split(" - ")[0]
                        product = next(p for p in products if p["product_id"] == prod_id)
                        
                        if sale_quantity > product["quantity"]:
                            st.error("❌ Insufficient stock!")
                        else:
                            # Update product quantity
                            product["quantity"] -= sale_quantity
                            
                            # Record sale
                            sale = {
                                "sale_id": f"S{len(sales)+1:03d}",
                                "product_id": product["product_id"],
                                "product_name": product["product_name"],
                                "quantity": sale_quantity,
                                "unit_price": product["selling_price"],
                                "total_amount": sale_quantity * product["selling_price"],
                                "sale_date": str(sale_date),
                                "recorded_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            }
                            data["sales"].append(sale)
                            save_data(data)
                            st.success(f"✅ Sale recorded successfully! Total: ₹{sale['total_amount']:,.2f}")
                            st.balloons()
                else:
                    st.info("ℹ️ All products are out of stock!")
            else:
                st.info("ℹ️ Add products first to record sales!")

        with tab2:
            st.subheader("Sales History")
            if sales:
                df_sales = pd.DataFrame(sales)
                st.dataframe(df_sales, use_container_width=True, hide_index=True)
            else:
                st.info("ℹ️ No sales recorded yet.")

    elif choice == "📊 Reports":
        st.header("Reports & Downloads")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Inventory Report")
            if products:
                df_products = pd.DataFrame(products)
                st.dataframe(df_products, use_container_width=True, hide_index=True)
                
                if st.button("📥 Download Inventory Excel"):
                    excel_data = to_excel(df_products)
                    st.download_button(
                        label="Download Inventory Report",
                        data=excel_data,
                        file_name=f"inventory_report_{datetime.now().strftime('%Y%m%d')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
            else:
                st.info("ℹ️ No inventory data available.")
        
        with col2:
            st.subheader("Sales Report")
            if sales:
                df_sales = pd.DataFrame(sales)
                st.dataframe(df_sales, use_container_width=True, hide_index=True)
                
                if st.button("📥 Download Sales Excel"):
                    excel_data = to_excel(df_sales)
                    st.download_button(
                        label="Download Sales Report",
                        data=excel_data,
                        file_name=f"sales_report_{datetime.now().strftime('%Y%m%d')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
            else:
                st.info("ℹ️ No sales data available.")
        
        st.markdown("---")
        st.subheader("📊 Chart Analysis")
        
        # Additional Charts
        col_chart3, col_chart4 = st.columns(2)
        
        with col_chart3:
            if products:
                st.subheader("💲 Stock Value by Product")
                df_value = pd.DataFrame(products)
                df_value["stock_value"] = df_value["purchase_price"] * df_value["quantity"]
                df_value = df_value[["product_name", "stock_value"]]
                st.bar_chart(df_value.set_index("product_name"))
        
        with col_chart4:
            if sales:
                st.subheader("🏆 Top Selling Products")
                df_sales_top = pd.DataFrame(sales)
                df_sales_top = df_sales_top.groupby("product_name")["total_amount"].sum().sort_values(ascending=False).reset_index()
                st.bar_chart(df_sales_top.set_index("product_name"))
        
        st.markdown("---")
        st.subheader("Combined Report")
        if products or sales:
            combined_data = []
            for p in products:
                combined_data.append({
                    "Type": "Inventory",
                    "Product ID": p["product_id"],
                    "Product Name": p["product_name"],
                    "Category": p["category"],
                    "Quantity": p["quantity"],
                    "Purchase Price": p["purchase_price"],
                    "Selling Price": p["selling_price"],
                    "Purchase Date": p["purchase_date"],
                    "Sale Date": "",
                    "Total Amount": p["purchase_price"] * p["quantity"]
                })
            for s in sales:
                combined_data.append({
                    "Type": "Sale",
                    "Product ID": s["product_id"],
                    "Product Name": s["product_name"],
                    "Category": "",
                    "Quantity": s["quantity"],
                    "Purchase Price": "",
                    "Selling Price": s["unit_price"],
                    "Purchase Date": "",
                    "Sale Date": s["sale_date"],
                    "Total Amount": s["total_amount"]
                })
            
            df_combined = pd.DataFrame(combined_data)
            
            if st.button("📥 Download Combined Excel Report"):
                excel_data = to_excel(df_combined)
                st.download_button(
                    label="Download Complete Report",
                    data=excel_data,
                    file_name=f"arun_daily_need_report_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )


if __name__ == "__main__":
    main()
