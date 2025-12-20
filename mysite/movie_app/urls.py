from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView, GenreListAPIView,
    GenreDetailAPIView,CountryViewSet, DirectorViewSet, ActorViewSet,
    MovieListAPIView, MovieDetailAPIView, MovieVideoViewSet, MovieFrameViewSet,
    ReviewViewSet, HistoryViewSet, RatingViewSet,
    FavoriteViewSet, FavoriteItemViewSet, ActorImageViewSet,
    ReviewLikeViewSet
)

router = DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'countries', CountryViewSet)
router.register(r'directors', DirectorViewSet)
router.register(r'actors', ActorViewSet)
router.register(r'actor_images', ActorImageViewSet)
router.register(r'movie_videos', MovieVideoViewSet)
router.register(r'movie_frames', MovieFrameViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'review_likes', ReviewLikeViewSet)
router.register(r'history', HistoryViewSet)
router.register(r'ratings', RatingViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'favorite_items', FavoriteItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre_detail'),
    path('movie/', MovieListAPIView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie_detail'),
    path('accounts/', include('allauth.urls')),
]