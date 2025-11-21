# myapp/views.py

from django.shortcuts import render
from .models import Navbar, Generator, InfoBox, InfoContainer
def home(request):
    navbar = Navbar.objects.first()
    generator = Generator.objects.first()
    info_boxes = InfoBox.objects.all()
    info_containers = InfoContainer.objects.all()

    context = {
        "navbar": navbar,
        "generator": generator,
        "info_boxes": info_boxes,
        "info_containers": info_containers,
    }
    return render(request, "invoice/home.html", context)


# ................client........


from django.shortcuts import render
from .models import Navbar, ProductBox,FeatureBox
def client(request):

    navbar = Navbar.objects.first()
    product_boxes = ProductBox.objects.all()
    feature_boxes = FeatureBox.objects.all()
    context = {
        "navbar": navbar,
        "product_boxes": product_boxes,
        "feature_boxes": feature_boxes,
    }
    return render(request, "invoice/client.html", context)
    

# ............invoice........


from django.shortcuts import render
from .models import Navbar, ServiceBox

def invoices(request):
    navbar = Navbar.objects.first()
    service_boxes = ServiceBox.objects.all()

    context = {
        "navbar": navbar,
        "service_boxes": service_boxes,  
    }
    return render(request, "invoice/invoices.html", context)


# .....................login..................


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import AdminLoginPage, Navbar, Generator, InfoBox, InfoContainer

# -----------------------
# Login View
# -----------------------
def admin_login(request):
    page = AdminLoginPage.objects.first()
    if request.user.is_authenticated:
        return redirect("home")

    error = None
    if request.method == "POST":
        username_or_email = request.POST.get("username")
        password = request.POST.get("password")

        # Login via username or email
        try:
            user_obj = User.objects.get(email=username_or_email)
            username = user_obj.username
        except User.DoesNotExist:
            username = username_or_email

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            error = "Invalid Username or Password"

    return render(request, "invoice/login.html", {"page": page, "error": error})

# -----------------------
# Signup View
# -----------------------
def signup_page(request):
    page = AdminLoginPage.objects.first()
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        if password != confirm:
            error = "Passwords do not match"
        elif User.objects.filter(username=username).exists():
            error = "Username already exists"
        elif User.objects.filter(email=email).exists():
            error = "Email already exists"
        else:
            User.objects.create_user(username=username, email=email, password=password)
            return redirect("login")

    return render(request, "invoice/signup.html", {"page": page, "error": error})

# -----------------------
# Home Page
# -----------------------
@login_required(login_url="login")
def admin_home(request):
    navbar = Navbar.objects.first()
    generator = Generator.objects.first()
    info_boxes = InfoBox.objects.all()
    info_containers = InfoContainer.objects.all()

    context = {
        "navbar": navbar,
        "generator": generator,
        "info_boxes": info_boxes,
        "info_containers": info_containers,
        "page": AdminLoginPage.objects.first(),
    }
    return render(request, "invoice/home.html", context)

# -----------------------
# Logout
# -----------------------
def admin_logout(request):
    logout(request)
    return redirect("login")


def login_page(request):
    navbar = Navbar.objects.first()
    return render(request, "invoice/login.html", {"navbar": navbar})





# .........login..............


def login_view(request):
    page = AuthPageSetup.objects.first()
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid email or password.")

    return render(request, "auth/login.html", {"page": page})


@login_required(login_url="login")
def home_view(request):
    page = AuthPageSetup.objects.first()
    return render(request, "auth/home.html", {"page": page, "user": request.user})


def logout_view(request):
    logout(request)
    return redirect("login")



# ....................details...................



from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.templatetags.static import static
from datetime import datetime
import json

from .models import Company, Client, Invoice, InvoiceItem, PaymentInfo, Navbar

# ---------- Helper ----------
def parse_date(value):
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except:
        return None


# ======================================================
# ✅ CREATE INVOICE
# ======================================================


@csrf_exempt
def create_invoice(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))

            required_fields = ["company_name", "client_name", "invoice_date", "due_date", "line_items"]
            for field in required_fields:
                if not data.get(field):
                    return JsonResponse({"status": "error", "message": f"Missing field: {field}"}, status=400)

            # ----- Company -----
            company, _ = Company.objects.get_or_create(
                name=data.get("company_name"),
                defaults={
                    "address": data.get("company_address", ""),
                    "city_state": data.get("company_city_state", ""),
                    "country": data.get("company_country", ""),
                }
            )


            

            # ----- Client -----
            client, _ = Client.objects.get_or_create(
                name=data.get("client_name"),
                defaults={
                    "company": data.get("client_company", ""),
                    "address": data.get("client_address", ""),
                    "city_state": data.get("client_city_state", ""),
                    "country": data.get("client_country", ""),
                }
            )

            # ----- Invoice -----
            invoice = Invoice.objects.create(
                company=company,
                client=client,
                invoice_date=parse_date(data.get("invoice_date")),
                due_date=parse_date(data.get("due_date")),
                subtotal=float(str(data.get("subtotal", "0")).replace("₹", "").replace(",", "")),
                tax_percent=float(data.get("tax_percent", 0)),
                total=float(str(data.get("total", "0")).replace("₹", "").replace(",", "")),
                amount_paid=float(data.get("amount_paid", 0)),
                amount_due=float(data.get("amount_due", 0)),
                notes=data.get("notes", ""),
                terms=data.get("terms", ""),
            )

            # ----- Line items -----
            for item in data.get("line_items", []):
                InvoiceItem.objects.create(
                    invoice=invoice,
                    description=item.get("description", ""),
                    quantity=item.get("qty", 1),
                    rate=item.get("rate", 0),
                )

            # ----- Payment Info -----
            pay = data.get("payment_info", {})
            if pay:
                PaymentInfo.objects.create(
                    invoice=invoice,
                    account_number=pay.get("account_number", ""),
                    account_name=pay.get("account_name", ""),
                    ifsc_code=pay.get("ifsc_code", ""),
                )

            # ✅ Redirect to success page after save
            return JsonResponse({
                "status": "success",
                "redirect_url": f"/success/{invoice.id}/"
            })

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)

    navbar = Navbar.objects.first()
    return render(request, "invoice/details.html", {"navbar": navbar})



# ---------- Auto-Save Invoice Progress ----------
@csrf_exempt
def save_invoice_progress(request):
    """Temporarily save progress (draft)."""
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))
            return JsonResponse({"status": "success", "message": "Progress saved"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)

    return HttpResponseBadRequest("Invalid request method")


# ======================================================
# ✅ SUCCESS PAGE — show created invoice
# ======================================================


def invoice_success(request, invoice_id):
    try:
        invoice = Invoice.objects.get(id=invoice_id)
    except Invoice.DoesNotExist:
        return HttpResponseBadRequest("Invoice not found")

    payment = PaymentInfo.objects.filter(invoice=invoice).first()
    items = InvoiceItem.objects.filter(invoice=invoice)
    navbar = Navbar.objects.first()

    logo_url = (
        invoice.company.logo.url
        if invoice.company and invoice.company.logo
        else static("invoice/sample_logo.png")
    )

    return render(request, "invoice/success.html", {
        "navbar": navbar,
        "invoice": invoice,
        "items": items,
        "payment": payment,
        "logo_url": logo_url,
    })


# ======================================================
# ✅ INVOICE LIST PAGE — show all saved invoices
# ======================================================

from django.shortcuts import render, redirect, get_object_or_404
from .models import Invoice, Navbar, ServiceBox


# --- Invoice List Page ---
def invoices(request):
    navbar = Navbar.objects.first()
    invoices = Invoice.objects.all().order_by('-invoice_date')
    service_boxes = ServiceBox.objects.all()

    context = {
        'navbar': navbar,
        'invoices': invoices,
        'service_boxes': service_boxes,
    }
    return render(request, 'invoice/invoices.html', context)


def delete_invoice(request, id):
    invoice = Invoice.objects.get(id=id)
    invoice.delete()
    return redirect('invoices')




# .....mail annupaaa..........


from django.http import JsonResponse
from django.core.mail import EmailMessage
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

@csrf_exempt
def send_invoice_mail(request):

    if request.method != "POST":
        print("FILES:", request.FILES)
        return JsonResponse({"message": "Invalid Request"})

    # ----- PDF FILE -----
    pdf_file = request.FILES.get("invoice_pdf")
    if not pdf_file:
        return JsonResponse({"message": "PDF Not Received!"})

    invoice_id = request.POST.get("invoice_id", "N/A")

    subject = f"Invoice #{invoice_id}"
    body = (
        "Dear Customer,\n\n"
        "Please find your invoice attached.\n\n"
        "Thank you!\n"
    )

    mail = EmailMessage(
        subject,
        body,
        settings.DEFAULT_FROM_EMAIL,      # FROM
        ["manigvts@gmail.com"],           # RECEIVER
    )

    # ----- ATTACH -----
    mail.attach("invoice.pdf", pdf_file.read(), "application/pdf")

    # ----- SEND -----
    try:
        mail.send()
        return JsonResponse({"message": "Mail Sent Successfully!"})
    except Exception as e:
        return JsonResponse({"message": f"Mail Error: {str(e)}"})











from django.shortcuts import render, redirect
from .forms import PartyItemForm

def create_party_item(request):
    if request.method == 'POST':
        form = PartyItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('party_success')
    else:
        form = PartyItemForm()
    return render(request, 'invoice/create_party.html', {'form': form})


def party_success(request):
    return render(request, 'invoice/success.html')
















# ...........signup............


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

def signup(request):
    if request.method == "POST":
        company_name = request.POST.get("company_name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Empty field check
        if not company_name or not email or not password:
            messages.error(request, "All fields are required!")
            return redirect("signup")

        # Email already exist check
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered! Please login.")
            return redirect("signup")

        # Create new user
        user = User.objects.create(
            username=email,
            first_name=company_name, 
            password=make_password(password)  
        )

        messages.success(request, "Account created successfully! Please login.")
        return redirect("login")

    return render(request, "signup.html")
