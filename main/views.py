from django.shortcuts import redirect, render
from .models import Application

def regist(request):
    return render (request, 'main/regist.html')

def adminka(request):
    if request.method == 'POST':
        application_id = request.POST.get('application_id')
        status = request.POST.get('status')
        application = Application.objects.filter(id=application_id).first()
        if application and status in Application.Status.values:
            application.status = status
            application.save(update_fields=['status'])
        return redirect('adminka')

    applications = Application.objects.select_related().all()
    return render(request, 'main/adminka.html', {'applications': applications})

def forma(request):
    if request.method == 'POST':
        Application.objects.create(
            user_name=request.session.get('login', 'Пользователь'),
            course=request.POST.get('course', ''),
            start_date=request.POST.get('date'),
            payment=request.POST.get('payment', ''),
        )
        return redirect('zayavka')
    return render(request, 'main/forma.html')

def zayavka(request):
    user_name = request.session.get('login')
    applications = Application.objects.filter(user_name=user_name) if user_name else Application.objects.none()
    return render(request, 'main/zayavka.html', {'applications': applications})

def avtoriz(request):
    return render (request, 'main/avtoriz.html')

