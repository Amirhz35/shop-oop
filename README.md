# Shop OOP API

A Django REST Framework (DRF) based e-commerce shop API built with Object-Oriented Programming principles and clean architecture.

## 🏗️ Architecture

This project follows clean architecture principles with:

- **Service Layer Pattern**: Business logic separated into service classes
- **Interface Abstraction**: Abstract base classes define contracts
- **Dependency Injection**: Services injected into serializers and views
- **Clean APIViews**: Thin controllers that delegate to services

## 📋 Features

- ✅ **Product Management**: CRUD operations for products
- ✅ **Order Processing**: Create and manage customer orders
- ✅ **Token Authentication**: Secure API access with DRF Token Auth
- ✅ **Stock Management**: Automatic inventory updates on orders
- ✅ **Swagger Documentation**: Interactive API documentation
- ✅ **OOP Design**: Interfaces, services, and encapsulation

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd shop-oop
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create sample data (optional):**
   ```bash
   python create_sample_data.py
   ```

6. **Start the server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the API:**
   - **API Root**: http://127.0.0.1:8000/api/
   - **Swagger Docs**: http://127.0.0.1:8000/swagger/
   - **ReDoc**: http://127.0.0.1:8000/redoc/

## 🔐 Authentication

The API uses token-based authentication. To access protected endpoints:

1. **Register/Login** via `/api/auth/login/` or `/api/auth/register/`
2. **Get token** from the response
3. **Include token** in requests: `Authorization: Token <your-token>`

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login and get token
- `GET /api/auth/profile/` - Get user profile

### Products
- `GET /api/products/` - List all products
- `POST /api/products/` - Create product (admin)
- `GET /api/products/{id}/` - Get product details
- `PUT /api/products/{id}/` - Update product (admin)
- `DELETE /api/products/{id}/` - Delete product (admin)

### Orders
- `GET /api/orders/` - List user's orders
- `POST /api/orders/` - Create new order
- `GET /api/orders/{id}/` - Get order details
- `PATCH /api/orders/{id}/` - Update order status

## 🧪 Testing

### Sample Data

The project includes sample data creation script:

```bash
python create_sample_data.py
```

**Test Credentials:**
- Username: `testuser`
- Password: `testpass123`

**Sample Products:**
- Laptop ($1299.99)
- Mouse ($29.99)
- Keyboard ($89.99)
- Monitor ($399.99)

### API Testing

Use the interactive Swagger documentation at `/swagger/` or tools like:

- **Postman**
- **curl**
- **HTTPie**

Example order creation:
```json
{
  "order_items": [
    {
      "product_id": 1,
      "quantity": 2
    }
  ]
}
```

## 🏛️ Project Structure

```
shop-oop/
├── shop_project/          # Main Django project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── products/              # Products app
│   ├── models.py
│   ├── serializers.py
│   ├── services.py
│   ├── interfaces.py
│   ├── views.py
│   └── urls.py
├── orders/                # Orders app
│   ├── models.py
│   ├── serializers.py
│   ├── services.py
│   ├── interfaces.py
│   ├── views.py
│   └── urls.py
├── auth_app/              # Authentication app
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── custom_auth.py         # Custom authentication
├── create_sample_data.py  # Sample data script
├── requirements.txt
├── README.md
├── .gitignore
└── manage.py
```

## 🛠️ Technologies Used

- **Django 4.2**: Web framework
- **Django REST Framework 3.14**: API framework
- **DRF-YASG**: Swagger/OpenAPI documentation
- **SQLite**: Database (development)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with ❤️ using Django, DRF, and OOP principles**
