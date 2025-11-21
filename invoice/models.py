from django.db import models
class Navbar(models.Model):
    site_name = models.CharField(max_length=100, default="VETRI IT SYSTEMS")
    subtitle = models.CharField(max_length=100, default="-Invoice Generator-")
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)
    bg_color = models.CharField(max_length=20, default="#0b0f6d") 
    text_color = models.CharField(max_length=20, default="#ffffff")

    # navigation links
    home = models.CharField(max_length=100, default="Home")
    client = models.CharField(max_length=100, default="Client")
    invoices = models.CharField(max_length=100, default="Invoices")
    login = models.CharField(max_length=100, default="Login")
    signup = models.CharField(max_length=100, default="Sign Up")

    def __str__(self):
        return self.site_name

# myapp/models.py
from django.db import models
class Generator(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=200, blank=True, null=True)
    button_text = models.CharField(max_length=50, default="Generate Now")
    image = models.ImageField(upload_to="generator_images/")

    def __str__(self):
        return self.title


# myapp/models.py
from django.db import models
class InfoBox(models.Model):
    icon = models.CharField(max_length=10, default="+")  
    title = models.CharField(max_length=100)            
    subtitle = models.CharField(max_length=200, blank=True, null=True) 

    def __str__(self):
        return self.title


# myapp/models.py
from django.db import models
class InfoContainer(models.Model):
    image = models.ImageField(upload_to='container_images/')
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.title




# client/models.py
from django.db import models
class FeatureBox(models.Model):
    icon = models.CharField(max_length=10, default="+")  
    title = models.CharField(max_length=100)             
    subtitle = models.CharField(max_length=200, blank=True, null=True)  

    def __str__(self):
        return self.title


# client/models.py
from django.db import models
class ProductBox(models.Model):
    image = models.ImageField(upload_to='product_images/')
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.title


# login
from django.db import models
from django.contrib.auth.models import User
class AdminLoginPage(models.Model):
    logo = models.ImageField(upload_to='admin_login/', blank=True, null=True)
    company_name = models.CharField(max_length=150, default="VETRI IT SYSTEMS")
    subtitle = models.CharField(max_length=150, default="-Invoice Generator-")
    hero_title = models.CharField(max_length=200, default="Hello, Welcome Back!")
    hero_subtitle = models.CharField(max_length=200, default="Login to continue")
    side_image = models.ImageField(upload_to='admin_login/', blank=True, null=True)
    bg_color = models.CharField(max_length=20, default="#eaf8f0")

    def __str__(self):
        return self.company_name


# signup
from django.db import models
class AuthPageSetup(models.Model):
    company_title = models.CharField(max_length=100, default="My Invoice App")
    subtitle = models.CharField(max_length=150, default="Invoicing made simple")
    side_image = models.ImageField(upload_to='auth_images/', blank=True, null=True)
    bg_color = models.CharField(max_length=20, default="#e8fff3")

    def __str__(self):
        return self.company_title


# invoice
from django.db import models
class ServiceBox(models.Model):
    image = models.ImageField(upload_to='service_images/')
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.title





# .........details............

import random
import string
from django.db import models
from django.utils import timezone

# ===== Helper: Random invoice number =====
def random_invoice_number():
    prefix = "INV"
    suffix = ''.join(random.choices(string.digits, k=5))
    return f"{prefix}-{suffix}"

# ===== Company =====
class Company(models.Model):
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)
    city_state = models.CharField(max_length=255, blank=True)
    country = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

# ===== Client =====
class Client(models.Model):
    name = models.CharField(max_length=255)
    company = models.CharField(max_length=255, blank=True)
    address = models.TextField(blank=True)
    city_state = models.CharField(max_length=255, blank=True)
    country = models.CharField(max_length=100, blank=True)
    email = models.EmailField(max_length=255, blank=True, null=True)   

    def __str__(self):
        return self.name

# ===== Invoice =====
class Invoice(models.Model):
    invoice_number = models.CharField(max_length=50, unique=True, default=random_invoice_number)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, null=True, blank=True)
    invoice_date = models.DateField(default=timezone.now)
    due_date = models.DateField(blank=True, null=True)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    amount_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    amount_due = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    terms = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.invoice_number} - {self.client.name if self.client else 'No Client'}"

# ===== Invoice Line Items =====
class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, related_name='items', on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        self.amount = self.quantity * self.rate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.description

# ===== Payment Info =====
class PaymentInfo(models.Model):
    invoice = models.OneToOneField(Invoice, related_name='payment_info', on_delete=models.CASCADE)
    account_number = models.CharField(max_length=100, blank=True)
    account_name = models.CharField(max_length=255, blank=True)
    ifsc_code = models.CharField(max_length=50, blank=True)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)

    def __str__(self):
        return f"Payment Info for {self.invoice.invoice_number}"





# ............new-client.............


from django.db import models

class PartyItem(models.Model):
    name = models.CharField(max_length=200, default='Unknown')
    email = models.EmailField(default='example@example.com')
    secondary_email = models.EmailField(blank=True, null=True)
    door_no = models.TextField(default='Not Provided')
    city = models.CharField(max_length=100, default='Unknown')
    country = models.CharField(max_length=100, default='Unknown')
    contact_no = models.CharField(max_length=20, default='0000000000')
    total_billed = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    def __str__(self):
        return self.name


