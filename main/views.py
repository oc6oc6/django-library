from django.shortcuts import render

def regist(request):
    return render (request, 'main/regist.html')

def adminka(request):
    return render (request, 'main/adminka.html')

def forma(request):
    return render (request, 'main/forma.html')

def zayavka(request):
    return render (request, 'main/zayavka.html')

def avtoriz(request):
    return render (request, 'main/avtoriz.html')

