# Django User Management System

A complete Django web application with MySQL database featuring a User Management system with full CRUD functionality following MVC architecture.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- MySQL Server
- Git (optional)

### Installation

1. **Clone or download the project**
   ```bash
   cd user_management_system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv django_env
   django_env\Scripts\activate  # Windows
   # source django_env/bin/activate  # Mac/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup database**
   - Create MySQL database: `user_management_db`
   - Update database settings in `user_management_system/settings.py`

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Start the server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main app: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
user_management_system/
├── manage.py
├── requirements.txt
├── setup.py
├── README.md
├── Django_User_Management_Guide.md
├── user_management_system/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── users/
│   ├── models.py      # Model (Data)
│   ├── views.py       # Controller (Logic)
│   ├── forms.py       # Form handling
│   ├── admin.py       # Admin interface
│   └── urls.py        # URL routing
└── templates/
    ├── base.html
    └── users/
        ├── dashboard.html
        ├── user_list.html
        ├── user_detail.html
        ├── user_form.html
        └── user_confirm_delete.html
```

## 🏗️ MVC Architecture

### Model (`users/models.py`)
- Defines database structure
- Handles data validation
- Manages relationships

### View (`templates/`)
- HTML templates for user interface
- Displays data to users
- Handles presentation logic

### Controller (`users/views.py`)
- Processes user requests
- Coordinates between Model and View
- Handles business logic

## ✨ Features

- **Dashboard**: User statistics and quick actions
- **User List**: View all users with search and pagination
- **User Detail**: Detailed user information
- **Create User**: Add new users with form validation
- **Update User**: Edit existing user information
- **Delete User**: Remove users with confirmation
- **Admin Interface**: Django admin for advanced management
- **Responsive Design**: Bootstrap-based modern UI
- **Search & Filter**: Find users quickly
- **AJAX Support**: Smooth user interactions

## 🛠️ CRUD Operations

| Operation | Description | URL |
|-----------|-------------|-----|
| **Create** | Add new user | `/users/create/` |
| **Read** | View users | `/users/` |
| **Update** | Edit user | `/users/<id>/update/` |
| **Delete** | Remove user | `/users/<id>/delete/` |

## 📊 Database Schema

### User Model
- `first_name` - User's first name
- `last_name` - User's last name
- `email` - Email address (unique)
- `phone` - Phone number
- `date_of_birth` - Date of birth
- `gender` - Gender (M/F/O)
- `address` - Physical address
- `status` - Active/Inactive/Suspended
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

## 🎨 UI Components

- **Bootstrap 5**: Modern, responsive design
- **Font Awesome**: Professional icons
- **jQuery**: Interactive functionality
- **Custom CSS**: Enhanced styling
- **Responsive**: Mobile-friendly design

## 🔧 Configuration

### Database Settings
Update `user_management_system/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'user_management_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Required Environment Variables
- MySQL root password
- Database name: `user_management_db`

## 🚨 Troubleshooting

### Common Issues

1. **MySQL Connection Error**
   - Ensure MySQL server is running
   - Check credentials in settings.py
   - Verify database exists

2. **Module Not Found**
   ```bash
   pip install mysqlclient
   ```

3. **Migration Errors**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Template Not Found**
   - Check TEMPLATES setting
   - Verify template files exist

## 📚 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://www.djangoproject.com/start/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

If you encounter any issues:

1. Check the troubleshooting section
2. Review the detailed guide: `Django_User_Management_Guide.md`
3. Ensure all prerequisites are installed
4. Verify database configuration

---

**Happy Coding! 🎉**
