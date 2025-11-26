from rest_framework import generics, filters
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.db.models import Q
from datetime import datetime
from .models import Bus, Route, Schedule
from .serializers import BusSerializer, RouteSerializer, ScheduleSerializer, ScheduleListSerializer
from bookings.models import Seat


class BusSearchView(generics.ListAPIView):
    """API endpoint for searching buses"""
    permission_classes = [AllowAny]
    serializer_class = ScheduleListSerializer
    
    def get_queryset(self):
        queryset = Schedule.objects.filter(is_active=True).select_related('bus', 'route')
        
        # Get query parameters
        source = self.request.query_params.get('source', None)
        destination = self.request.query_params.get('destination', None)
        journey_date = self.request.query_params.get('date', None)
        bus_type = self.request.query_params.get('bus_type', None)
        seat_type = self.request.query_params.get('seat_type', None)
        min_price = self.request.query_params.get('min_price', None)
        max_price = self.request.query_params.get('max_price', None)
        
        # Filter by source and destination
        if source:
            queryset = queryset.filter(route__source__icontains=source)
        if destination:
            queryset = queryset.filter(route__destination__icontains=destination)
        
        # Filter by bus type
        if bus_type:
            queryset = queryset.filter(bus__bus_type=bus_type)
        
        # Filter by seat type
        if seat_type:
            queryset = queryset.filter(bus__seat_type=seat_type)
        
        # Filter by price range
        if min_price:
            queryset = queryset.filter(fare_per_seat__gte=min_price)
        if max_price:
            queryset = queryset.filter(fare_per_seat__lte=max_price)
        
        return queryset
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        journey_date = self.request.query_params.get('date', None)
        if journey_date:
            context['journey_date'] = journey_date
        return context


class BusDetailView(generics.RetrieveAPIView):
    """API endpoint for bus details"""
    permission_classes = [AllowAny]
    queryset = Bus.objects.all()
    serializer_class = BusSerializer


class ScheduleDetailView(generics.RetrieveAPIView):
    """API endpoint for schedule details"""
    permission_classes = [AllowAny]
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        journey_date = self.request.query_params.get('date', None)
        if journey_date:
            context['journey_date'] = journey_date
        return context


class SeatAvailabilityView(generics.GenericAPIView):
    """API endpoint for checking seat availability"""
    permission_classes = [AllowAny]
    
    def get(self, request, schedule_id):
        journey_date = request.query_params.get('date')
        
        if not journey_date:
            return Response({'error': 'Journey date is required'}, status=400)
        
        try:
            schedule = Schedule.objects.get(id=schedule_id)
        except Schedule.DoesNotExist:
            return Response({'error': 'Schedule not found'}, status=404)
        
        # Get or create seats for this schedule and date
        total_seats = schedule.bus.total_seats
        seats_data = []
        
        for seat_num in range(1, total_seats + 1):
            seat, created = Seat.objects.get_or_create(
                schedule=schedule,
                journey_date=journey_date,
                seat_number=f"S{seat_num}",
                defaults={'is_booked': False}
            )
            
            seats_data.append({
                'seat_number': seat.seat_number,
                'is_booked': seat.is_booked
            })
        
        return Response({
            'schedule_id': schedule_id,
            'journey_date': journey_date,
            'total_seats': total_seats,
            'seats': seats_data
        })
