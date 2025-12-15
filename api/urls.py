from django.urls import path
from . import views

urlpatterns = [
    path("blogposts/",views.BlogPostListCreate.as_view(),name="blogpost-view-create"),
    path(
        "blogposts/<int:pk>/",
        views.BlogPostRetreiveUpdateDestory.as_view(),
        name="update",
    ),
]
