from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Advert
from .serializers import AdvertSerializer
from .tasks import fetch_adverts_task  

class AdvertListView(generics.ListAPIView):
    queryset = Advert.objects.all()
    serializer_class = AdvertSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['city', 'publication_date', 'price']

    def post(self, request, *args, **kwargs):
        city = request.data.get('city')
        fetch_adverts_task.delay(city)
        return Response({'status': 'task started'}, status=status.HTTP_202_ACCEPTED)

class AdvertDetailView(generics.RetrieveAPIView):
    queryset = Advert.objects.all()
    serializer_class = AdvertSerializer
