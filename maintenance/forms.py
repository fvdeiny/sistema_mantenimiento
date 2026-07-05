from django import forms
from .models import OrdenTrabajo

# Formulario para que cualquier operador reporte una falla (Creación de OT)
class ReportarFallaForm(forms.ModelForm):
    class Meta:
        model = OrdenTrabajo
        # Al crear la orden, solo exponemos el equipo y el detalle de la falla     
        fields = ['equipo', 'descripcion_falla', 'prioridad']
        widgets = {
            'equipo': forms.Select(attrs={'class': 'form-select'}),
            'descripcion_falla': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describa el comportamiento inusual o la falla del equipo...'}),
            'prioridad': forms.Select(attrs={'class': 'form-select'}),
        }
        
        # Formulario para que el Técnico asignado actualice el estado y cierre la orden
class ActualizarOrdenForm(forms.ModelForm):
    class Meta:
        model = OrdenTrabajo
        # El técnico puede cambiar el estado y debe añadir sus comentarios
        fields = ['estado', 'comentarios_tecnicos']
        widgets = {
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'comentarios_tecnicos': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Escriba el diagnóstico técnico, reparaciones efectuadas o repuestos utilizados...'}),
        }
