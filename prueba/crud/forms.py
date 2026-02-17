from django import forms 
from .models import Libro
from django.utils import timezone

class LibroForm(forms.ModelForm):
    class Meta: 
        model = Libro
        fields = ['titulo', 'fecha_publicacion', 'resumen']
        widgets = {
            'fecha_publicacion' : forms.DateInput(attrs={'type':'date'}),
        }

    def clean_fecha_publicacion(self):
        fecha = self.cleaned_data.get('fecha_publicacion')
        if fecha and fecha > timezone.now().date():
            raise forms.ValidationError("La Fecha de publicacion no puede ser futura.")
        return fecha 