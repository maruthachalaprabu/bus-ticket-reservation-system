from django.urls import path
from .views import BusSearchView, BusDetailView, ScheduleDetailView, SeatAvailabilityView

app_name = 'buses'

urlpatterns = [
    path('search/', BusSearchView.as_view(), name='bus-search'),
    path('<int:pk>/', BusDetailView.as_view(), name='bus-detail'),
    path('schedule/<int:pk>/', ScheduleDetailView.as_view(), name='schedule-detail'),
    path('schedule/<int:schedule_id>/seats/', SeatAvailabilityView.as_view(), name='seat-availability'),
]
