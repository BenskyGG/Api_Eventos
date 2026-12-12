from rest_framework.permissions import SAFE_METHODS, BasePermission


class EsOrganizador(BasePermission):
    """Leer: cualquiera. Modificar o eliminar: solo el organizador del evento."""

    message = 'Solo el organizador del evento puede modificarlo o eliminarlo.'

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.organizador == request.user