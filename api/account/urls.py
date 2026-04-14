from django.urls import include, path, re_path
from rest_framework import routers
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView)

from .views import (GroupViewSet, HospitalViewSet, PermissionViewSet,
                    UserViewSet)

router = routers.SimpleRouter()
router.register('hospitals', HospitalViewSet)
router.register('users', UserViewSet)
router.register('groups', GroupViewSet)
router.register('permissions', PermissionViewSet)

urlpatterns = [
    # 验证相关
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    re_path('^', include(router.urls)),
]
