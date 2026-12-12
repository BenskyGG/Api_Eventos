from rest_framework.pagination import PageNumberPagination


class EventoPaginacion(PageNumberPagination):
    page_size = 6                        # por defecto: 6 eventos por página
    page_size_query_param = 'page_size'  # el cliente puede pedir ?page_size=10
    max_page_size = 50                   # tope: si piden más, se recorta a 50