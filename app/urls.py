from django.urls import path
from .views import conversa, index
urlpatterns = [
    path('', index, name='index'),
    path('conversa/', conversa, name='conversa'),
]
