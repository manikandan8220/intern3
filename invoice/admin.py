from django.contrib import admin
from .models import Navbar

@admin.register(Navbar)
class NavbarAdmin(admin.ModelAdmin):
    list_display = ("site_name", "subtitle")

# myapp/admin.py
from django.contrib import admin
from .models import Generator

@admin.register(Generator)
class GeneratorAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "button_text")


# myapp/admin.py
from django.contrib import admin
from .models import InfoBox

@admin.register(InfoBox)
class InfoBoxAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "subtitle")


# myapp/admin.py
from django.contrib import admin
from .models import InfoContainer

@admin.register(InfoContainer)
class InfoContainerAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "image")


# client/admin.py
from django.contrib import admin
from .models import FeatureBox

@admin.register(FeatureBox)
class FeatureBoxAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "subtitle")


# client/admin.py
from django.contrib import admin
from .models import ProductBox

@admin.register(ProductBox)
class ProductBoxAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "image")



#.... login.
from django.contrib import admin
from .models import AdminLoginPage

@admin.register(AdminLoginPage)
class AdminLoginPageAdmin(admin.ModelAdmin):
    list_display = ("company_name", "hero_title", "subtitle")


# signup
from django.contrib import admin
from .models import AuthPageSetup

@admin.register(AuthPageSetup)
class AuthPageSetupAdmin(admin.ModelAdmin):
    list_display = ("company_title", "subtitle", "bg_color")



# invoice
from django.contrib import admin
from .models import ServiceBox

@admin.register(ServiceBox)
class ServiceBoxAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "image")


# ..........new_client...............

from django.contrib import admin
from .models import PartyItem
from .forms import PartyItemForm

@admin.register(PartyItem)
class PartyItemAdmin(admin.ModelAdmin):
    form = PartyItemForm

    list_display = ('name', 'email', 'contact_no', 'total_billed')

    fieldsets = (
        ('New Client', {
            'fields': (
                ('name',),
                ('email',),
                ('secondary_email',),
                ('door_no',),
                ('city', 'country'),
                ('contact_no',),
                ('total_billed',),
            )
        }),
    )
