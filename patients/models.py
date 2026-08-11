from django.db import models
import random, string
from django.utils import timezone

def generer_numero():
    annee = timezone.now().year
    chiffres = ''.join(random.choices(string.digits, k=4))
    return f"LMS-{annee}-{chiffres}"

class Patient(models.Model):
    SEXE = [('M','Masculin'),('F','Féminin')]
    numero_dossier = models.CharField(max_length=20, unique=True, default=generer_numero)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    sexe = models.CharField(max_length=1, choices=SEXE)
    telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=200, blank=True)
    region = models.CharField(max_length=100, default='Dakar')
    date_inscription = models.DateTimeField(auto_now_add=True)

    def age(self):
        from datetime import date
        today = date.today()
        b = self.date_naissance
        return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.numero_dossier})"

    class Meta:
        ordering = ['-date_inscription']