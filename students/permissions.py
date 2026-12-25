from rest_framework.permissions import BasePermission, SAFE_METHODS

class StudentPermission(BasePermission):

    def has_permission(self, request, view):
        if not request.user.is_authenticated(): #user logged in?
            return False
        if request.user.is_superuser(): #superuser gets full access
            return True
        if request.method in SAFE_METHODS: # allow GET HEAD and OPTIONS
            return True
        if request.method == "DELETE": #not allowing delete
            return False
        return True