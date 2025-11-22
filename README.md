# Little Lemon Restaurant - Backend Capstone Project

## Description
This is the backend API for the Little Lemon Restaurant, built with Django and Django REST Framework. It handles menu management, table bookings, and user authentication.

This project is part of the **Meta Back-End Developer Capstone**.

## Author
**Octavio Mosqueda**

## Features
- **Menu Management**: Create, read, update, and delete menu items.
- **Table Booking**: Manage table reservations.
- **Authentication**: User registration and login using token-based authentication (Djoser).

## Tech Stack
- Python
- Django
- Django REST Framework
- MySQL

## Installation

1. Clone the repository.
2. Create a virtual environment and activate it.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure the database settings in `settings.py`.
5. Run migrations:
   ```bash
   python manage.py migrate
   ```
6. Run the server:
   ```bash
   python manage.py runserver
   ```

## API Endpoints
See `Readme.txt` for a list of API paths to test.
