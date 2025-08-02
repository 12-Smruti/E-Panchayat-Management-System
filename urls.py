"""VR URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.urls import path
import app.views
from VR import settings

urlpatterns = [
                  path('', app.views.index),
                  path('committee', app.views.committee),
                  path('login', app.views.login),
                  path('registration', app.views.registration),
                  path('addmember', app.views.addmember),
                  path('viewmembers', app.views.viewmembers),
                  path('viewvillagers', app.views.viewvillagers),
                  path('addcomplaint', app.views.addcomplaint),
                  path('viewcomplaints', app.views.viewcomplaints),
                  path('viewfeedback', app.views.viewfeedback),
                  path('applybc', app.views.applybc),
                  path('viewbc', app.views.viewbc),
                  path('changepassvillager', app.views.changepassvillager),
                  path('uploadbc', app.views.uploadbc),
                  path('downloadbc', app.views.downloadbc),
                  path('applydc', app.views.applydc),
                  path('viewdc', app.views.viewdc),
                  path('uploaddc', app.views.uploaddc),
                  path('downloaddc', app.views.downloaddc),
                  path('changepassmember', app.views.changepassmember),

              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
