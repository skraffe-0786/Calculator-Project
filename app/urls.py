"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from Amazon.views import first_html_page,page
from Amazon.views import home
from Amazon.views import calculator,js,cal,is_put
from Amazon.views import task , register,portifolio,get_tasks,is_delete
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('html',first_html_page),
    path('login', page,name='login-page'),
    path('home',home),
    path('task',task , name='task-page'),
    path('page',home),
    path('register',register, name='Register'),
    path('calculator',calculator),
    path('js',js),
    path('cal',cal),
    path('portifolio',portifolio),
    path("get_tasks",get_tasks),
    path("is_delete",is_delete),
    path("is_put",is_put)
    
    
]+ static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
