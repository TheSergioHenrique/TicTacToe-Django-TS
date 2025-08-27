from rest_framework import serializers
from .models import Game

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = '__all__'

class MoveSerializer(serializers.Serializer):
    row = serializers.IntegerField(min_value=0, max_value=2)
    col = serializers.IntegerField(min_value=0, max_value=2)
