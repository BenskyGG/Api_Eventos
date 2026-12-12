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


# ------------------------------------------------------------ autenticación
class RegistroView(generics.CreateAPIView):          # A1
    queryset = User.objects.all()
    serializer_class = RegistroSerializer
    permission_classes = [AllowAny]


class PerfilView(generics.RetrieveAPIView):          # A4
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user                     # el dueño del token; no hay id en la ruta


# ------------------------------------------------------------ categorías
class CategoriaListaView(generics.ListCreateAPIView):   # K1, K2
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    pagination_class = None                              # arreglo simple en la raíz


class CategoriaDetalleView(generics.RetrieveUpdateDestroyAPIView):   # K3, K4, K4b, K5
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


# ------------------------------------------------------------ etiquetas
class EtiquetaListaView(generics.ListCreateAPIView):    # T1, T2 (no hay detalle)
    queryset = Etiqueta.objects.all()
    serializer_class = EtiquetaSerializer
    pagination_class = None


# ------------------------------------------------------------ eventos
def eventos_base():
    return Evento.objects.select_related('categoria', 'organizador').prefetch_related('etiquetas')


class EventoListaView(generics.ListCreateAPIView):      # E1, E2
    serializer_class = EventoSerializer
    pagination_class = EventoPaginacion
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['titulo', 'descripcion', 'lugar']   # ?search=  (icontains: sin distinguir mayúsculas)
    ordering_fields = ['titulo', 'id']                   # ?ordering=-id
    ordering = ['titulo']                                # orden por defecto

    def get_queryset(self):
        qs = eventos_base()

        categoria = self.request.query_params.get('categoria')
        if categoria is not None and categoria.isdigit():   # un valor no numérico se ignora
            qs = qs.filter(categoria_id=int(categoria))

        if self.request.query_params.get('mios') == '1' and self.request.user.is_authenticated:
            qs = qs.filter(organizador=self.request.user)   # sin token se ignora

        return qs

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)      # el organizador sale del token


class EventoDetalleView(generics.RetrieveUpdateDestroyAPIView):      # E3, E4, E5, E6
    queryset = eventos_base()
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, EsOrganizador]