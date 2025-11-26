from django.contrib import admin
from .models import Bus, Route, Schedule


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('name', 'operator', 'bus_number', 'bus_type', 'seat_type', 'total_seats')
    list_filter = ('bus_type', 'seat_type', 'operator')
    search_fields = ('name', 'operator', 'bus_number')
    ordering = ('name',)


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('source', 'destination', 'distance', 'duration')
    search_fields = ('source', 'destination')
    ordering = ('source', 'destination')


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('bus', 'route', 'departure_time', 'arrival_time', 'fare_per_seat', 'days_of_operation', 'is_active')
    list_filter = ('is_active', 'days_of_operation', 'bus__bus_type')
    search_fields = ('bus__name', 'route__source', 'route__destination')
    ordering = ('departure_time',)
    list_editable = ('is_active',)
