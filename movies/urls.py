from django.urls import path
from .views import MovieListAPIView, MovieShowsAPIView, BookSeatAPIView, CancelBookingAPIView, MyBookingsAPIView

urlpatterns = [
    path('movies/', MovieListAPIView.as_view(), name='movie-list'),
    path('movies/<int:pk>/shows/', MovieShowsAPIView.as_view(), name='movie-shows'),
    path('shows/<int:id>/book/', BookSeatAPIView.as_view(), name='book-seat'),
    path('bookings/<int:id>/cancel/', CancelBookingAPIView.as_view(), name='cancel-booking'),
    path('my-bookings/', MyBookingsAPIView.as_view(), name='my-bookings'),
]
