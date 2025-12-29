from django.shortcuts import render
from .models import Berita

def home(request):
    berita = Berita.objects.all().order_by('-tanggal')[:3]
    return render(request, 'prodi/home.html', {'berita': berita})

def profile(request):
    return render(request, 'prodi/profile.html')

def berita(request):
    berita = Berita.objects.all().order_by('-tanggal')
    return render(request, 'prodi/berita.html', {'berita': berita})
