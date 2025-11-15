from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('client/', views.client, name='client'),
    path('invoices/', views.invoices, name='invoices'),
    path('login/', views.login_page, name='login'),

    # path("login/", views.admin_login, name="login"),
    path("signup/", views.signup_page, name="signup"),
    path("home/", views.admin_home, name="admin_home"),
    path("logout/", views.admin_logout, name="admin_logout"),
 
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("home/", views.home_view, name="home"),

    path('create/', views.create_invoice, name='invoice_create'),
    path('save-progress/', views.save_invoice_progress, name='save_invoice_progress'),
    path('success/<int:invoice_id>/', views.invoice_success, name='invoice_success'),

    path('invoices/delete/<int:invoice_id>/', views.delete_invoice, name='delete_invoice'),
    path('invoice/success/<int:invoice_id>/', views.invoice_success, name='invoice_success'),
    path('delete-all/', views.delete_all_invoices, name='delete_all_invoices'),

  


    path('client/', views.create_party_item, name='create_party'),
    path('client/success/', views.party_success, name='party_success'),
]