from django.urls import path

from aboutApp.views import survey

urlpatterns = [
    path('survey/', survey, name='survey'),
]
