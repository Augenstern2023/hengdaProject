from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def recruit(request):
    html = '<html><body>加入恒达</body></html>'
    return HttpResponse(html)


def contact(request):
    html = '<html><body>欢迎咨询</body></html>'
    return HttpResponse(html)