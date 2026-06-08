from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, "index.html")

def dapo(request):
    return render(request, "amida.html")


def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, "contact.html")


def element(request):
    return render(request, "elements.html")


def post(request):
    return render(request, "post.html")

def service(request):
    return render(request, "service.html")

def singlePost(request):
    return render(request, "single-post.html")

