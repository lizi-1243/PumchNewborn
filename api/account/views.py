
from django.contrib.auth.models import Group, Permission
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Hospital, User
from .serializers import (
    GroupSerializer,
    HospitalSerializer,
    PermissionSerializer,
    UserSerializer,
)
from case.utils import make_hospital_to_excel

class HospitalViewSet(viewsets.ModelViewSet):
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = Hospital.objects.all()# queryset.
        return make_hospital_to_excel(objects) #return



class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_queryset(self):
        """
        This view should return a list of all the purchases
        for the currently authenticated user.
        """
        if(not self.request.user.is_anonymous):
            user = self.request.user
            if(user.role=='1'):
                return User.objects.filter(role=str(int(user.role)+1))
            else:
                return User.objects.filter(role=str(int(user.role)+1), hospital_id=user.hospital_id)
        else:
            return User.objects.all()
    

    @action(detail=False, methods=['get'])
    def selfinfo(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer


class PermissionViewSet(viewsets.ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
