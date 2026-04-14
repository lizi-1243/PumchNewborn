from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.response import Response
from urllib.parse import unquote
from html import unescape
from .models import Case, ChuyuanTable, RuyuanTable, ZhuyuanTable, LowRuyuanTable, LowZhuyuanTable ,LowChuyuanTable
from .serializers import (CaseSerializer, CaseTableSerializer,
                          ChuyuanTableSerializer, RuyuanTableSerializer,
                          ZhuyuanTableSerializer, LowRuyuanTableSerializer,
                          LowZhuyuanTableSerializer, LowChuyuanTableSerializer)
from .utils import *
from django.http import HttpResponse


class CaseViewSet(viewsets.ModelViewSet):
    # queryset = Case.objects.filter(hospital_id=4)
    queryset = Case.objects.all()
    serializer_class = CaseSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['id', 'number']
    ordering = ['-id']

    def get_queryset(self):
        """
        This view should return a list of all the purchases
        for the currently authenticated user.
        """

        if(not self.request.user.is_anonymous):
            user = self.request.user
            if(self.request.GET.get("type") is None):
                return Case.objects.filter(hospital_id=user.hospital_id)
            else:
                return Case.objects.filter(hospital_id=user.hospital_id, type=self.request.GET.get("type"))
        else:
            if(self.request.GET.get("type") is None):
                return Case.objects.all()
            else:
                return Case.objects.filter(type=self.request.GET.get("type"))




    @action(detail=True, methods=['get'])
    def tables(self, request, pk=None):

        case = self.get_object()
        data = CaseTableSerializer(case).data

        # 乱序填写时按对应的日期顺序排列
        for setField in ['ruyuantable_set', 'zhuyuantable_set', 'chuyuantable_set', 'lowruyuantable_set', 'lowzhuyuantable_set', 'lowchuyuantable_set']:
            data[setField].sort(key=lambda x: x['datetime'])

        return Response(data)


class RuyuanTableViewSet(viewsets.ModelViewSet):
    queryset = RuyuanTable.objects.all()
    serializer_class = RuyuanTableSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = RuyuanTable.objects.all() # queryset.
        print(request.user.is_superuser)
        print(self)
        return make_to_excel(request.user.is_superuser, request.user.hospital_id, objects) #return
    

class ZhuyuanTableViewSet(viewsets.ModelViewSet):
    queryset = ZhuyuanTable.objects.all()
    serializer_class = ZhuyuanTableSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = ZhuyuanTable.objects.all() # queryset.
        return make_to_excel(request.user.is_superuser, request.user.hospital_id,  objects) #return

class ChuyuanTableViewSet(viewsets.ModelViewSet):
    queryset = ChuyuanTable.objects.all()
    serializer_class = ChuyuanTableSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = ChuyuanTable.objects.all() # queryset.
        return make_to_excel_light(request.user.is_superuser, request.user.hospital_id, objects) #return


#2024.1.15新增极低早产功能 byLiuw
class LowRuyuanTableViewSet(viewsets.ModelViewSet):
    queryset = LowRuyuanTable.objects.all()
    serializer_class = LowRuyuanTableSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = LowRuyuanTable.objects.all()  # queryset.
        return make_to_excel(request.user.is_superuser, request.user.hospital_id, objects)  # return


class LowZhuyuanTableViewSet(viewsets.ModelViewSet):
    queryset = LowZhuyuanTable.objects.all()
    serializer_class = LowZhuyuanTableSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = LowZhuyuanTable.objects.all()  # queryset.
        return make_to_excel(request.user.is_superuser, request.user.hospital_id, objects)  # return


class LowChuyuanTableViewSet(viewsets.ModelViewSet):
    queryset = LowChuyuanTable.objects.all()
    serializer_class = LowChuyuanTableSerializer

    @action(detail=False, methods=['get'])
    def download(self, request, pk=None):
        objects = LowChuyuanTable.objects.all()  # queryset.
        return make_to_excel(request.user.is_superuser, request.user.hospital_id, objects)  # return