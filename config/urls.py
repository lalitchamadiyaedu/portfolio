from django.contrib import admin
from django.urls import path
from portfolio import views
urlpatterns=[
    path('',views.home,name='home'),
    path('message/',views.contact,name='contact'),
    path('admin/',admin.site.urls),
    path('media/<path:name>',views.media),
]
