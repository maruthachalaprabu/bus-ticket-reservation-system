from django.urls import path
from .views import BookingCreateView, BookingHistoryView, BookingDetailView, BookingCancelView

app_name = 'bookings'

urlpatterns = [
    path('create/', BookingCreateView.as_view(), name='booking-create'),
    path('history/', BookingHistoryView.as_view(), name='booking-history'),
    path('<str:pnr>/', BookingDetailView.as_view(), name='booking-detail'),
    path('<str:pnr>/cancel/', BookingCancelView.as_view(), name='booking-cancel'),
]
