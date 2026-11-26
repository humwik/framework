from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("homepage.urls")),
    path("categories/", include("categories.urls")),
    path("templates/", include("doctemplates.urls")),
    path("documents/", include("documents.urls")),
]

handler404 = "homepage.views.page_not_found"
