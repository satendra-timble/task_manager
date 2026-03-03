from rest_framework import permissions


class IsTaskOwnerOrAdmin(permissions.BasePermission):
    """
    Custom permission for tasks.
    
    - Admin: Full access to all tasks
    - Regular User: Can only access their own tasks
    """
    
    def has_permission(self, request, view):
        """Check if user is authenticated"""
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        """Check if user can access this specific task"""
        # Admin can access any task
        if request.user.is_admin:
            return True
        
        # Regular users can only access their own tasks
        return obj.created_by == request.user