from django.shortcuts import render, get_object_or_404
from .models import Pregunta, Opcion

def index(request):
    # 5 más recientes por fecha de publicación
    latest_question_list = Pregunta.objects.order_by('-pub_date')[:5]
    return render(request, 'encuesta/index.html', {
        'latest_question_list': latest_question_list
    })

def detalle(request, pregunta_id):
    # Muestra una pregunta y sus opciones
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    return render(request, 'encuesta/detalle.html', {
        'pregunta': pregunta
    })

def votar(request, pregunta_id):
    # Procesa el voto enviado por POST
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)

    opcion_id = request.POST.get('opcion')  # name="opcion" en el form
    if not opcion_id:
        return render(request, 'encuesta/detalle.html', {
            'pregunta': pregunta,
            'error': 'Debes seleccionar una opción.'
        })

    opcion = get_object_or_404(Opcion, pk=opcion_id, pregunta=pregunta)
    opcion.votos += 1
    opcion.save()

    return render(request, 'encuesta/resultados.html', {
        'pregunta': pregunta
    })
