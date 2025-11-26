from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import Booking, Payment
from .serializers import BookingSerializer, BookingListSerializer, PaymentSerializer
import random
import string


class BookingCreateView(generics.CreateAPIView):
    """API endpoint for creating bookings"""
    permission_classes = [IsAuthenticated]
    serializer_class = BookingSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        booking = serializer.save()
        
        # Create payment record (simulated)
        transaction_id = 'TXN' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        payment = Payment.objects.create(
            booking=booking,
            amount=booking.total_fare,
            payment_method=request.data.get('payment_method', 'UPI'),
            status='Success',
            transaction_id=transaction_id
        )
        
        return Response({
            'booking': BookingSerializer(booking).data,
            'payment': PaymentSerializer(payment).data,
            'message': 'Booking confirmed successfully'
        }, status=status.HTTP_201_CREATED)


class BookingHistoryView(generics.ListAPIView):
    """API endpoint for viewing user's booking history"""
    permission_classes = [IsAuthenticated]
    serializer_class = BookingListSerializer
    
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).select_related('schedule__bus', 'schedule__route')


class BookingDetailView(generics.RetrieveAPIView):
    """API endpoint for viewing booking details"""
    permission_classes = [IsAuthenticated]
    serializer_class = BookingSerializer
    lookup_field = 'pnr'
    
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)


class BookingCancelView(APIView):
    """API endpoint for cancelling bookings"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request, pnr):
        booking = get_object_or_404(Booking, pnr=pnr, user=request.user)
        
        if booking.status == 'Cancelled':
            return Response({
                'error': 'Booking is already cancelled'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Cancel booking
        booking.status = 'Cancelled'
        booking.save()
        
        # Free up seats
        for seat in booking.seats.all():
            seat.is_booked = False
            seat.booking = None
            seat.save()
        
        # Update payment status
        if hasattr(booking, 'payment'):
            booking.payment.status = 'Refunded'
            booking.payment.save()
        
        return Response({
            'message': 'Booking cancelled successfully',
            'booking': BookingSerializer(booking).data
        }, status=status.HTTP_200_OK)
