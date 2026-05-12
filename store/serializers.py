from rest_framework import serializers

from .models import (
    Product,
    Provider,
    Store
)


class ProviderSerializer(serializers.ModelSerializer):

    class Meta:
        model = Provider
        fields = '__all__'


class StoreSerializer(serializers.ModelSerializer):

    class Meta:
        model = Store
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):

    image = serializers.ImageField(required=True)

    class Meta:
        model = Product
        fields = '__all__'