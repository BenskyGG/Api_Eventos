from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

urlpatterns = [
    # Autenticación
    path('auth/register/', views.RegistroView.as_view()),
    path('auth/token/', TokenObtainPairView.as_view()),
    path('auth/token/refresh/', TokenRefreshView.as_view()),
    path('auth/profile/', views.PerfilView.as_view()),
    # Categorías y etiquetas
    path('categorias/', views.CategoriaListaView.as_view()),
    path('categorias/<int:pk>/', views.CategoriaDetalleView.as_view()),
    path('etiquetas/', views.EtiquetaListaView.as_view()),
    # Eventos
    path('eventos/', views.EventoListaView.as_view()),
    path('eventos/<int:pk>/', views.EventoDetalleView.as_view()),
]