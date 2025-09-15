from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PrismViewSet, compute_on_the_fly

router = DefaultRouter()
router.register(r'prisms', PrismViewSet)

urlpatterns = [
    path('', include(router.urls)),
    # Back-compat route used by the frontend
    path('prisms/compute/', compute_on_the_fly, name='compute_on_the_fly_legacy'),
    # Short alias
    path('compute/', compute_on_the_fly, name='compute_on_the_fly'),
]


