from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from gestorCursos.models import Curso, Alumno
from .models import Perfil
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        user = User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        Perfil.objects.create(
            user=user,
            rol="normal"
        )

        return redirect('login')

    return render(request, 'register.html')


def home(request):
    return render(request, 'home.html')

def login_view(request):
    error = None
    if request.method == "POST":
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = "Usuario o contraseña incorrectos"
    return render(request, 'login.html', { "error": error })

@login_required
def dashboard(request):
    try:
        perfil = Perfil.objects.get(user=request.user)
    except Perfil.DoesNotExist:
        messages.error(request, "No tienes un perfil asignado. Contacta al administrador.")
        return redirect('login')

    if perfil.rol != "admin":
        messages.warning(request, "⚠ No tienes permisos para ver el panel de administración.")
        return redirect('reportes')

    total_usuarios = User.objects.count()
    total_cursos = Curso.objects.count()
    total_alumnos = Alumno.objects.count()

    return render(request, 'dashboard.html', {
        'total_usuarios': total_usuarios,
        'total_cursos': total_cursos,
        'total_alumnos': total_alumnos,
    })


@login_required
def listar_usuarios(request):
    usuarios = User.objects.all()
    return render(request, 'usuarios.html', {'usuarios': usuarios})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def reportes(request):
    return render(request, 'reportes/reportes.html')

@login_required
def configuracion(request):
    return render(request, 'configuracion.html')

@login_required
def eliminar_usuario(request, id):
    Perfil.objects.filter(user_id=id).delete()
    User.objects.filter(id=id).delete()
    messages.success(request, "🗑 Usuario eliminado correctamente")
    return redirect('usuarios')

@login_required
def crear_usuario(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        rol = request.POST['rol']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "❌ El nombre de usuario ya existe")
            return redirect('crear_usuario')

        user = User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        Perfil.objects.create(
            user=user,
            rol=rol
        )

        messages.success(request, "✅ Usuario creado correctamente")
        return redirect('usuarios')

    return render(request, 'usuarios/crear_usuario.html')


