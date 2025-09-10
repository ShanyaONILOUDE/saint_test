from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # page d'accueil propre
    path('saints/', views.saint_list, name="saint_list"),
    path('category/<str:category>/', views.saints_by_category, name='saints_by_category'),
    path('date/<int:month>/<int:day>/', views.saints_by_date, name='saints_by_day'),
    path('date/<int:month>/', views.saints_by_date, name='saints_by_month'),
    path('du-jour/', views.saint_du_jour, name='saint_du_jour'),
    path('calendrier/', views.calendrier_liturgique, name='calendrier'),
    path('login/', auth_views.LoginView.as_view(template_name='saints/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('signup/', views.signup, name='signup'),
    path('<slug:slug>/', views.saint_detail, name='saint_detail'),
]