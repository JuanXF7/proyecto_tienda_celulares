from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    ProductViewSet,
    ProviderViewSet,
    StoreViewSet,
    home,
    login_view
)

router = DefaultRouter()

router.register(r'products', ProductViewSet)
router.register(r'providers', ProviderViewSet)
router.register(r'stores', StoreViewSet)

urlpatterns = [

    path('', home, name='home'),

    path('login/', login_view, name='login'),

    path('api/', include(router.urls)),
]