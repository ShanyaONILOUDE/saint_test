from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Saint, Comment
from .forms import CommentForm
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
from collections import defaultdict
from django.db.models import Q
from datetime import datetime

# === VUES PRIVÉES (connexion requise) ===

@login_required(login_url='login')
def saint_list(request):
    query = request.GET.get('q', '').strip()
    category_filter = request.GET.get('category', '').strip()
    date_str = request.GET.get('date', '').strip()
    saints = Saint.objects.all()
    
    if query:
        saints = saints.filter(Q(name__icontains=query) | Q(biography__icontains=query))
    if category_filter:
        saints = saints.filter(category=category_filter)
    date_display = None
    if date_str:
        try:
            d = datetime.strptime(date_str, '%Y-%m-%d').date()
            saints = saints.filter(feast_date__month=d.month, feast_date__day=d.day)
            date_display = d.strftime('%d %B')
        except ValueError:
            date_display = None
    categories = Saint.objects.values_list('category', flat=True).distinct()
    context = {
        'saints': saints,
        'query': query,
        'category_filter': category_filter,
        'date_str': date_str,
        'date_display': date_display,
        'categories': categories,
    }
    return render(request, 'saints/saint_list.html', context)

@login_required(login_url='login')
def saints_by_date(request, month=None, day=None):
    if month and day:
        saints = Saint.objects.filter(feast_date__month=month, feast_date__day=day)
    elif month:
        saints = Saint.objects.filter(feast_date__month=month)
    else:
        saints = Saint.objects.all().order_by('feast_date')
    return render(request, 'saints/saints_by_date.html', {'saints': saints, 'month': month, 'day': day})

@login_required(login_url='login')
def saints_by_category(request, category):
    saints = Saint.objects.filter(category=category)
    return render(request, 'saints/saints_by_category.html', {'saints': saints, 'category': category})

@login_required(login_url='login')
def saint_du_jour(request):
    today = timezone.now().date()
    saints_today = Saint.objects.filter(
        feast_date__month=today.month,
        feast_date__day=today.day
    )
    return render(request, "saints/saint_du_jour.html", {"saints": saints_today, "today": today})

@login_required(login_url='login')
def calendrier_liturgique(request):
    saints = Saint.objects.all().order_by("feast_date__month", "feast_date__day")
    calendrier = defaultdict(list)
    for saint in saints:
        mois_num = saint.feast_date.month
        calendrier[mois_num].append(saint)
    mois_noms = {
        1: "Janvier", 2: "Février", 3: "Mars", 4: "Avril",
        5: "Mai", 6: "Juin", 7: "Juillet", 8: "Août",
        9: "Septembre", 10: "Octobre", 11: "Novembre", 12: "Décembre"
    }
    calendrier_trie = {mois_noms[mois]: saints for mois, saints in sorted(calendrier.items())}
    return render(request, "saints/calendrier.html", {"calendrier": calendrier_trie})

@login_required(login_url='login')
def saint_detail(request, slug):
    saint = get_object_or_404(Saint, slug=slug)
    comments = saint.comments.all().order_by('-created_at')
    if request.method == "POST":
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.saint = saint
                comment.user = request.user
                comment.save()
                return redirect('saint_detail', slug=saint.slug)
        else:
            return redirect('login')
    else:
        form = CommentForm()
    return render(request, 'saints/saint_detail.html', {'saint': saint, 'comments': comments, 'form': form})


# === VUES PUBLIQUES ===

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('login')  # après inscription
    else:
        form = UserCreationForm()
    return render(request, 'saints/signup.html', {'form': form})

def home(request):
    return render(request, 'saints/home.html')
