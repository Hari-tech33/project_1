from django.shortcuts import render

# Create your views here.
def contact(request):
    return render(request, 'contact.html')

def gallery(request):
    return render(request, 'gallery.html')