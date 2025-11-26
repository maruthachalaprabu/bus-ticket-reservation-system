from rest_framework import serializers
from .models import Bus, Route, Schedule


class BusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = '__all__'


class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = '__all__'


class ScheduleSerializer(serializers.ModelSerializer):
    bus = BusSerializer(read_only=True)
    route = RouteSerializer(read_only=True)
    available_seats = serializers.SerializerMethodField()
    
    class Meta:
        model = Schedule
        fields = '__all__'
    
    def get_available_seats(self, obj):
        """Get available seats for a specific date"""
        journey_date = self.context.get('journey_date')
        if not journey_date:
            return obj.bus.total_seats
        
        from bookings.models import Seat
        booked_seats = Seat.objects.filter(
            schedule=obj,
            journey_date=journey_date,
            is_booked=True
        ).count()
        
        return obj.bus.total_seats - booked_seats


class ScheduleListSerializer(serializers.ModelSerializer):
    """Simplified serializer for list view"""
    bus_name = serializers.CharField(source='bus.name', read_only=True)
    bus_type = serializers.CharField(source='bus.bus_type', read_only=True)
    seat_type = serializers.CharField(source='bus.seat_type', read_only=True)
    operator = serializers.CharField(source='bus.operator', read_only=True)
    amenities = serializers.CharField(source='bus.amenities', read_only=True)
    source = serializers.CharField(source='route.source', read_only=True)
    destination = serializers.CharField(source='route.destination', read_only=True)
    distance = serializers.FloatField(source='route.distance', read_only=True)
    duration = serializers.CharField(source='route.duration', read_only=True)
    available_seats = serializers.SerializerMethodField()
    
    class Meta:
        model = Schedule
        fields = [
            'id', 'bus_name', 'bus_type', 'seat_type', 'operator', 'amenities',
            'source', 'destination', 'distance', 'duration',
            'departure_time', 'arrival_time', 'fare_per_seat', 
            'days_of_operation', 'boarding_points', 'dropping_points',
            'available_seats'
        ]
    
    def get_available_seats(self, obj):
        journey_date = self.context.get('journey_date')
        if not journey_date:
            return obj.bus.total_seats
        
        from bookings.models import Seat
        booked_seats = Seat.objects.filter(
            schedule=obj,
            journey_date=journey_date,
            is_booked=True
        ).count()
        
        return obj.bus.total_seats - booked_seats
