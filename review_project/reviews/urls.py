from django.contrib import admin
from django.urls import path ,include

from . import views
 

urlpatterns = [


    # path('admin/', admin.site.urls),
    path("",  views.homepage , name="homepage"),
    path('predict/', views.predictpart, name='predict'),
    path('contact/', views.contactus, name='contactus'),

    # Dashboard

    path('Dashboard/', views.dashboard, name='Dashboard'),


    path('geturl/', views.geturl, name='geturl'),

    path('about/', views.aboutUs, name='about'),



    # contactus
    
]
