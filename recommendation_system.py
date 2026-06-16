import json
from typing import List, Dict

class MovieRecommendationSystem:
    def __init__(self):
        self.movies = {}
        self.user_ratings = {}
    
    def add_movie(self, movie_id: int, title: str, genre: str, rating: float):
        """Add a movie to the system."""
        self.movies[movie_id] = {
            'title': title,
            'genre': genre,
            'rating': rating
        }
    
    def rate_movie(self, user_id: int, movie_id: int, rating: float):
        """User rates a movie."""
        if user_id not in self.user_ratings:
            self.user_ratings[user_id] = {}
        self.user_ratings[user_id][movie_id] = rating
    
    def get_recommendations(self, user_id: int, num_recommendations: int = 5) -> List[Dict]:
        """Get movie recommendations based on user ratings and genre preferences."""
        if user_id not in self.user_ratings:
            return []
        
        # Get user's preferred genres from highly rated movies
        user_rated = self.user_ratings[user_id]
        preferred_genres = {}
        
        for movie_id, rating in user_rated.items():
            if movie_id in self.movies and rating >= 4:
                genre = self.movies[movie_id]['genre']
                preferred_genres[genre] = preferred_genres.get(genre, 0) + 1
        
        # Find unwatched movies matching preferred genres
        recommendations = []
        for movie_id, movie_info in self.movies.items():
            if movie_id not in user_rated:
                if movie_info['genre'] in preferred_genres:
                    recommendations.append({
                        'id': movie_id,
                        'title': movie_info['title'],
                        'genre': movie_info['genre'],
                        'rating': movie_info['rating']
                    })
        
        # Sort by rating and return top recommendations
        recommendations.sort(key=lambda x: x['rating'], reverse=True)
        return recommendations[:num_recommendations]


if __name__ == "__main__":
    # Example usage
    system = MovieRecommendationSystem()
    
    # Add movies
    system.add_movie(1, "The Shawshank Redemption", "Drama", 9.3)
    system.add_movie(2, "The Dark Knight", "Action", 9.0)
    system.add_movie(3, "Inception", "Sci-Fi", 8.8)
    system.add_movie(4, "The Matrix", "Sci-Fi", 8.7)
    system.add_movie(5, "Pulp Fiction", "Drama", 8.9)
    
    # User rates movies
    system.rate_movie(1, 1, 5.0)
    system.rate_movie(1, 5, 4.5)
    
    # Get recommendations
    recommendations = system.get_recommendations(1, 3)
    print("Recommended movies for user 1:")
    for movie in recommendations:
        print(f"  - {movie['title']} ({movie['genre']}) - Rating: {movie['rating']}")
