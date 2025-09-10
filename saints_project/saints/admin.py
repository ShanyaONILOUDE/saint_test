from django.contrib import admin

# Register your models here.
from .models import Saint

@admin.register(Saint)
class SaintAdmin(admin.ModelAdmin):
    list_display = ("name", "feast_date")  # colonnes affichées dans l’admin
    search_fields = ("name", "biography") # champ de recherche