from rest_framework.viewsets import ModelViewSet
from .models import Coach, Team, Player, Match
from .serializers import (
    CoachSerializer,
    TeamSerializer,
    PlayerSerializer,
    MatchSerializer
)


class CoachViewSet(ModelViewSet):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer


class TeamViewSet(ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer


class PlayerViewSet(ModelViewSet):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer


class MatchViewSet(ModelViewSet):
    queryset = Match.objects.all()
    serializer_class = MatchSerializer

