from django.urls import path
from . import views

app_name = "doctemplates"

urlpatterns = [
    path("", views.templates, name="list"),
    path("<int:template_id>/", views.template_detail, name="detail"),
]
