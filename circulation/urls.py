
from django.urls import path
from . import views


app_name = "circulation"

urlpatterns = [

    path(
        "",
        views.loan_list,
        name="loan_list"
    ),

    path(
        "return/<int:loan_id>/",
        views.return_book,
        name="return_book"
    ),

]
