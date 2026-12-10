from django.shortcuts import redirect, render
from django.utils.dateparse import parse_date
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
        course = request.POST.get('course', '').strip()
        start_date = parse_date(request.POST.get('date', ''))
        payment = request.POST.get('payment', '').strip()

        if not course or not start_date or not payment:
            return render(request, 'main/forma.html', {
                'error': 'Заполните название курса, дату начала и способ оплаты.'
            })

        Application.objects.create(
            user_name=request.session.get('login') or request.COOKIES.get('login', 'Пользователь'),
            course=course,
            start_date=start_date,
            payment=payment,
        )
        return redirect('zayavka')
    return render(request, 'main/forma.html')

def zayavka(request):
    user_name = request.session.get('login') or request.COOKIES.get('login')
    applications = Application.objects.filter(user_name=user_name) if user_name else Application.objects.none()
    return render(request, 'main/zayavka.html', {'applications': applications})

def avtoriz(request):
    return render (request, 'main/avtoriz.html')

