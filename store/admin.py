from django.contrib import admin

from .models import (
    Product,
    Provider,
    Store
)

admin.site.register(Product)
admin.site.register(Provider)
admin.site.register(Store)