from rest_framework import permissions
class IsOwnerOrReadOnly(permissions.BasePermission):
  """Разрешение: чтение для всех авторизованных, изменение только для владельца"""


def has_object_permission(self, request, view, obj):
# SAFE_METHODS (GET, HEAD, OPTIONS) — разрешены
 if request.method in permissions.SAFE_METHODS:
  return True
# Для записи только владелец
  return getattr(obj, 'owner', None) == request.user