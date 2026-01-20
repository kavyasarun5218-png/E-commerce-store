# Ecommerce Platform

A high-level ecommerce platform built with Python Django.

## Features

- User authentication (registration, login, logout)
- Product catalog with categories
- Shopping cart functionality
- Order management
- Admin panel for product management
- **Admin-only product addition** - Staff members can add new products through the web interface
- Responsive design with Bootstrap

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any additional packages are needed)
4. Run migrations: `python manage.py migrate`
5. Load sample data: `python manage.py shell -c "exec(open('load_data.py').read())"`
6. Create superuser: `python manage.py createsuperuser`
7. Run the server: `python manage.py runserver`

## Usage

- Visit `http://127.0.0.1:8000/` to access the store
- Visit `http://127.0.0.1:8000/admin/` for admin panel (username: admin, password: admin123)
- Register a new user account or login with existing credentials
- Browse products by category or search
- Add products to cart and checkout
- View order history
- **Admin users can add new products via the "Add Product" card in the product grid**

## Models

- **Category**: Product categories
- **Product**: Store products with price, description, stock, and image
- **Cart**: Shopping cart for users (authenticated and anonymous)
- **CartItem**: Items in the cart
- **Order**: Customer orders
- **OrderItem**: Items in an order

## URLs

- `/` - Home page with featured products
- `/products/` - Product listing with search and category filtering
- `/product/<slug>/` - Product detail page
- `/add-product/` - **Admin only**: Add new products (staff members only)
- `/cart/` - Shopping cart
- `/checkout/` - Order checkout
- `/orders/` - Order history
- `/register/` - User registration
- `/login/` - User login
- `/logout/` - User logout
- `/admin/` - Django admin panel

## Technologies Used

- Django 4.1
- Bootstrap 5
- Font Awesome
- SQLite (default database)

## Future Enhancements

- Payment gateway integration
- Product reviews and ratings
- Wishlist functionality
- Email notifications
- Advanced search and filtering
- Inventory management
- Multiple shipping options