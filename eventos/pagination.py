from rest_framework.pagination import PageNumberPagination


class EventoPaginacion(PageNumberPagination):
    page_size = 6                        # por defecto son 6 eventos por página
    page_size_query_param = 'page_size'  
    max_page_size = 50                   