from  rest_framework import serializers
from .models import OrdenTrabajo


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    # Traemos el nombre del equipo y el texto del estado para que el JSON sea legible
    equipo_nombre = serializers.CharField(source='equipo.nombre', read_only=True)
    estado_display = serializers.CharField(source='get_estado_display', read_only=True)

    class Meta:
        model = OrdenTrabajo
        # Campos que expondremos en el JSON de la API
        fields = [
            'id', 'equipo', 'equipo_nombre', 'descripcion_falla', 
            'prioridad', 'estado', 'estado_display', 'comentarios_tecnicos', 'fecha_creacion'
        ]