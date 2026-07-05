from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# 1. Activo/ equipo al que se le realiza el mantenimiento
class Equipo(models.Model):
    codigo = models.CharField(max_length=20, unique=True , primary_key= True)
    nombre  = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100, help_text= "Area o linea de produccion")
    fecha_instalacion = models.DateField(null= True , blank= True)

    def __str__(self):
        return f"{self.nombre} - {self.codigo}"
    
# 2. La Orden de Trabajo (OT)
class OrdenTrabajo(models.Model):
    # Definimos los estados posibles de una orden mediante tuplas (Estándar de Django)
    ESTADOS_CHOICES = [
        ('ABIERTA', 'Abierta / Pendiente'),
        ('PROGRESO', 'En Progreso'),
        ('PAUSADA', 'Pausada / Espera de Repuesto'),
        ('CERRADA', 'Cerrada / Finalizada'),
    ]

    PRIORIDAD_CHOICES = [
        ('BAJA', 'Baja'),
        ('MEDIA', 'Media'),
        ('ALTA', 'Alta'),
        ('CRITICA', 'Crítica (Línea Parada)'),
    ]

    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='ordenes')
    descripcion_falla = models.TextField(help_text="Detalle del problema reportado")
    prioridad = models.CharField(max_length=10, choices=PRIORIDAD_CHOICES, default='MEDIA')
    estado = models.CharField(max_length=10, choices=ESTADOS_CHOICES, default='ABIERTA')
    
    # Asignamos la orden a un usuario del sistema (Técnico) usando el modelo nativo de Django
    tecnico_asignado = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tareas')
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_cierre = models.DateTimeField(null=True, blank=True)
    comentarios_tecnicos = models.TextField(null=True, blank=True, help_text="Diagnóstico final del técnico")

    def __str__(self):
        return f"OT-{self.id} | {self.equipo.nombre} [{self.estado}]"

    # REGLA DE NEGOCIO (Validación de Backend):
    # No se puede cerrar una orden si el técnico no escribió sus comentarios de diagnóstico técnico.
    def clean(self):
        if self.estado == 'CERRADA' and not self.comentarios_tecnicos:
            raise ValidationError({
                'comentarios_tecnicos': "No es posible cerrar la Orden de Trabajo sin registrar un diagnóstico técnico."
            })