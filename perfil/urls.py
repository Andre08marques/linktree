from django.urls import path
from . import views

app_name = 'linktree'

urlpatterns = [
    path('<slug:slug>/', views.perfil_view, name='perfil'),
]