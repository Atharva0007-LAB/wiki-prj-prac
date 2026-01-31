from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:entry>",views.entry,name="entry"),
    path("save_entry",views.save_entry,name="save_entry"),
    path("wiki/<str:entry>/edit", views.edit, name ="edit"),
    path("random", views.random_page, name="random"),
    path("search/", views.search,name="search")

]
