from django.shortcuts import render, redirect
from .forms import TherapyForm

def home(request):
    return render(request, 'mainapp/home.html')

def therapy(request):
    return render(request, 'mainapp/therapy.html')




def individual_therapy(request):
    return render(request, 'mainapp/individual_therapy.html')

def couple_therapy(request):
    return render(request, 'mainapp/couple_therapy.html')

# def family_therapy(request):
#     return render(request, 'mainapp/family_therapy.html')

def group_therapy(request):
    return render(request, 'mainapp/group_therapy.html')

def online_therapy(request):
    return render(request, 'mainapp/online_therapy.html')

def family_therapy_view(request):
    return render(request, "mainapp/family_therapy.html")

# def therapy_form_view(request):
#     return render(request, "mainapp/therapy_form.html")

from django.urls import reverse

def therapy_form_view(request):
    submitted = False
    form = TherapyForm()

    if request.method == "POST":
        form = TherapyForm(request.POST)
        if form.is_valid():
            therapy_days = form.cleaned_data['therapy_days']
            request.session['therapy_days'] = therapy_days  # store in session
            submitted = True

    return render(request, "mainapp/therapy_form.html", {
        "form": form,
        "submitted": submitted
    })


def payment_view(request):
    therapy_days = int(request.session.get('therapy_days', 1))  # default 1 if not set
    fee_per_session = 2500
    vehicle_fee = 1500
    counselling_fee = 4500

        # Convert therapy_days safely to int
    try:
        no_of_days = int(therapy_days)
    except (TypeError, ValueError):
        no_of_days = 0

    session_total = no_of_days * fee_per_session
    total = session_total + vehicle_fee + counselling_fee

    return render(request, "mainapp/payment.html", {
        "no_of_days": no_of_days,
        "fee_per_session": fee_per_session,
        "session_total": session_total,
        "vehicle_fee": vehicle_fee,
        "counselling_fee": counselling_fee,
        "total": total
    })


def trial_view(request):
    return render(request, "mainapp/trial.html")

def about(request):
    return render(request, 'mainapp/about.html')

def meditation(request):
    return render(request, 'mainapp/meditation.html')


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

def login_register_view(request):
    if request.method == "POST":
        if "login" in request.POST:  # Login form submitted
            username = request.POST.get("username")
            password = request.POST.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("home")  # Redirect to homepage
            else:
                messages.error(request, "Invalid username or password.")

        elif "register" in request.POST:  # Register form submitted
            username = request.POST.get("username")
            password = request.POST.get("password")
            confirm_password = request.POST.get("confirm_password")

            if password != confirm_password:
                messages.error(request, "Passwords do not match.")
            elif User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken.")
            else:
                User.objects.create_user(username=username, password=password)
                messages.success(request, "Registration successful! You can now login.")

    return render(request, "mainapp/login.html")

# Simple dynamic search
def search(request):
    query = request.GET.get("q", "").lower()
    if query == "therapy":
        return redirect("therapy")
    elif query == "meditation":
        return redirect("meditation")
    elif query == "about":
        return redirect("about")
    elif query == "contact":
        return redirect("contact")
       
    messages.error(request, f'No results found for "{query}".')
    return redirect(request.META.get("HTTP_REFERER", "home"))



from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import ContactForm

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            mobile = form.cleaned_data['mobile']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            subject = f"New Contact from {name}"
            full_message = f"""
            Name: {name}
            Mobile: {mobile}
            Email: {email}
            Message: {message}
            """

            # Send mail to admin
            send_mail(subject, full_message, settings.DEFAULT_FROM_EMAIL, [settings.ADMIN_EMAIL])

            messages.success(request, "Thanks for reaching us, we will contact you soon.")
            return redirect('contact')  # reload to clear form
    else:
        form = ContactForm()
    return render(request, "mainapp/contact.html", {"form": form})
