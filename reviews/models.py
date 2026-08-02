from email.policy import default
from enum import unique
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    release_year = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='created_movies'
    )
    genres = models.ManyToManyField(
        Genre, 
        through='MovieGenre', 
        related_name='movies'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.release_year})"

class MovieGenre(models.Model):
    RELEVANCE_CHOICES = [
        {'primary', 'Primary'},
        {'secondary', 'Secondary'},
    ]

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='movie_genres'
    )

    genre = models.ForeignKey(
        Genre,
        on_delete=models.CASCADE,
        related_name='genre_movies'
    )

    relevance = models.CharField(
        max_length=10,
        choices=RELEVANCE_CHOICES,
        default='primary'      
    )

    class Meta:
        unique_together = ('movie', 'genre')

    def __str__(self):
        return f"{self.movie.title} - {self.genre.name} ({self.relevance})"

class Review(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    rating = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )
    body = models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('movie', 'author')

    def __str__(self):
        return f"{self.author.username} - {self.movie.title} ({self.rating}/5)"