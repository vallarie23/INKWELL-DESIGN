from django.shortcuts import render


def home(request):
    return render(request, 'studio/home.html')


def work(request):
    return render(request, 'studio/work.html')


def testimonials(request):
    return render(request, 'studio/testimonials.html')
