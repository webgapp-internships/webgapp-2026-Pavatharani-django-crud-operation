from django.urls import path
from .import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('',views.index,name='index'),
    path('new',views.about,name='about'),
    path('forms',views.forms,name='forms'),
    path('result',views.result,name='result'),
    path('form_edit/<int:id>',views.form_edit,name='form_edit'),
    path('form_delete/<int:id>',views.form_delete,name='form_delete'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT);