from rest_framework import serializers
from .models import Booking, Seat, Payment
from buses.serializers import ScheduleListSerializer


class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = ['id', 'seat_number', 'is_booked']


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ['transaction_id', 'created_at', 'updated_at']


class BookingSerializer(serializers.ModelSerializer):
    seats = SeatSerializer(many=True, read_only=True)
    payment = PaymentSerializer(read_only=True)
    schedule_details = ScheduleListSerializer(source='schedule', read_only=True)
    seat_numbers = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=True
    )
    
    class Meta:
        model = Booking
        fields = [
            'id', 'pnr', 'schedule', 'schedule_details', 'journey_date',
            'total_fare', 'status', 'passenger_details', 'contact_phone',
            'contact_email', 'booking_date', 'seats', 'payment', 'seat_numbers'
        ]
        read_only_fields = ['pnr', 'booking_date', 'status']
    
    def validate(self, attrs):
        seat_numbers = attrs.get('seat_numbers', [])
        schedule = attrs.get('schedule')
        journey_date = attrs.get('journey_date')
        
        if not seat_numbers:
            raise serializers.ValidationError("At least one seat must be selected")
        
        # Check if seats are available
        for seat_num in seat_numbers:
            try:
                seat = Seat.objects.get(
                    schedule=schedule,
                    journey_date=journey_date,
                    seat_number=seat_num
                )
                if seat.is_booked:
                    raise serializers.ValidationError(f"Seat {seat_num} is already booked")
            except Seat.DoesNotExist:
                # Seat doesn't exist, will be created during booking
                pass
        
        return attrs
    
    def create(self, validated_data):
        seat_numbers = validated_data.pop('seat_numbers')
        user = self.context['request'].user
        
        # Create booking
        booking = Booking.objects.create(
            user=user,
            **validated_data
        )
        
        # Create or update seats
        for seat_num in seat_numbers:
            seat, created = Seat.objects.get_or_create(
                schedule=validated_data['schedule'],
                journey_date=validated_data['journey_date'],
                seat_number=seat_num,
                defaults={'is_booked': True, 'booking': booking}
            )
            if not created:
                seat.is_booked = True
                seat.booking = booking
                seat.save()
        
        return booking


class BookingListSerializer(serializers.ModelSerializer):
    """Simplified serializer for booking list"""
    schedule_details = ScheduleListSerializer(source='schedule', read_only=True)
    seat_numbers = serializers.SerializerMethodField()
    
    class Meta:
        model = Booking
        fields = [
            'id', 'pnr', 'schedule_details', 'journey_date',
            'total_fare', 'status', 'booking_date', 'seat_numbers'
        ]
    
    def get_seat_numbers(self, obj):
        return obj.get_seat_numbers()
