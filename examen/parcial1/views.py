from django.http import HttpResponse

def home(request):
    return HttpResponse("Este es el HOME")

def about(request):
    return HttpResponse("Este es el ABOUT")