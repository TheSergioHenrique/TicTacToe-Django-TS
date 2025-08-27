from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Game
from .serializers import GameSerializer, MoveSerializer

class GameCreateView(generics.CreateAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer

class GameDetailView(generics.RetrieveAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer

class GameMoveView(APIView):
    def post(self, request, pk):
        try:
            game = Game.objects.get(pk=pk)
        except Game.DoesNotExist:
            return Response({'error': 'Game not found.'}, status=status.HTTP_404_NOT_FOUND)

        move_serializer = MoveSerializer(data=request.data)
        if not move_serializer.is_valid():
            return Response(move_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        row = move_serializer.validated_data['row']
        col = move_serializer.validated_data['col']
        player = request.data.get('player') # Assuming player is sent in request

        try:
            game.make_move(row, col, player)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        game_serializer = GameSerializer(game)
        return Response(game_serializer.data)