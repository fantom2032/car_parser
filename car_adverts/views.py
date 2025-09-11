from rest_framework import status, mixins, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from drf_yasg.utils import swagger_auto_schema
from rest_framework.pagination import PageNumberPagination
from .models import Advert
from .serializers import AdvertSerializer
from .tasks import GetAdvertIds

class LaunchTasks(APIView):
    """POST: Запуск задачи GetAdvertIds"""
    @swagger_auto_schema(request_body=None, responses={202: 'Task started'})
    def post(self, request, *args, **kwargs):
        GetAdvertIds.delay()
        return Response({'status': 'task started'}, status=status.HTTP_202_ACCEPTED)

class AdvertPagination(PageNumberPagination):
    page_size = 10

class AdvertsView(viewsets.GenericViewSet,
                  mixins.ListModelMixin,
                  mixins.DestroyModelMixin,
                  mixins.RetrieveModelMixin):
    """
    List: Пагинация, фильтры по году выпуска и названию.
    Delete: Удаление объявления.
    Retrieve: Получение объявления.
    """
    queryset = Advert.objects.select_related('city').prefetch_related('images').all()
    serializer_class = AdvertSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['year', 'name']
    pagination_class = AdvertPagination  

    @swagger_auto_schema(operation_description="Список объявлений с фильтрами и пагинацией")
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(operation_description="Удалить объявление")
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

    @swagger_auto_schema(operation_description="Получить объявление")
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)