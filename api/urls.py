from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'tables', views.BookingViewSet, basename='booking')

urlpatterns = [
    # Menu endpoints
    path('menu/items', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu/items/<int:pk>', views.SingleMenuItemView.as_view(), name='menu-item'),
    
    # Booking endpoints
    path('booking/', include(router.urls)),
    
    # Djoser authentication
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]