from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Ticket
from .serializers import TicketSerializer
from .services.ml_classifier import predict_category
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count

class TicketViewSet(ModelViewSet):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Ticket.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        category, confidence = predict_category(
            serializer.validated_data["description"]
        )
        serializer.save(
            user=self.request.user,
            category=category,
            confidence=confidence
        )
        
    @action(detail=False, methods=["get"])
    def stats(self, request):
        data = (
            Ticket.objects
            .values("category")
            .annotate(count=Count("id"))
        )
        return Response(data)
