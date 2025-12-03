from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Curso, Alumno


@login_required
def listar_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'cursos/listar_cursos.html', {'cursos': cursos})

@login_required
def crear_curso(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST['descripcion']
        fecha_inicio = request.POST['fecha_inicio']
        fecha_termino = request.POST['fecha_termino']

        Curso.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            fecha_inicio=fecha_inicio,
            fecha_termino=fecha_termino
        )

        return redirect('listar_cursos')

    return render(request, 'cursos/crear_curso.html')

@login_required
def eliminar_curso(request, id):
    try:
        curso = Curso.objects.get(id=id)
        curso.delete()
    except Curso.DoesNotExist:
        pass

    return redirect('listar_cursos')


@login_required
def editar_curso(request, id):
    curso = get_object_or_404(Curso, id=id)

    if request.method == 'POST':
        curso.nombre = request.POST['nombre']
        curso.descripcion = request.POST['descripcion']
        curso.save()
        return redirect('listar_cursos')

    return render(request, 'cursos/editar_curso.html', {'curso': curso})


@login_required
def eliminar_curso(request, id):
    curso = get_object_or_404(Curso, id=id)
    curso.delete()
    return redirect('listar_cursos')


@login_required
def listar_alumnos(request):
    alumnos = Alumno.objects.all()
    return render(request, 'alumnos/listar_alumnos.html', {'alumnos': alumnos})


@login_required
def crear_alumno(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        curso_id = request.POST['curso']
        Alumno.objects.create(nombre=nombre, apellido=apellido, curso_id=curso_id)
        return redirect('listar_alumnos')

    cursos = Curso.objects.all()
    return render(request, 'alumnos/crear_alumno.html', {'cursos': cursos})


@login_required
def eliminar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    alumno.delete()
    return redirect('listar_alumnos')

@login_required
def crear_alumno(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        rut = request.POST['rut']
        curso_id = request.POST['curso']

        Alumno.objects.create(nombre=nombre, rut=rut, curso_id=curso_id)
        return redirect('listar_alumnos')

    cursos = Curso.objects.all()
    return render(request, 'alumnos/crear_alumno.html', {'cursos': cursos})

@login_required
def reportes(request):
    cursos = Curso.objects.all()

    labels = []
    data = []

    for curso in cursos:
        labels.append(curso.nombre)
        data.append(curso.alumnos.count())  

    return render(request, "reportes/reportes.html", {
        "labels": labels,
        "data": data
    })


from django.http import HttpResponse

@login_required
def reporte_pdf(request):
    return HttpResponse("PDF próximamente master..")
