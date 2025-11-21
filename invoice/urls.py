from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('client/', views.client, name='client'),
    path('invoices/', views.invoices, name='invoices'),
    path('login/', views.login_page, name='login'),

    path("signup/", views.signup_page, name="signup"),
    path("home/", views.admin_home, name="admin_home"),
    path("logout/", views.admin_logout, name="admin_logout"),
 
    path("logout/", views.logout_view, name="logout"),
    path("home/", views.home_view, name="home"),
    path("send-invoice-mail/", views.send_invoice_mail, name="send_invoice_mail"),

    path('create/', views.create_invoice, name='invoice_create'),
    path('save-progress/', views.save_invoice_progress, name='save_invoice_progress'),
    path('success/<int:invoice_id>/', views.invoice_success, name='invoice_success'),

    path('success/<int:id>/', views.invoice_success, name='invoice_success'),
    path('invoice/delete/<int:id>/', views.delete_invoice, name='delete_invoice'),

    path('client/', views.create_party_item, name='create_party'),
    path('client/success/', views.party_success, name='party_success'),
  
]