from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import ProfileUpdateForm
import re

def sanitize_html(html_input):
    if not html_input:
        return ""
    
    pattern_remove_content = re.compile(
        r'<(script|style|iframe|object|embed|applet|meta|link)[^>]*>.*?</\1>', 
        flags=re.IGNORECASE | re.DOTALL
    )
    clean_text = pattern_remove_content.sub('', html_input)
    
    pattern_remove_tags = re.compile(
        r'</?(script|style|iframe|object|embed|applet|meta|link)\b[^>]*>', 
        flags=re.IGNORECASE
    )
    clean_text = pattern_remove_tags.sub('', clean_text)
    
    pattern_events = re.compile(r'\bon[a-z]+\s*=\s*(["\']).*?\1', flags=re.IGNORECASE)
    clean_text = pattern_events.sub('', clean_text)
    
    pattern_js_protocol = re.compile(r'javascript\s*:', flags=re.IGNORECASE)
    clean_text = pattern_js_protocol.sub('blocked:', clean_text)

    return clean_text

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'notely/register.html')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'notely/register.html')
        user = User.objects.create_user(username=username, password=password1)
        login(request, user)
        return redirect('notely:profile')
    return render(request, 'notely/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('notely:index')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'notely/login.html')

def logout_view(request):
    logout(request)
    return redirect('notely:login')

from .models import Note

@login_required(login_url='notely:login')
def index(request):
    query = request.GET.get("q", "")
    notes = Note.objects.filter(owner=request.user)

    if query:
        notes = notes.filter(title__icontains=query) | notes.filter(content__icontains=query)

    notes = notes.order_by("-updated_at")

    from collections import OrderedDict
    from django.utils.timezone import localtime

    notes_by_date = OrderedDict()
    for note in notes:
        date = localtime(note.updated_at).date()
        if date not in notes_by_date:
            notes_by_date[date] = []
        notes_by_date[date].append(note)

    context = {"notes_by_date": notes_by_date, "query": query}
    return render(request, "notely/index.html", context)

@login_required(login_url='notely:login')
def note_detail(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)
    return render(request, "notely/note_detail.html", {"note": note})

@login_required(login_url='notely:login')
def create_note(request):
    if request.method == "POST":
        title = request.POST.get("title", "")
        content = request.POST.get("content", "")
        
        content = sanitize_html(content)

        note = Note.objects.create(title=title, content=content, owner=request.user)

        return redirect("notely:index")

    return render(request, "notely/partials/note_form.html")
    

@login_required(login_url='notely:login')
def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)
    if request.method == "POST":
        note.delete()
        messages.success(request, f'Note "{note.title}" has been deleted.')
        return redirect("notely:index")
    return redirect("notely:note_detail", note_id=note.id)

def toggle_theme(request):
    current = request.session.get("theme", "light")
    new_theme = "dark" if current == "light" else "light"
    request.session["theme"] = new_theme
    return JsonResponse({"theme": new_theme})

@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('notely:profile')
        else:
            # Form has errors, re-render with error messages
            return render(request, 'notely/profile.html', {'form': form})
    else:
        form = ProfileUpdateForm(instance=request.user.profile)
    return render(request, 'notely/profile.html', {'form': form})