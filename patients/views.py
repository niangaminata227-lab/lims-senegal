from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import Patient


def page_login(request):
    if request.user.is_authenticated:
        return redirect('accueil')
    if request.method == 'POST':
        user = authenticate(request,
            username=request.POST.get('username'),
            password=request.POST.get('password'))
        if user:
            login(request, user)
            return redirect('accueil')
        messages.error(request, "Identifiant ou mot de passe incorrect.")
    return render(request, 'patients/login.html')


def page_logout(request):
    logout(request)
    return redirect('login')


@login_required(login_url='/login/')
def accueil(request):
    total = Patient.objects.count()
    patients_recents = Patient.objects.all()[:5]
    return render(request, 'patients/accueil.html', {
        'total': total,
        'patients_recents': patients_recents,
        'today': timezone.now(),
    })


@login_required(login_url='/login/')
def liste_patients(request):
    q = request.GET.get('q', '')
    patients = Patient.objects.all()
    if q:
        patients = patients.filter(
            Q(nom__icontains=q) |
            Q(prenom__icontains=q) |
            Q(numero_dossier__icontains=q)
        )
    return render(request, 'patients/liste.html', {
        'patients': patients,
        'q': q,
    })


@login_required(login_url='/login/')
def ajouter_patient(request):
    if request.method == 'POST':
        from datetime import datetime
        Patient.objects.create(
            nom=request.POST.get('nom'),
            prenom=request.POST.get('prenom'),
            date_naissance=request.POST.get('date_naissance'),
            sexe=request.POST.get('sexe'),
            telephone=request.POST.get('telephone'),
            adresse=request.POST.get('adresse', ''),
            region=request.POST.get('region', 'Dakar'),
        )
        messages.success(request, "Patient enregistré avec succès !")
        return redirect('liste_patients')
    return render(request, 'patients/form.html')


@login_required(login_url='/login/')
def detail_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/detail.html', {'patient': patient})