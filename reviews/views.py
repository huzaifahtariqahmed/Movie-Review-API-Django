from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets, generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Movie, Genre, Review
from .permissions import IsOwnerOrReadOnly
from .serializers import MovieSerializer, GenreSerializer, ReviewSerializer
from django.contrib.auth.models import User
from django.db.models import Avg, Count, Q
from rest_framework.decorators import action

from reviews import serializers

# Create your views here.
class GenreListCreate(generics.ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class GenreDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewListCreate(APIView):

    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get(self, request):
        movie_id = request.query_params.get('movie')
        reviews = Review.objects.all()
        if movie_id:
            reviews = reviews.filter(movie_id=movie_id)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(author=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class ReviewDetail(APIView):

    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly, 
        IsOwnerOrReadOnly    
    ]

    def get_object(self, pk):
        review = get_object_or_404(Review, pk=pk)
        self.check_object_permissions(self.request, review)
        return review

    def get(self, request, pk):
        review = self.get_object(pk)
        serializer = ReviewSerializer(review)
        return Response(serializer.data)

    def put(self, request, pk):
        review = self.get_object(pk)
        serializer = ReviewSerializer(review, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        review = self.get_object(pk)
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        IsOwnerOrReadOnly
    ]

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        movie = self.get_object()
        aggregates = Review.objects.filter(movie=movie).aggregate(
            average_rating=Avg('rating'),
            review_count=Count('id'),
        )
        distribution = {}
        for i in range(1,6):
            distribution[str(i)] = Review.objects.filter(
                movie=movie, rating=i
            ).count()
        return Response(
            {
                'average_rating': aggregates['average_rating'],
                'review_count': aggregates['review_count'],
                'rating_distribution': distribution,
            }
        )