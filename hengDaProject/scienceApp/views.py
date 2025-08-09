from django.shortcuts import render, HttpResponse


# Create your views here.
def science(request):
    # html = '<html><body><h1>首页</h1></body></html>'
    return render(request, 'science.html')
