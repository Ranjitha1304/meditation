from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('therapy/', views.therapy, name="therapy"),

    path('therapy/individual/', views.individual_therapy, name='individual_therapy'),
    path('therapy/couple/', views.couple_therapy, name='couple_therapy'),
    # path('therapy/family/', views.family_therapy, name='family_therapy'),
    path('therapy/group/', views.group_therapy, name='group_therapy'),
    path('therapy/online/', views.online_therapy, name='online_therapy'),


    path("therapy/family-therapy/", views.family_therapy_view, name="family_therapy"),
    path("therapy-form/", views.therapy_form_view, name="therapy_form"),

    path('trial',views.trial_view, name='trial'),

    path('payment',views.payment_view, name='payment'),

    path('about/', views.about, name="about"),
    path('meditation/', views.meditation, name="meditation"),


    path("auth/", views.login_register_view, name="login_register"),

    path('login/', views.login_register_view, name="login"),
    
    path('search/', views.search, name="search"),

    path('contact/', views.contact_view, name='contact'),
]
