from django.shortcuts import render
from django.urls import reverse_lazy 
from django.http import Http404, HttpResponse
from .models import Doctor
from django.views.generic import ListView,CreateView
# Create your views here.
def home(req,name):
    return HttpResponse(f"hello {name}")
'''def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request,'account/liste.html',{'doctors':liste})'''
class listedoctorview(ListView):
    model=Doctor
    template_name='account/liste.html'
    context_object_name='doctors'
class adddoctorview(CreateView):
    model=Doctor
    fields='__all__'
    template_name='account/form.html'
    success_url=reverse_lazy('listdoctors')
def detailDoctor(request,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()        
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request,'account/detail_doctor.html',{'doctor':doctor,'appointements':liste_app}) 
