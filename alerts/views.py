from rest_framework import generics
from .models import Alert
from .serializers import AlertSerializer
from accounts.permissions import IsAdminOnly

class AlertListAPIView(generics.ListAPIView):
    queryset = Alert.objects.select_related('event')
    serializer_class = AlertSerializer
    filterset_fields = ['status', 'event__severity']


class AlertUpdateAPIView(generics.UpdateAPIView):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [IsAdminOnly]