from django.urls import path
from .import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('',views.index,name='index'),
    path('new',views.about,name='about'),
    path('Forms',views.forms,name='Forms'),
    path('result',views.result,name='result'),
    path('form_edit',views.form_edit,name='form_edit'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT);