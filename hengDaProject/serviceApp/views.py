from django.shortcuts import get_object_or_404
from django.http import StreamingHttpResponse, HttpResponse
from django.shortcuts import render

import os

# from lxml.html._diffcommand import read_file

from serviceApp.models import Doc


def read_file(filepath, batch_size=512):
    with open(filepath, 'rb') as f:
        while True:
            data = f.read(batch_size)
            if not data:
                break
            yield data


def getDoc(request, id):
    doc = get_object_or_404(Doc, id=id)
    update_to, filename = str(doc.file).split('/')
    filepath = '%s/media/%s/%s' % (os.getcwd(), update_to, filename)
    response = StreamingHttpResponse(read_file(filepath, 512))
    response['Content-Type'] = 'application/octet-stream'
    response['Content-Disposition'] = 'attachment;filename="{}"'.format(
        filename)
    return response


def download(request):
    return render(request,"DocList.html")


def platform(request):
    html = '<html><body><h1>功能正在开发中，敬请期待！</h1></body></html>'
    return HttpResponse(html)