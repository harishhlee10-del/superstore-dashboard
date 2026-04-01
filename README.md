# Superstore Dashboard

A comprehensive business analytics dashboard for Superstore data insights with interactive visualizations, real-time KPIs, and advanced filtering capabilities.

**Repository:** https://github.com/darkdevil-001/Advanced-Sales-Intelligence-Dashboard.git

## 🎯 Features

- **Authentication** - Secure login system with session management
- **Dashboard** - Interactive KPI cards with key metrics:
  - Total Sales & Profit
  - Order Count & Customer Count
  - Profit Margin & Loss Rate
  - Average Shipping Days
  
- **Advanced Analytics** - Detailed data tables with:
  - Multi-filter search (Category, Sub-Category, Ship Mode, Region, State)
  - Full-text search across Order ID, Customer Name, Address, Products
  - Pagination support (20 rows per page)
  - Real-time statistics calculation

- **Rich Visualizations** - Multiple charts for:
  - Category-wise Sales & Profit (Bar Chart)
  - Quarterly Trends (Line Chart)
  - Segment Distribution (Pie Chart)
  - Top/Bottom Sub-Categories by Profit
  - Ship Mode Distribution
  - Top 8 States by Sales
  - Discount vs Profit Analysis
  - Monthly Order Trends
  - Top 8 Customers by Sales
  - Regional Performance

- **Business Insights** - Automated insights highlighting:
  - Worst performing sub-categories
  - Loss order rate monitoring

- **Additional Pages**:
  - Tips & Best Practices
  - Error Handling Page
  - AI Chatbot Integration

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/darkdevil-001/Advanced-Sales-Intelligence-Dashboard.git
cd superstore_dashboard
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

### Login Credentials

**Demo Account:**
- **Username:** `demo`
- **Password:** `demo123`

**Admin Account:**
- **Username:** `admin`
- **Password:** `atlas2024`

## 📁 Project Structure

```
superstore_dashboard/
├── app.py                 # Flask application & API routes
├── requirements.txt       # Python dependencies
├── data/
│   └── superstore.csv    # Sample dataset
├── static/
│   └── style.css         # Styling
└── templates/
    ├── _nav.html         # Navigation component
    ├── index.html        # Dashboard page
    ├── analytics.html    # Analytics & data table
    ├── chatbot.html      # Chatbot page
    ├── tips.html         # Tips & tricks
    ├── errors.html       # Error page
    └── login.html        # Login page
```

## 📊 API Endpoints

### Authentication
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /logout` - Logout user

### Pages
- `GET /dashboard` - Main dashboard (requires login)
- `GET /analytics` - Analytics page (requires login)
- `GET /tips` - Tips page (requires login)
- `GET /chatbot` - Chatbot page (requires login)
- `GET /errors` - Error page (requires login)

### API Routes
- `GET /chart-data` - Dashboard chart data with filters
  - Query params: `region`, `year`, `segment`
  
- `GET /analytics-data` - Analytics table data with filters & search
  - Query params: `category`, `subcat`, `ship_mode`, `region`, `state`, `search`, `page`

## 📈 Key Metrics Tracked

- **Sales & Profit Analysis** - Revenue and profitability metrics
- **Order Metrics** - Total orders, quantities, and customer count
- **Performance Indicators** - Profit margin, discount rates, loss rates
- **Operational Metrics** - Average shipping days, order fulfillment
- **Segmentation** - Analysis by Region, Category, Segment, Ship Mode
- **Customer Insights** - Top customers, customer distribution

## 🛠️ Technology Stack

### Backend Framework
- **Flask 3.0+** - Lightweight Python web framework
- **Python 3.7+** - Programming language

### Data & Analytics
- **Pandas 2.0+** - Data manipulation & analysis
- **NumPy** - Numerical computing (via Pandas)

### Frontend
- **HTML5** - Markup structure
- **CSS3** - Styling & responsive design
- **JavaScript** - Interactive features & DOM manipulation
- **Chart.js** - Data visualization library

### Sessions & Security
- **Flask Sessions** - Server-side session management
- **Werkzeug** - WSGI utilities & security (via Flask)

### Database
- **CSV** - Data storage format (superstore.csv)
- **Pandas DataFrame** - In-memory data processing

### Deployment
- **Development:** Flask Development Server
- **Production:** Gunicorn or uWSGI recommended

## 🔧 Configuration

Currency conversion is configured for INR (Indian Rupees):
- **Exchange Rate:** 1 USD = 83 INR
- Modify in `app.py` line 19 if needed

## 📝 License

This project is provided as-is for educational and business purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

---

## 📞 Support

For issues or questions, please open an issue on GitHub repository.
