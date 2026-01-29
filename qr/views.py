from django.shortcuts import render

def qr_page(request):
    return render(request, "qr_page.html")