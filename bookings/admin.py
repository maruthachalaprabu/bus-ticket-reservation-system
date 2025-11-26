from django.contrib import admin
from .models import Booking, Seat, Payment


class SeatInline(admin.TabularInline):
    model = Seat
    extra = 0
    readonly_fields = ('seat_number', 'journey_date', 'schedule')


class PaymentInline(admin.StackedInline):
    model = Payment
    extra = 0
    readonly_fields = ('transaction_id', 'created_at')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('pnr', 'user', 'schedule', 'journey_date', 'total_fare', 'status', 'booking_date')
    list_filter = ('status', 'journey_date', 'booking_date')
    search_fields = ('pnr', 'user__username', 'user__email')
    readonly_fields = ('pnr', 'booking_date', 'created_at', 'updated_at')
    inlines = [SeatInline, PaymentInline]
    ordering = ('-booking_date',)
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('pnr', 'user', 'schedule', 'journey_date', 'status')
        }),
        ('Passenger Details', {
            'fields': ('passenger_details', 'contact_phone', 'contact_email')
        }),
        ('Payment Information', {
            'fields': ('total_fare',)
        }),
        ('Timestamps', {
            'fields': ('booking_date', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('seat_number', 'schedule', 'journey_date', 'is_booked', 'booking')
    list_filter = ('is_booked', 'journey_date')
    search_fields = ('seat_number', 'booking__pnr')
    ordering = ('journey_date', 'schedule', 'seat_number')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'booking', 'amount', 'payment_method', 'status', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('transaction_id', 'booking__pnr')
    readonly_fields = ('transaction_id', 'created_at', 'updated_at')
    ordering = ('-created_at',)
