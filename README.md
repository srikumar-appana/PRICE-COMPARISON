# Price Comparison Web Application

A Django-based price comparison platform that allows users to search for products and compare prices across multiple online stores.

## 📁 Project Structure

```
price_comparison/
├── manage.py
├── products.json                    # Product database
├── db.sqlite3                       # Django database
├── price_comparison/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── productapp/
│   ├── views.py                     # Search logic
│   ├── urls.py
│   ├── models.py
│   ├── admin.py
│   ├── templates/
│   │   ├── home.html                # Search homepage
│   │   └── results.html             # Search results page
│   └── migrations/
└── static/
    └── style.css                    # Styling
```

## 🎯 Features

1. **Search Homepage** - Beautiful search interface with example keywords
2. **Product Search** - Search products from local JSON database
3. **Price Comparison** - View prices from multiple stores (Amazon, Flipkart, Meesho)
4. **Results Table** - Clean table format showing:
   - Product name
   - Store name
   - Price
   - Buy link (opens in new tab)
5. **Search History** - Tracks all searches in database
6. **Responsive Design** - Works on desktop and mobile devices

## 🚀 How to Run

### 1. Navigate to project directory

```bash
cd "C:\Users\ASUS\python project by student"
```

### 2. Activate virtual environment

```bash
.venv\Scripts\Activate.ps1
```

### 3. Run the server

```bash
cd price_comparison
python manage.py runserver
```

### 4. Open in browser

```
http://127.0.0.1:8000/
```

## 📝 Database (products.json)

The `products.json` file contains product data with the following structure:

```json
[
  {
    "name": "vivo t3 5g",
    "store": "Amazon",
    "price": "₹19,999",
    "link": "https://amazon.in/s?k=vivo+t3+5g"
  },
  ...
]
```

### Available Products

- vivo t3 5g
- iphone 14
- laptop
- headphones
- smartwatch

## 🔍 Search Functionality

The search works by:

1. User enters a product name in the search bar
2. The app searches through products.json for matching products (case-insensitive)
3. All matching products are displayed in a table format
4. Each product shows prices from different stores for comparison
5. Users can click "Buy Now" to visit the store's website

## 📋 File Descriptions

### views.py

- `home()` - Renders the search homepage
- `search_product()` - Handles search queries and displays results

### Templates

- **home.html** - Search page with form and example keywords
- **results.html** - Results page with table format display

### Models

- **SearchHistory** - Stores product search queries for analytics

## ⚙️ Technologies Used

- **Django 6.0.3** - Python web framework
- **SQLite** - Database for search history
- **JSON** - Product database
- **HTML/CSS** - Frontend styling
- **Python 3.14.2** - Programming language

## 🎨 Styling

The application uses a modern gradient design with:

- Purple gradient background
- Clean white containers
- Responsive table layout
- Hover effects on buttons
- Mobile-friendly responsive design

## 🔄 How to Add More Products

1. Open `products.json`
2. Add new objects following this format:

```json
{
  "name": "product name",
  "store": "Store Name",
  "price": "₹Price",
  "link": "https://store.com/search?q=..."
}
```

3. Save the file
4. Restart the server (if needed) or refresh the page

## 🐛 Troubleshooting

**Q: "No such file or directory: products.json"**

- A: Make sure `products.json` is in the `price_comparison` directory

**Q: Search not finding results**

- A: The search is case-insensitive, but try exact product names from the database

**Q: Static files not loading**

- A: Run `python manage.py collectstatic` (not needed for development)

## 📊 Admin Panel

Access Django admin at: `http://127.0.0.1:8000/admin/`

Username: `retailmart`

See search history and manage products from the admin panel.

## 📄 License

This project is created for educational purposes.
