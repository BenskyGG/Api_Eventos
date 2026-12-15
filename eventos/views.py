from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics, status
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Categoria, Etiqueta, Evento
from .pagination import EventoPaginacion
from .permissions import EsOrganizador
from .serializers import (
    CategoriaSerializer, EtiquetaSerializer, EventoSerializer,
    RegistroSerializer, UsuarioSerializer,
)


# --autenticación
class RegistroView(generics.CreateAPIView):          
    queryset = User.objects.all()
    serializer_class = RegistroSerializer
    permission_classes = [AllowAny]


class PerfilView(generics.RetrieveAPIView):          
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user                    


# --categorías
class CategoriaListaView(generics.ListCreateAPIView):   # K1, K2
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    pagination_class = None                             


class CategoriaDetalleView(generics.RetrieveUpdateDestroyAPIView):   
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        if categoria.eventos.exists():
            return Response(
                {'detail': 'La categoría tiene eventos asociados y no puede eliminarse.'},
                status=status.HTTP_409_CONFLICT,
            )
        self.perform_destroy(categoria)
        return Response(status=status.HTTP_204_NO_CONTENT)


# --etiquetas
class EtiquetaListaView(generics.ListCreateAPIView):    
    queryset = Etiqueta.objects.all()
    serializer_class = EtiquetaSerializer
    pagination_class = None


# --eventos
def eventos_base():
    return Evento.objects.select_related('categoria', 'organizador').prefetch_related('etiquetas')


class EventoListaView(generics.ListCreateAPIView):     
    serializer_class = EventoSerializer
    pagination_class = EventoPaginacion
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['titulo', 'descripcion', 'lugar']   
    ordering_fields = ['titulo', 'id']                  
    ordering = ['titulo']                                

    def get_queryset(self):
        qs = eventos_base()

        categoria = self.request.query_params.get('categoria')
        if categoria is not None and categoria.isdigit():   
            qs = qs.filter(categoria_id=int(categoria))

        if self.request.query_params.get('mios') == '1' and self.request.user.is_authenticated:
            qs = qs.filter(organizador=self.request.user)   

        return qs

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)      


class EventoDetalleView(generics.RetrieveUpdateDestroyAPIView):      
    queryset = eventos_base()
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, EsOrganizador]