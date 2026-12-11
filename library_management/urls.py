
from django.contrib import admin
from django.urls import path, include


urlpatterns = [

    path("admin/", admin.site.urls),

    path("accounts/", include("accounts.urls")),

    path("favorites/", include("favorites.urls")),

    path("circulation/", include("circulation.urls")),

    path("dashboard/", include("dashboard.urls")),

    path("", include("catalog.urls")),

]
