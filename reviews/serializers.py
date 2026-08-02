from rest_framework import serializers
from .models import Genre, Movie, MovieGenre, Review


# class MovieSerializer(serializers.ModelSerializer):
#     creator = serializers.ReadOnlyField(source='creator.username')

#     class Meta:
#         model = Movie
#         fields = ['id', 'title', 'release_year', 'description', 'creator']

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']

class ReviewSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Review
        fields = ['id', 'movie', 'author', 'rating', 'body', 'created_at']
        read_only_fields = ['created_at']

class MovieGenreSerializer(serializers.ModelSerializer):
    genre = GenreSerializer(read_only=True)

    class Meta:
        model = MovieGenre
        fields = ['genre', 'relevance']

class GenreAssignmentSerializer(serializers.Serializer):
    genre_id = serializers.IntegerField()
    relevance = serializers.ChoiceField(
        choices = [
            'primary',
            'secondary'
        ],
        default='primary'
    )

class MovieSerializer(serializers.ModelSerializer):
    creator = serializers.ReadOnlyField(source='creator.username')
    genres = MovieGenreSerializer(source='movie_genres', many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    genre_assignments = GenreAssignmentSerializer(many=True, write_only=True, required=False)

    class Meta:
        model = Movie
        fields = ['id', 'title', 'release_year', 'description', 'creator', 'genres', 'reviews', 'genre_assignments', 'created_at']
        read_only_fields = ['created_at']

    def create(self, validated_data):
        genre_assignments = validated_data.pop('genre_assignments', [])
        movie = Movie.objects.create(**validated_data)
        for assignment in genre_assignments:
            MovieGenre.objects.create(
                movie = movie,
                genre_id = assignment['genre_id'],
                relevance = assignment['relevance']
            )
        return movie