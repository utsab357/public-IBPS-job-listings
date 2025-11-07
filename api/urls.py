
from django.urls import path
from .views import login_view, JobsListView

urlpatterns = [
    path('login/', login_view, name='api-login'),
    path('jobs/', JobsListView.as_view(), name='api-jobs'),
]
