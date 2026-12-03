# Product Management System (Django)

A small beginner-friendly product CRUD application.

## 1. Install Python
Use Python 3.10 or newer.

## 2. Open this folder in VS Code / terminal

## 3. Create and activate a virtual environment (recommended)

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Install Django
```bash
pip install -r requirements.txt
```

## 5. Create the database tables
```bash
python manage.py migrate
```

## 6. Run the application
```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Features
- View all products
- Add a product
- Edit a product
- Delete a product

## Project structure
- `products/models.py`: Product database model
- `products/views.py`: Application logic / controller-style functions
- `products/templates/products/`: HTML pages
- `product_system/urls.py`: Main URL configuration

Note: Django follows the Model-View-Template (MVT) pattern. In this simple project,
`views.py` performs the controller-like role.
