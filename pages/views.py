from django.shortcuts import render
from django.views.generic import TemplateView


# Create your views here.

class homapageviewpage(TemplateView):
    template_name = 'homepage.html'

class abboutpageview(TemplateView):
    template_name = 'about.html'

class ownerpageview(TemplateView):
    template_name = 'owner.html'