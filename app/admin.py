from django.contrib import admin
from .models import Topping
from .models import Proveedor
from .models import Pizza

#Registramos los modelos aquí.
admin.site.register(Pizza)
admin.site.register(Topping)
admin.site.register(Proveedor)


# Register your models here.
