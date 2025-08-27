from django.urls import path
from .views import GameCreateView, GameDetailView, GameMoveView

urlpatterns = [
    path('games/', GameCreateView.as_view(), name='game-create'),
    path('games/<int:pk>/', GameDetailView.as_view(), name='game-detail'),
    path('games/<int:pk>/move/', GameMoveView.as_view(), name='game-move'),
]
