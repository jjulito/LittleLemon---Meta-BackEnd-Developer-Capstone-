from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from restaurant.models import Menu, Booking
from django.contrib.auth.models import User

class MenuItemsViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        Menu.objects.create(title="IceCream", price=80, inventory=100)
        Menu.objects.create(title="Burger", price=50, inventory=50)

    def test_get_all_items(self):
        response = self.client.get('/api/menu/items')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_create_item(self):
        data = {'title': 'Pizza', 'price': 120, 'inventory': 20}
        response = self.client.post('/api/menu/items', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 3)

class BookingViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.force_authenticate(user=self.user)
        Booking.objects.create(name="Juli", no_of_guests=2, booking_date="2025-12-25T19:00:00Z")

    def test_get_bookings_authenticated(self):
        response = self.client.get('/api/booking/tables/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_bookings_unauthenticated(self):
        self.client.force_authenticate(user=None)
        response = self.client.get('/api/booking/tables/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
