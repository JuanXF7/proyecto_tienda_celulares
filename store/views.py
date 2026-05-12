from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import (
    MultiPartParser,
    FormParser
)

from django.shortcuts import render

from .models import (
    Product,
    Provider,
    Store
)

from .serializers import (
    ProductSerializer,
    ProviderSerializer,
    StoreSerializer
)


class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all().order_by('-id')

    serializer_class = ProductSerializer

    permission_classes = [IsAuthenticated]

    parser_classes = (
        MultiPartParser,
        FormParser
    )


class ProviderViewSet(viewsets.ModelViewSet):

    queryset = Provider.objects.all()

    serializer_class = ProviderSerializer

    permission_classes = [IsAuthenticated]


class StoreViewSet(viewsets.ModelViewSet):

    queryset = Store.objects.all()

    serializer_class = StoreSerializer

    permission_classes = [IsAuthenticated]


def home(request):

    products = Product.objects.all().order_by('-id')

    return render(request, 'index.html', {
        'products': products
    })


def login_view(request):
    return render(request, 'login.html')