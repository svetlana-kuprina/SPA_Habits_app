from icecream import ic
from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """ Проверяет, является ли пользователь владельцем."""

    def has_object_permission(self, request, view, obj):
        # return hasattr(obj, 'owner') and obj.owner == request.user
        ic(obj.owner)
        ic(request.user)

        return obj.owner == request.user
