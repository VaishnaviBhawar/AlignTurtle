from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db import transaction, IntegrityError
from django.contrib.auth.models import User
from .models import Movie, Show, Seat, Booking
from .serializers import (
    MovieSerializer, ShowSerializer, SeatSerializer, BookingSerializer,
    UserSerializer, SignupSerializer
)
from django.http import HttpResponse

# --- Home ---
def home(request):
    return HttpResponse("Welcome to Movie Booking API!")

# --- Signup ---
class SignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]

# --- Movies ---
class MovieListAPIView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieShowsAPIView(generics.ListAPIView):
    serializer_class = ShowSerializer
    def get_queryset(self):
        movie_id = self.kwargs['pk']
        return Show.objects.filter(movie_id=movie_id)

# --- Book Seat ---
class BookSeatAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request, id):
        user = request.user
        seat_number = request.data.get('seat_number')
        if seat_number is None:
            return Response({'detail':'seat_number required'}, status=status.HTTP_400_BAD_REQUEST)

        show = get_object_or_404(Show, pk=id)

        try:
            seat_number = str(seat_number)
        except Exception:
            return Response({'detail':'invalid seat_number'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            seat = Seat.objects.select_for_update().get(show=show, seat_number=seat_number)
        except Seat.DoesNotExist:
            return Response({'detail':'Seat not found for this show.'}, status=status.HTTP_404_NOT_FOUND)

        if seat.is_booked:
            return Response({'detail':'Seat already booked.'}, status=status.HTTP_400_BAD_REQUEST)

        booked_count = Booking.objects.filter(show=show, status='booked').count()
        if booked_count >= show.total_seats:
            return Response({'detail':'Show is fully booked.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            booking = Booking.objects.create(user=user, show=show, seat=seat, status='booked')
            seat.is_booked = True
            seat.save()
        except IntegrityError:
            return Response({'detail':'Could not complete booking due to concurrency. Try again.'}, status=400)

        return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)

# --- Cancel Booking ---
class CancelBookingAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request, id):
        booking = get_object_or_404(Booking, pk=id)
        if booking.user != request.user:
            return Response({'detail':'You cannot cancel others bookings.'}, status=status.HTTP_403_FORBIDDEN)
        if booking.status == 'cancelled':
            return Response({'detail':'Already cancelled.'}, status=status.HTTP_400_BAD_REQUEST)

        booking.status = 'cancelled'
        booking.save()
        seat = Seat.objects.select_for_update().get(pk=booking.seat.pk)
        seat.is_booked = False
        seat.save()
        return Response({'detail':'Booking cancelled.'}, status=status.HTTP_200_OK)

# --- My Bookings ---
class MyBookingsAPIView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)
