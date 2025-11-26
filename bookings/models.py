from django.db import models
from django.contrib.auth.models import User
from buses.models import Schedule
import random
import string


def generate_pnr():
    """Generate a unique PNR number"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))


class Booking(models.Model):
    """Booking model for storing ticket bookings"""
    STATUS_CHOICES = [
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Pending', 'Pending'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateTimeField(auto_now_add=True)
    journey_date = models.DateField()
    pnr = models.CharField(max_length=10, unique=True, default=generate_pnr)
    total_fare = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Confirmed')
    passenger_details = models.JSONField(help_text="List of passenger details (name, age, gender)")
    contact_phone = models.CharField(max_length=15)
    contact_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Booking {self.pnr} - {self.user.username}"
    
    def get_seat_numbers(self):
        """Get list of seat numbers for this booking"""
        return [seat.seat_number for seat in self.seats.all()]
    
    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        ordering = ['-booking_date']


class Seat(models.Model):
    """Seat model for tracking seat bookings"""
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, related_name='seats')
    journey_date = models.DateField()
    seat_number = models.CharField(max_length=10)
    is_booked = models.BooleanField(default=False)
    booking = models.ForeignKey(Booking, on_delete=models.SET_NULL, null=True, blank=True, related_name='seats')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        status = "Booked" if self.is_booked else "Available"
        return f"Seat {self.seat_number} - {status}"
    
    class Meta:
        verbose_name = 'Seat'
        verbose_name_plural = 'Seats'
        unique_together = ['schedule', 'journey_date', 'seat_number']


class Payment(models.Model):
    """Payment model for storing payment information"""
    PAYMENT_METHOD_CHOICES = [
        ('Credit Card', 'Credit Card'),
        ('Debit Card', 'Debit Card'),
        ('UPI', 'UPI'),
        ('Net Banking', 'Net Banking'),
        ('Wallet', 'Wallet'),
    ]
    
    STATUS_CHOICES = [
        ('Success', 'Success'),
        ('Failed', 'Failed'),
        ('Pending', 'Pending'),
        ('Refunded', 'Refunded'),
    ]
    
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    transaction_id = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Payment {self.transaction_id} - {self.status}"
    
    class Meta:
        verbose_name = 'Payment'
        verbose_name_plural = 'Payments'
        ordering = ['-created_at']
