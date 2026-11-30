from django.urls import path
from .views import *
urlpatterns=[
    path('home/<str:name>/',home,name="homePage"),
    path('doctors/',listedoctorview.as_view(),name="listdoctors"),
    path('doctors/<int:id>/',detailDoctor,name="detaildoctor"),
    path('doctors/create/',adddoctorview.as_view(),name="adddoctor")
]