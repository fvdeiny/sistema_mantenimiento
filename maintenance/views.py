from django.shortcuts import render, redirect, get_object_or_404
from .models import OrdenTrabajo
from .forms import ReportarFallaForm, ActualizarOrdenForm
from django.core.exceptions import ValidationError

# 1. Vista para listar todas las órdenes de trabajo en planta
def lista_ordenes(request):
    # Traemos las órdenes ordenadas por prioridad y fecha de creación
    ordenes = OrdenTrabajo.objects.all().order_by('-prioridad', '-fecha_creacion')
    return render(request, 'maintenance/lista_ordenes.html', {'ordenes': ordenes})

# 2. Vista para registrar un nuevo reporte de falla
def reportar_falla(request):
    if request.method == 'POST':
        form = ReportarFallaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_ordenes')
    else:
        form = ReportarFallaForm()
    return render(request, 'maintenance/reportar_falla.html', {'form': form})

# 3. Vista para que el técnico gestione y cierre la orden
def gestionar_orden(request, pk):
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    error_validacion = None
    
    if request.method == 'POST':
        form = ActualizarOrdenForm(request.POST, instance=orden)
        if form.is_valid():
            try:
                # Forzamos a Django a ejecutar el método clean() del modelo
                orden_instancia = form.save(commit=False)
                orden_instancia.clean()
                orden_instancia.save()
                return redirect('lista_ordenes')
            except ValidationError as e:
                # Capturamos la regla de negocio si falta el diagnóstico técnico
                error_validacion = e.message_dict.get('comentarios_tecnicos', ["Error de validación"])[0]
    else:
        form = ActualizarOrdenForm(instance=orden)
        
    return render(request, 'maintenance/gestionar_orden.html', {
        'form': form, 
        'orden': orden,
        'error_validacion': error_validacion
    })
    
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import OrdenTrabajoSerializer

@api_view(['GET'])
def api_lista_ordenes(request):
    """
    Endpoint para consultar todas las Órdenes de Trabajo desde sistemas externos
    """
    ordenes = OrdenTrabajo.objects.all().order_by('-fecha_creacion')
    # Pasamos el queryset al serializador (many=True porque son varios registros)
    serializer = OrdenTrabajoSerializer(ordenes, many=True)
    return Response(serializer.data)