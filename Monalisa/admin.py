from django.contrib import admin
import Monalisa

# Register your models here.

admin.site.register(Monalisa.models.Category)
admin.site.register(Monalisa.models.Product)
admin.site.register(Monalisa.models.CartItem)

