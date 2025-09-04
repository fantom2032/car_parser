from django.urls import path
from .views import AdvertListView, AdvertDetailView

urlpatterns = [
    path('adverts/', AdvertListView.as_view(), name='advert-list'),
    path('adverts/<int:pk>/', AdvertDetailView.as_view(), name='advert-detail'),
]