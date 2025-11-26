# Bus Ticket Reservation System

A comprehensive, premium bus ticket booking platform built with Django, Django REST Framework, and modern frontend technologies.

## 🚀 Features

### User Features
- **User Authentication**: Secure registration and login with JWT tokens
- **Bus Search**: Search buses by source, destination, and date
- **Advanced Filters**: Filter by AC/Non-AC, Seater/Sleeper, price range, departure time
- **Seat Selection**: Interactive seat layout with real-time availability
- **Booking Management**: Book tickets, view booking history, cancel bookings
- **Instant Confirmation**: Get booking confirmation with unique PNR
- **Ticket Download**: View and download tickets

### Admin Features
- **Bus Management**: Add, edit, delete buses
- **Route Management**: Manage routes between cities
- **Schedule Management**: Create and manage bus schedules
- **Booking Overview**: View all bookings with filters
- **User Management**: Manage user accounts

## 🛠️ Tech Stack

- **Backend**: Django 4.2.7, Django REST Framework 3.14.0
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: SQLite (easily switchable to PostgreSQL/MySQL)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **UI Framework**: Custom CSS with premium design system
- **Icons**: Font Awesome 6.4.0

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🔧 Installation & Setup

### 1. Clone or Navigate to the Project Directory

```bash
cd "d:\pratice\Bus Ticket"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 5. Populate Sample Data

```bash
python manage.py populate_data
```

This will create:
- 10 buses with different types (AC/Non-AC, Seater/Sleeper)
- 8 routes covering major Indian cities
- 13 schedules for the next 7 days

### 6. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## 🌐 Accessing the Application

### Frontend (User Interface)
- **Home Page**: http://127.0.0.1:8000/
- Register a new account or login
- Search for buses and make bookings

### Admin Panel
- **Admin URL**: http://127.0.0.1:8000/admin/
- Login with the superuser credentials you created
- Manage buses, routes, schedules, and bookings

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `GET /api/auth/profile/` - Get user profile (requires auth)

### Buses
- `GET /api/buses/search/` - Search buses
  - Query params: `source`, `destination`, `date`, `bus_type`, `seat_type`, `min_price`, `max_price`
- `GET /api/buses/{id}/` - Get bus details
- `GET /api/buses/schedule/{id}/` - Get schedule details
- `GET /api/buses/schedule/{id}/seats/` - Get seat availability

### Bookings
- `POST /api/bookings/create/` - Create booking (requires auth)
- `GET /api/bookings/history/` - Get booking history (requires auth)
- `GET /api/bookings/{pnr}/` - Get booking details (requires auth)
- `POST /api/bookings/{pnr}/cancel/` - Cancel booking (requires auth)

## 🎨 Design Features

- **Premium UI**: Modern, gradient-based design with smooth animations
- **Responsive**: Works seamlessly on desktop, tablet, and mobile
- **Interactive**: Hover effects, micro-animations, and smooth transitions
- **Accessible**: Semantic HTML and proper ARIA labels
- **Fast**: Optimized CSS and JavaScript for quick load times

## 📁 Project Structure

```
bus_ticket_system/
├── accounts/              # User authentication app
├── buses/                 # Bus and route management app
├── bookings/              # Booking management app
├── bus_ticket_system/     # Main project settings
├── static/                # Static files (CSS, JS, images)
│   ├── css/
│   │   ├── base.css       # Design system
│   │   └── components.css # Component styles
│   └── js/
│       └── main.js        # Main JavaScript
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   └── home.html          # Home page
├── db.sqlite3             # Database
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## 🧪 Testing

### Test User Registration
1. Go to home page
2. Click "Sign Up"
3. Fill in the registration form
4. Login with your credentials

### Test Bus Search
1. Enter source city (e.g., "Mumbai")
2. Enter destination city (e.g., "Pune")
3. Select journey date
4. Click "Search Buses"

### Test Booking (requires additional frontend pages)
1. Search for buses
2. Select a bus
3. Choose seats
4. Enter passenger details
5. Complete booking

## 🔐 Security Features

- JWT-based authentication
- Password hashing
- CSRF protection
- SQL injection prevention (Django ORM)
- XSS protection

## 🚧 Future Enhancements

- Payment gateway integration
- Email notifications
- SMS alerts
- Seat layout customization
- Multi-language support
- Mobile app (React Native)
- Real-time seat updates (WebSockets)

## 📝 Sample Data

The system comes with pre-populated data:

### Routes
- Mumbai → Pune
- Delhi → Jaipur
- Bangalore → Chennai
- Hyderabad → Vijayawada
- Pune → Goa
- Chennai → Coimbatore
- Ahmedabad → Udaipur
- Kolkata → Siliguri

### Bus Operators
- RedBus Travels
- VRL Travels
- SRS Travels
- KSRTC
- MSRTC
- Orange Travels
- Parveen Travels
- Jabbar Travels
- National Travels
- Greenline Travels

## 🐛 Troubleshooting

### Static files not loading
```bash
python manage.py collectstatic
```

### Database errors
```bash
python manage.py migrate --run-syncdb
```

### Port already in use
```bash
python manage.py runserver 8080
```

## 📞 Support

For issues or questions:
- Check the Django documentation: https://docs.djangoproject.com/
- Check DRF documentation: https://www.django-rest-framework.org/

## 📄 License

This project is created for educational purposes.

## 👨‍💻 Author

Built with ❤️ for travelers

---

**Happy Booking! 🚌**
