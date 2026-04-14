from django.urls import include, re_path
from rest_framework import routers

from .views import (CaseViewSet, ChuyuanTableViewSet, RuyuanTableViewSet,
                    ZhuyuanTableViewSet, LowRuyuanTableViewSet, LowZhuyuanTableViewSet, LowChuyuanTableViewSet)

router = routers.SimpleRouter()
router.register('cases', CaseViewSet)
router.register('ruyuan', RuyuanTableViewSet)
router.register('zhuyuan', ZhuyuanTableViewSet)
router.register('chuyuan', ChuyuanTableViewSet)
#新增极低早产 2024.1.15byLiuw
router.register('lowruyuan', LowRuyuanTableViewSet)
router.register('lowzhuyuan', LowZhuyuanTableViewSet)
router.register('lowchuyuan', LowChuyuanTableViewSet)
urlpatterns = [
    re_path('^', include(router.urls)),
]