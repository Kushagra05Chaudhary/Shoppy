# 🚴 Shoppy - Django Bike Parts Shop

A fullstack Django e-commerce website for bike parts and accessories with modern, premium design.

## Features

- 🔐 **User Authentication** - Register, login, logout, profile management
- 🛍️ **Product Catalog** - Browse products, filter by category, search functionality
- 🛒 **Shopping Cart** - Add/remove items, update quantities, persistent cart
- 📦 **Order Management** - Checkout, order history, order tracking
- 👨‍💼 **Admin Panel** - Django admin + custom dashboard with sales reports
- 🎨 **Modern UI** - Premium bike-themed design with smooth animations

## Tech Stack

- **Backend**: Django 5.0
- **Database**: SQLite (development)
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with modern gradients and animations
- **Forms**: Django Crispy Forms with Bootstrap 4

## Quick Start

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd shoppy
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\Activate.ps1  # Windows
# or
source venv/bin/activate    # Linux/Mac
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create superuser
```bash
python manage.py createsuperuser
```

### 6. Run development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to see your bike shop!

## Project Structure

```
shoppy/
├── config/          # Main project settings
├── users/           # User authentication
├── products/        # Product catalog
├── orders/          # Shopping cart & orders
├── adminpanel/      # Custom admin dashboard
├── core/            # Homepage & static pages
├── templates/       # HTML templates
├── static/          # CSS, JS, images
└── media/           # User uploads
```

## Key URLs

- `/` - Homepage
- `/products/` - Product catalog
- `/users/register/` - User registration
- `/users/login/` - User login
- `/orders/cart/` - Shopping cart
- `/admin/` - Django admin
- `/adminpanel/dashboard/` - Custom admin panel

## Screenshots

(Add screenshots here after deployment)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Contact

Your Name - your.email@example.com

Project Link: [https://github.com/yourusername/shoppy](https://github.com/yourusername/shoppy)

---

**Happy cycling! 🚴‍♂️**
