from django.shortcuts import render

def homePage(request):
    return render(request, 'webpage/home.html')


def tryit(request):
    return render(request,'webpage/try.html')
