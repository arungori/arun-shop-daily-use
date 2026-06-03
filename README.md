# 🚀 Appwars Management System

A modern, creative employee management system built with Python and Streamlit!

## ✨ Features

### 🏠 Home Dashboard
- Beautiful welcome interface
- Real-time metrics: Total Employees, Active Projects, Today's Date
- Clean and modern design

### 👥 Employee Management
#### ➕ Add Employee
- **Employee Information Fields**:
  - Employee ID
  - Employee Name
  - Email
  - Phone Number
  - Department (Engineering, Design, Marketing, Sales, HR, Finance)
  - Designation
  - Salary
  - Join Date

- Creative additions:
  - Two-column layout for better user experience
  - Placeholder text for guidance
  - Success messages with balloons! 🎈
  - Error handling for required fields

#### 👁️ View Employees
- Display all employees in a beautiful table
- Download data as CSV file 📥
- Hide index for cleaner display

#### 🔍 Search & Edit
- Search employees by ID or Name
- View detailed employee information in expandable sections
- Filtered results display

## 🛠️ Technologies Used

- **Python** - Programming language
- **Streamlit** - Web framework for data applications
- **Pandas** - Data manipulation and analysis
- **JSON** - Data storage

## 📦 Installation

1. Make sure you have Python installed
2. Install the required packages:
```bash
pip install -r requirements.txt
```

## 🚀 Running the Application

```bash
streamlit run app.py
```

Or if you're using Windows:
```bash
py -m streamlit run app.py
```

## 📁 Project Structure

```
appwars_stemleds/
├── app.py              # Main application file
├── requirements.txt    # Dependencies
├── README.md          # This file
└── employees.json     # Employee data (auto-generated)
```

## 🎨 Design Features

- Custom red theme colors
- Rounded buttons and tabs
- Beautiful hover effects
- Wide layout for better readability
- Emojis and icons for better UX
- Smooth animations and transitions

## 💡 Future Enhancements

- Employee edit/delete functionality
- Project management module
- Task assignment system
- Reports and analytics
- User authentication
- Database integration (SQLite, PostgreSQL)

## 📄 License

MIT License - Feel free to use this project!

---
Made with ❤️ for Appwars
