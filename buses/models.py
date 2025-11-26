from django.db import models


class Bus(models.Model):
    """Bus model for storing bus information"""
    BUS_TYPE_CHOICES = [
        ('AC', 'AC'),
        ('Non-AC', 'Non-AC'),
    ]
    
    SEAT_TYPE_CHOICES = [
        ('Seater', 'Seater'),
        ('Sleeper', 'Sleeper'),
        ('Semi-Sleeper', 'Semi-Sleeper'),
    ]
    
    name = models.CharField(max_length=200)
    operator = models.CharField(max_length=200)
    bus_type = models.CharField(max_length=10, choices=BUS_TYPE_CHOICES)
    seat_type = models.CharField(max_length=15, choices=SEAT_TYPE_CHOICES)
    total_seats = models.IntegerField()
    amenities = models.TextField(help_text="Comma-separated amenities (e.g., WiFi, Charging Point, Water Bottle)")
    bus_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.operator} ({self.bus_number})"
    
    class Meta:
        verbose_name = 'Bus'
        verbose_name_plural = 'Buses'
        ordering = ['name']


class Route(models.Model):
    """Route model for storing route information"""
    source = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    distance = models.FloatField(help_text="Distance in kilometers")
    duration = models.CharField(max_length=50, help_text="Estimated duration (e.g., 5h 30m)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.source} to {self.destination}"
    
    class Meta:
        verbose_name = 'Route'
        verbose_name_plural = 'Routes'
        unique_together = ['source', 'destination']


class Schedule(models.Model):
    """Schedule model for bus schedules/trips"""
    DAYS_CHOICES = [
        ('Daily', 'Daily'),
        ('Weekdays', 'Weekdays (Mon-Fri)'),
        ('Weekends', 'Weekends (Sat-Sun)'),
        ('Mon,Wed,Fri', 'Monday, Wednesday, Friday'),
        ('Tue,Thu,Sat', 'Tuesday, Thursday, Saturday'),
    ]
    
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='schedules')
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='schedules')
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare_per_seat = models.DecimalField(max_digits=10, decimal_places=2)
    days_of_operation = models.CharField(max_length=50, choices=DAYS_CHOICES, default='Daily')
    is_active = models.BooleanField(default=True)
    boarding_points = models.TextField(help_text="Comma-separated boarding points")
    dropping_points = models.TextField(help_text="Comma-separated dropping points")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.bus.name} - {self.route} at {self.departure_time}"
    
    class Meta:
        verbose_name = 'Schedule'
        verbose_name_plural = 'Schedules'
        ordering = ['departure_time']
