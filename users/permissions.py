from rest_framework import permissions


class IsAdminOrSelf(permissions.BasePermission):
    """
    Custom permission class.
    - Admin users can access any user
    - Regular users can only access their own profile
    """
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Admin can access any user
        if request.user.is_admin:
            return True
        # Users can only access themselves
        return obj == request.user