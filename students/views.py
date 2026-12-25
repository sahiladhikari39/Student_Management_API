from rest_framework.viewsets import ModelViewSet
from .models import Student
from .serializers import StudentSerializer
from .permissions import StudentPermission

# Create your views here.

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [StudentPermission]

    filterset_fields = ["is_active", "course"]
    search_fields = ["first_name", "last_name", "email", "course"]
    ordering = ["-created_at"]